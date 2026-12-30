"""Validate Word markup and PDF text checks in memory, without saving any documents."""
from io import BytesIO, StringIO
from pathlib import Path
import sys
import unittest
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runut-writing" / "scripts"))
import check_ink
import plot

try:
    import pymupdf
except ImportError:
    pymupdf = None

try:
    from docx import Document
    from docx.oxml.ns import qn
    from docx.shared import Mm
    import word_report as report
except ImportError:
    Document = None


@unittest.skipUnless(Document, "Requires python-docx")
class WordTests(unittest.TestCase):
    def setUp(self):
        self.doc = Document()
        report.set_formal_styles(self.doc)

    def reload(self):
        data = BytesIO()
        self.doc.save(data)
        with ZipFile(data) as package:
            self.assertIsNone(package.testzip())
        data.seek(0)
        return Document(data)

    def test_field_sequences_and_bookmark_targets(self):
        report.add_index(self.doc, "Contents")
        report.add_index(self.doc, "List of figures", sequence="Figure")
        report.add_index(self.doc, "List of tables", sequence="Table")
        self.doc.add_heading("Observations", level=1)
        report.add_caption(self.doc, "Figure", "Observation area", "area")
        report.add_table(self.doc, ["Group", "Count"], [["A", "32"]], "Counts", "counts", numeric=(1,))
        ref = self.doc.add_paragraph()
        report.add_reference(ref, "area")
        report.add_reference(ref, "counts", page=True)
        report.add_page_number(self.doc.sections[0].footer.paragraphs[0])
        doc = self.reload()
        self.assertEqual(report.check_targets(doc), [])
        body = doc.element
        codes = [e.text.strip() for e in body.iter(qn("w:instrText"))]
        self.assertEqual(codes, [r'TOC \o "1-3" \h', r'TOC \c "Figure" \h', r'TOC \c "Table" \h',
                                 r"SEQ Figure \* ARABIC", r"SEQ Table \* ARABIC",
                                 r"REF area \h", r"PAGEREF counts \h"])
        bookmarks = [node.get(qn("w:name")) for node in body.iter(qn("w:bookmarkStart"))]
        self.assertEqual(bookmarks, ["area", "counts"])
        fields = [e.get(qn("w:fldCharType")) for e in body.iter(qn("w:fldChar"))]
        self.assertEqual(fields, ["begin", "separate", "end"] * len(codes))
        self.assertEqual(doc.tables[0].cell(1, 1).text, "32")
        self.assertIsNotNone(next(body.iter(qn("w:tblHeader")), None))
        self.assertEqual(next(doc.sections[0].footer._element.iter(qn("w:instrText"))).text.strip(), "PAGE")

    def test_missing_list_source_and_reference(self):
        report.add_index(self.doc, "List of figures", sequence="Figure")
        report.add_reference(self.doc.add_paragraph(), "missing")
        self.assertEqual(len(report.check_targets(self.reload())), 2)
        report.add_caption(self.doc, "Figure", "Workflow", "missing")
        self.assertEqual(report.check_targets(self.reload()), [])

    def test_default_type_and_ink(self):
        for name in ("Normal", "Heading 1", "Heading 2", "Caption", "TOC 1",
                     "Table of Figures", "Bibliography", "Hyperlink", "FollowedHyperlink"):
            self.assertEqual(str(self.doc.styles[name].font.color.rgb), "000000")
        self.assertEqual(self.doc.styles["Normal"].font.name, "Times New Roman")
        self.assertEqual(self.doc.styles["Normal"].font.size.pt, 12)

    def test_duplicate_bookmarks_and_invalid_fields(self):
        report.add_caption(self.doc, "Figure", "Test", "sample")
        with self.assertRaises(ValueError):
            report.add_caption(self.doc, "Table", "Duplicate", "Sample")
        with self.assertRaises(ValueError):
            report.add_index(self.doc, "List", sequence='Invalid " field')
        with self.assertRaises(ValueError):
            report.add_table(self.doc, ["A", "B"], [["1"]], "Test", "t")

    @unittest.skipUnless(pymupdf, "Requires PyMuPDF to supply in-memory test pixels")
    def test_embedded_figure_description(self):
        pixels = pymupdf.Pixmap(pymupdf.csRGB, (0, 0, 5, 5), False)
        pixels.clear_with(255)
        report.add_figure(self.doc, BytesIO(pixels.tobytes("png")), Mm(40),
                          "Blank test image", "Placeholder", "diagram", sequence="Diagram")
        doc = self.reload()
        self.assertEqual(doc.inline_shapes[0]._inline.docPr.get("descr"), "Blank test image")
        self.assertEqual(next(doc.element.iter(qn("w:instrText"))).text.strip(), r"SEQ Diagram \* ARABIC")


@unittest.skipUnless(pymupdf, "Requires PyMuPDF")
class InkTests(unittest.TestCase):
    def test_black_text_and_colored_text(self):
        with pymupdf.open() as pdf:
            pdf.new_page().insert_text((72, 72), "Heading", color=(0, 0, 0))
            pdf.new_page().insert_text((72, 72), "Link", color=(0, 0, 1))
            pdf.new_page()
            result = check_ink.check(pdf)
            self.assertEqual([item["page"] for item in result["findings"]], [2, 3])
            self.assertIn("#0000FF", result["findings"][0]["nonblack_paints"])
            self.assertTrue(result["findings"][1]["review"])

    def test_font_substitution(self):
        with pymupdf.open() as pdf:
            pdf.new_page().insert_text((72, 72), "Sample", fontname="helv")
            result = check_ink.check(pdf, ["Times-Roman"])
            self.assertIn("Helvetica", result["findings"][0]["unexpected_fonts"])
            self.assertFalse(check_ink.check(pdf, ["Helvetica"])["findings"])


class PlotTests(unittest.TestCase):
    def test_invalid_rows_are_never_silently_dropped(self):
        for data in ["A,1\nA,2", "A,1\nB,", "A,1\nB,2,5", "A,1\nB,NaN"]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                plot.read_data(StringIO("group,n\n" + data), "group", "n")

    def test_chart_preserves_order_values_and_black_ink(self):
        try:
            import matplotlib
        except ImportError:
            self.skipTest("Requires Matplotlib")
        labels, values = plot.read_data(StringIO("group,n\nB,-1.2\nA,5.3"), "group", "n")
        for kind in ("bar", "line"):
            fig = plot.build(labels, values, kind, "Change (kg)", ",")
            axes = fig.axes[0]
            self.assertEqual([t.get_text() for t in axes.get_xticklabels()], ["B", "A"])
            self.assertEqual(axes.yaxis.get_major_formatter()(1.2), "1,2")
            if kind == "bar":
                self.assertEqual([p.get_height() for p in axes.patches], [-1.2, 5.3])
            else:
                self.assertEqual(list(axes.lines[0].get_ydata()), [-1.2, 5.3])
                self.assertEqual(axes.lines[0].get_color(), "black")
            data = BytesIO()
            fig.savefig(data, format="svg")
            self.assertIn(b"<svg", data.getvalue())
