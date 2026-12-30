"""Check PDF text paints for opaque RGB black and optional exact font names.

Usage: py check_ink.py report.pdf --allow-font TimesNewRomanPSMT --allow-font TimesNewRomanPS-BoldMT
Exit 0 means no findings, 1 means review, 2 means input or inspection failed.
No OCR, pixel sampling, color separation analysis or visual proofing is performed.
"""
import argparse
import json
import re
from collections import Counter


def font_name(value):
    return re.sub(r"^[A-Z]{6}\+", "", value.strip())


def check(document, allowed=()):
    if not document.is_pdf or document.needs_pass or not len(document):
        raise ValueError("Expected a readable, unlocked PDF containing at least one page")
    accepted = {font_name(s).casefold() for s in allowed}
    if "" in accepted:
        raise ValueError("Empty font name")
    fonts, findings = set(), []
    for number, page in enumerate(document, 1):
        colors, unexpected, review = Counter(), set(), set()
        visible = 0
        for span in page.get_texttrace():
            if span["type"] == 3 or span["opacity"] <= 0:
                continue
            if not any(not chr(c[0]).isspace() for c in span["chars"]):
                continue
            visible += 1
            name = font_name(span["font"])
            fonts.add(name)
            if accepted and name.casefold() not in accepted:
                unexpected.add(name)
            rgb = span["color"]
            if len(rgb) != 3:
                review.add("unresolved color space")
            else:
                color = "#" + "".join(f"{round(v * 255):02X}" for v in rgb)
                if color != "#000000":
                    colors[color] += 1
            if span["opacity"] < 1:
                review.add("translucent text")
        if not visible:
            review.add("no visible text extracted, inspect blank, scanned or outlined content")
        elif any((x1 - x0) * (y1 - y0) >= 0.7 * page.rect.get_area()
                 for x0, y0, x1, y1 in (item["bbox"] for item in page.get_image_info())):
            review.add("large image, inspect possible scanned content")
        if colors or unexpected or review:
            findings.append({"page": number, "nonblack_paints": colors,
                             "unexpected_fonts": sorted(unexpected), "review": sorted(review)})
    return {"pages": len(document), "fonts": sorted(fonts), "findings": findings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf")
    parser.add_argument("--allow-font", action="append", default=[],
                        help="Repeat for each allowed PDF font, including bold and italic faces")
    args = parser.parse_args()
    try:
        import pymupdf
        with pymupdf.open(args.pdf) as document:
            result = check(document, args.allow_font)
    except (ImportError, OSError, RuntimeError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return int(bool(result["findings"]))


if __name__ == "__main__":
    raise SystemExit(main())
