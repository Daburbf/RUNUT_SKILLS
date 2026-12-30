"""Optional python-docx helpers for new, formal Word reports. Refresh fields in Word."""
import re

from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor


def element(tag, **attrs):
    node = OxmlElement("w:" + tag)
    for name, value in attrs.items():
        node.set(qn("w:" + name), str(value))
    return node


def _identifier(value):
    if not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_]{0,39}", value):
        raise ValueError("Expected a Word identifier of at most 40 letters, digits or underscores")
    return value


def _field(paragraph, code, cached=""):
    paragraph.add_run()._r.append(element("fldChar", fldCharType="begin", dirty="true"))
    instruction = element("instrText")
    instruction.set(qn("xml:space"), "preserve")
    instruction.text = " " + code + " "
    paragraph.add_run()._r.append(instruction)
    paragraph.add_run()._r.append(element("fldChar", fldCharType="separate"))
    paragraph.add_run(str(cached))
    paragraph.add_run()._r.append(element("fldChar", fldCharType="end"))


def set_formal_styles(doc, font="Times New Roman", points=12):
    """For a fresh document only. Preserve mandated styles in institutional templates."""
    sizes = {"Normal": points, "Title": points + 2, "Caption": points - 1,
             "Header": points - 1, "Footer": points - 1, "Bibliography": points,
             "TOC Heading": points + 2, "Table of Figures": points}
    for level in range(1, 10):
        sizes[f"Heading {level}"] = points + 2 if level == 1 else points
        sizes[f"TOC {level}"] = points
    for name, size in sizes.items():
        style = (doc.styles[name] if name in doc.styles
                 else doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH))
        style.font.name = font
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.font.bold = name.startswith("Heading ") or name in ("Title", "TOC Heading")
        style.font.italic = False
        props = style.element.rPr
        for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
            props.rFonts.attrib.pop(qn("w:" + attr), None)
        for border in style.element.findall(".//" + qn("w:pBdr")):
            border.getparent().remove(border)
    for name in ("Hyperlink", "FollowedHyperlink"):
        style = (doc.styles[name] if name in doc.styles
                 else doc.styles.add_style(name, WD_STYLE_TYPE.CHARACTER))
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.font.underline = True


def add_index(doc, title, *, sequence=None, levels=3):
    """Use no sequence for contents, or pass the exact caption sequence name."""
    if type(levels) is not int or not 1 <= levels <= 9:
        raise ValueError("Heading levels must be 1 through 9")
    code = (f'TOC \\o "1-{levels}" \\h' if sequence is None
            else f'TOC \\c "{_identifier(sequence)}" \\h')
    heading = doc.add_paragraph(title, style="TOC Heading")
    heading.paragraph_format.keep_with_next = True
    _field(doc.add_paragraph(), code)


def add_caption(doc, sequence, text, bookmark, *, above=False):
    """Bookmark the label and number only. Caption wording stays out of REF fields."""
    seq = _identifier(sequence)
    key = _identifier(bookmark)
    if not text.strip():
        raise ValueError("Caption text is required")
    starts = list(doc.element.iter(qn("w:bookmarkStart")))
    if any(s.get(qn("w:name"), "").casefold() == key.casefold() for s in starts):
        raise ValueError("Duplicate bookmark")
    number = max((int(s.get(qn("w:id"))) for s in starts), default=-1) + 1
    p = doc.add_paragraph(style="Caption")
    p.paragraph_format.keep_together = True
    p.paragraph_format.keep_with_next = above
    p._p.append(element("bookmarkStart", id=number, name=key))
    p.add_run(seq + " ")
    _field(p, f"SEQ {seq} \\* ARABIC")
    p._p.append(element("bookmarkEnd", id=number))
    p.add_run(". " + text)
    return p


def add_reference(paragraph, bookmark, *, page=False):
    """Insert a linked reference to a caption or its page number."""
    code = "PAGEREF" if page else "REF"
    _field(paragraph, f"{code} {_identifier(bookmark)} \\h")


def add_page_number(paragraph):
    """Pass a header or footer paragraph from the intended section."""
    _field(paragraph, "PAGE")


def check_targets(doc):
    """Find unresolved fields produced by this module in the main document story."""
    bookmarks = {node.get(qn("w:name"), "").casefold()
                 for node in doc.element.iter(qn("w:bookmarkStart"))}
    codes = [(node.text or "").strip() for node in doc.element.iter(qn("w:instrText"))]
    sequences = {m[1] for code in codes if (m := re.match(r"SEQ (\w+)", code))}
    missing = []
    for code in codes:
        link = re.match(r"(?:PAGE)?REF (\w+)", code)
        listing = re.match(r'TOC \\c "(\w+)"', code)
        if link and link[1].casefold() not in bookmarks:
            missing.append(code)
        if listing and listing[1] not in sequences:
            missing.append(code)
    return missing


def add_figure(doc, image, width, alt, caption, bookmark, *, sequence="Figure"):
    """Use an approved image path or binary stream and a docx length."""
    if not alt.strip() or width <= 0:
        raise ValueError("Provide meaningful alt text and positive image width")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    drawing = p.add_run().add_picture(image, width=width)
    drawing._inline.docPr.set("descr", alt)
    add_caption(doc, sequence, caption, bookmark)
    return drawing


def add_table(doc, headers, rows, caption, bookmark, *, sequence="Table", numeric=()):
    """Insert an editable table with a repeating header and a caption above it."""
    rows = list(rows)
    if not headers or not rows or any(len(row) != len(headers) for row in rows):
        raise ValueError("Provide headings and equally sized, nonempty data rows")
    if any(type(j) is not int or not 0 <= j < len(headers) for j in numeric):
        raise ValueError("Numeric column index outside the table")
    add_caption(doc, sequence, caption, bookmark, above=True)
    table = doc.add_table(rows=0, cols=len(headers))
    borders = element("tblBorders")
    for edge in ("top", "bottom", "insideH"):
        borders.append(element(edge, val="single", sz=4, color="000000"))
    table._tbl.tblPr.insert_element_before(borders, "w:shd", "w:tblLayout", "w:tblLook")
    for i, data in enumerate([headers] + rows):
        row = table.add_row()
        props = row._tr.get_or_add_trPr()
        props.append(element("cantSplit"))
        if i == 0:
            props.append(element("tblHeader"))
        for j, (cell, text) in enumerate(zip(row.cells, data)):
            p = cell.paragraphs[0]
            p.style = "Normal"
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if j in numeric else WD_ALIGN_PARAGRAPH.LEFT
            p.add_run(str(text)).bold = i == 0
    return table
