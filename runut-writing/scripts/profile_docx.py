"""Report explicit Word layout settings without extracting manuscript text."""
import argparse
import json
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def xml(archive, name):
    if archive.getinfo(name).file_size > 64 * 1024 * 1024:
        raise ValueError(f"{name} exceeds the 64 MiB inspection limit")
    return ET.fromstring(archive.read(name))


def attrs(node):
    if node is None:
        return {}
    return {k[len(W):]: v for k, v in node.attrib.items() if k.startswith(W)}


def layout(node):
    tags = ("pgSz", "pgMar", "pgNumType", "cols", "type", "titlePg")
    result = {}
    for tag in tags:
        child = node.find(W + tag)
        if child is None:
            continue
        values = attrs(child)
        if tag in ("pgSz", "pgMar"):
            for key in list(values):
                if key in ("w", "h", "left", "right", "top", "bottom", "header", "footer", "gutter"):
                    values[key + "_mm"] = round(int(values.pop(key)) * 25.4 / 1440, 2)
        result[tag] = values or True
    for tag in ("headerReference", "footerReference"):
        result[tag] = [x.get(W + "type") for x in node.findall(W + tag)]
    return result


def formatting(node):
    if node is None:
        return {}
    result = {}
    for group, tags in (("pPr", "jc spacing ind keepNext keepLines pageBreakBefore outlineLvl"),
                        ("rPr", "rFonts sz b i color lang")):
        for tag in tags.split():
            child = node.find(W + group + "/" + W + tag)
            if child is not None:
                result[tag] = attrs(child) or True
    return result


def profile(path):
    with zipfile.ZipFile(path) as archive:
        doc = xml(archive, "word/document.xml")
        styles = xml(archive, "word/styles.xml")
        if doc.tag != W + "document" or styles.tag != W + "styles":
            raise ValueError("Unsupported Word XML namespace or structure")
        body = doc.find(W + "body")
        if body is None:
            raise ValueError("Missing Word body")
        available = {s.get(W + "styleId"): s for s in styles.findall(W + "style")
                     if s.get(W + "type") == "paragraph"}
        default = next((k for k, s in available.items() if s.get(W + "default") in
                        ("1", "on", "true")), "(default)")
        counts = Counter()
        overrides = 0
        for p in body.iter(W + "p"):
            style = p.find(W + "pPr/" + W + "pStyle")
            counts[attrs(style).get("val", default)] += 1
            if formatting(p) or any(formatting(r) for r in p.findall(W + "r")):
                overrides += 1
        wanted = list(counts)
        for key, node in available.items():
            name = attrs(node.find(W + "name")).get("val", "").lower()
            if name in ("normal", "title", "caption", "bibliography", "heading 1",
                        "heading 2", "heading 3") and key not in counts:
                wanted.append(key)
        details = {}
        for key in wanted:
            node = available.get(key)
            if node is None:
                details[key] = {"unresolved": True}
                continue
            parent = attrs(node.find(W + "basedOn")).get("val")
            if parent and parent not in wanted:
                wanted.append(parent)
            details[key] = dict(name=attrs(node.find(W + "name")).get("val"),
                                count=counts[key], based_on=parent, **formatting(node))
        return {
            "sections": [layout(s) for s in body.iter(W + "sectPr")],
            "paragraph_styles": details,
            "paragraphs_with_direct_settings": overrides,
            "tables": sum(1 for _ in body.iter(W + "tbl")),
            "fields": sum(1 for e in body.iter(W + "fldChar") if e.get(W + "fldCharType") == "begin")
                      + sum(1 for _ in body.iter(W + "fldSimple")),
            "content_controls": sum(1 for _ in body.iter(W + "sdt")),
            "media_files": sum(n.startswith("word/media/") for n in archive.namelist()),
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("document", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(profile(args.document), indent=2))
    except (OSError, ValueError, RuntimeError, KeyError, ET.ParseError, zipfile.BadZipFile) as exc:
        parser.error(str(exc))
