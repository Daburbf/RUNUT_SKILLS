"""Exercise the offline command-line checks with synthetic, temporary records."""

import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile


SKILL = Path(__file__).resolve().parents[1] / "runut-writing"


class ScriptTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.work = Path(folder.name)

    def write(self, filename, text):
        (self.work / filename).write_text(text, encoding="utf-8-sig")

    def run_script(self, script, *args, status=0):
        process = subprocess.run(
            [sys.executable, "-B", SKILL / "scripts" / script, *args],
            cwd=self.work, capture_output=True, text=True, timeout=15,
        )
        self.assertEqual(process.returncode, status, process.stderr or process.stdout)
        if status == 2:
            self.assertIn("error:", process.stderr)
            return process.stderr
        return json.loads(process.stdout)


class CitationTests(ScriptTest):
    record = {"id": "sample", "title": "Synthetic Survey", "DOI": "10.0000/TEST"}
    claim = {
        "claim_id": "C1", "manuscript_location": "Results", "claim": "Five replies",
        "source_key": "sample", "source_title": "Synthetic Survey",
        "identifier_or_url": "https://doi.org/10.0000/test", "version": "1",
        "identity_status": "matched", "publication_status": "checked",
        "access": "full-text", "locator": "Table 1, row 2",
        "evidence_or_calculation": "Replies, n = 5", "support": "supported",
        "checked_date": "2024-01-02",
    }

    def audit_claims(self, rows, status):
        self.write("cited.txt", "sample\nsample\n")
        self.write("library.json", json.dumps([self.record]))
        with (SKILL / "assets/evidence.csv").open(encoding="utf-8-sig", newline="") as template:
            fields = next(csv.reader(template))
        with (self.work / "claims.csv").open("w", encoding="utf-8", newline="") as output:
            writer = csv.DictWriter(output, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        return self.run_script("audit.py", "cited.txt", "library.json",
                               "--evidence", "claims.csv", status=status)

    def test_complete_evidence_with_normalized_doi_and_repeated_citation(self):
        report = self.audit_claims([self.claim], status=0)
        self.assertEqual(report["keys_without_complete_evidence"], [])
        self.assertEqual(report["ledger_issues"], [])

    def test_empty_ledger_leaves_citation_unchecked(self):
        report = self.audit_claims([], status=1)
        self.assertEqual(report["keys_without_complete_evidence"], ["sample"])

    def test_resolver_urls_and_doi_labels_match_plain_ids(self):
        self.write("cited.txt", "sample\nother\n")
        self.write("library.json", json.dumps([
            self.record, {"id": "other", "DOI": "DOI: https://doi.org/10.0000/%74est?ref=tool#top"}
        ]))
        report = self.run_script("audit.py", "cited.txt", "library.json", status=1)
        self.assertEqual(report["duplicate_dois"], {"10.0000/test": ["sample", "other"]})
        self.assertEqual(report["doi_format_review"], [])

    def test_placeholder_and_incomplete_dois_require_review_but_missing_doi_is_allowed(self):
        self.write("cited.txt", "a\nb\nc\nd\n")
        self.write("library.json", json.dumps([
            {"id": "a", "DOI": "unknown"}, {"id": "b", "DOI": "https://doi.org/"},
            {"id": "c"}, {"id": "d", "doi": "10.0000/bad syntax"}
        ]))
        report = self.run_script("audit.py", "cited.txt", "library.json", status=1)
        self.assertEqual(report["doi_format_review"], ["a", "b", "d"])

    def test_conflicting_doi_fields_are_rejected(self):
        self.write("cited.txt", "sample\n")
        self.write("library.json", json.dumps([dict(self.record, doi="10.0000/other")]))
        error = self.run_script("audit.py", "cited.txt", "library.json", status=2)
        self.assertIn("Conflicting DOI fields", error)

    def test_valid_claim_does_not_hide_other_disputed_claims(self):
        rows = [
            self.claim,
            dict(self.claim, claim_id="C2", source_title="Other", identifier_or_url="10.0000/x"),
            dict(self.claim, claim_id="C3", access="abstract", support="partial"),
            dict(self.claim, claim_id="C4", publication_status="retracted", locator="",
                 identity_status="unresolved", checked_date="2024-02-30"),
        ]
        issues = self.audit_claims(rows, status=1)["ledger_issues"]
        by_line = {row["line"]: set(row["issues"]) for row in issues}
        self.assertEqual(by_line[3], {"title mismatch", "DOI mismatch"})
        self.assertEqual(by_line[4], {"review access", "review support"})
        self.assertEqual(by_line[5], {"review publication_status", "missing locator",
                                      "review identity_status", "invalid check date"})

    def test_bidirectional_key_check_and_duplicate_identifiers(self):
        self.write("cited.txt", "sample\nmissing\n")
        self.write("library.json", json.dumps([
            self.record, {"id": "sample"}, {"id": "extra", "doi": "doi: 10.0000/test"},
        ]))
        report = self.run_script("audit.py", "cited.txt", "library.json", status=1)
        self.assertEqual(report["missing_references"], ["missing"])
        self.assertEqual(report["uncited_references"], ["extra"])
        self.assertEqual(report["duplicate_ids"], ["sample"])
        self.assertEqual(report["duplicate_dois"], {"10.0000/test": ["sample", "extra"]})


def entry(key, kind, reported, **details):
    row = dict(id=key, kind=kind, location="Table 1", source_key="sample",
               locator="Row " + key, reported=reported)
    if kind != "formula":
        row.update(unit="kg", source_unit="kg")
    return {**row, **details}


def quantity(key, source, reported=None, kind="value", **options):
    return entry(key, kind, source if reported is None else reported, source=source, **options)


def calculation(key, expression, reported, **options):
    return entry(key, "calculation", reported, expression=expression, **options)


class NumberTests(ScriptTest):
    def check(self, rows, status=0):
        self.write("numbers.json", json.dumps(rows))
        return self.run_script("check_numbers.py", "numbers.json", status=status)

    def test_linked_formula_and_exact_intermediate(self):
        results = self.check([
            quantity("mass", "1"),
            quantity("method", "mass / 3", kind="formula"),
            calculation("share", "mass / 3", "0.33", formula_id="method",
                        places=2, rounding="half-up"),
            calculation("total", "share * 3", "1"),
        ])
        self.assertEqual(results[2]["exact_fraction"], "1/3")
        self.assertEqual(results[3]["exact_fraction"], "1")

    def test_formula_link_checks_transcription_even_for_equal_results(self):
        results = self.check([
            quantity("mass", "5"),
            quantity("method", "mass * 2", kind="formula"),
            quantity("typo", "mass / 2", kind="formula", reported="mass * 2"),
            calculation("other", "2 * mass", "10", formula_id="method"),
            calculation("missing", "mass * 2", "10", formula_id="absent"),
            calculation("disputed", "mass * 2", "10", formula_id="typo"),
        ], status=1)
        self.assertIn("formula transcription differs", results[2]["issues"])
        for result in results[3:]:
            self.assertIn("missing, disputed or different formula", result["issues"])

    def test_invalid_expressions_and_undefined_results_are_findings(self):
        expressions = ["x +", "x // 2", "x()", "x / 0", "x ** 13", "1 + 2", "x + missing"]
        rows = [quantity("x", "1")]
        rows.extend(calculation(f"r{i}", expr, "1") for i, expr in enumerate(expressions))
        results = self.check(rows, status=1)
        for result in results[1:]:
            self.assertTrue(result["issues"], result["id"])
            self.assertNotIn("exact_fraction", result)

    def test_exact_decimal_ties_and_display_precision(self):
        results = self.check([
            quantity("x", "1.005"),
            calculation("even", "x", "1.00", places=2, rounding="half-even"),
            calculation("up", "-x", "-1.01", places=2, rounding="half-up"),
            calculation("digits", "x", "1.0", places=2, rounding="half-even"),
            calculation("wrong", "x", "1.00", places=2, rounding="half-up"),
        ], status=1)
        self.assertEqual(results[1]["issues"], [])
        self.assertEqual(results[2]["issues"], [])
        self.assertEqual(results[3]["issues"], ["display precision mismatch"])
        self.assertEqual(results[4]["issues"], ["value mismatch"])
        self.assertEqual(results[4]["expected_fraction"], "101/100")

    def test_disputed_units_and_literal_precision_block_reuse(self):
        results = self.check([
            quantity("mass", "2.50", unit="g"),
            quantity("copy", "2.50", reported="2.5"),
            calculation("total", "mass + copy", "5"),
        ], status=1)
        self.assertIn("unit mismatch", results[0]["issues"])
        self.assertIn("numeric representation or precision differs", results[1]["issues"])
        self.assertIn("Missing or disputed input: copy, mass", results[2]["issues"])

    def test_explicit_unit_conversion_and_incorrect_output_label(self):
        results = self.check([
            quantity("mass", "2.50"),
            calculation("grams", "mass * 1000", "2500", unit="g", source_unit="g"),
            calculation("wrong", "mass * 1000", "2500", unit="kg", source_unit="g"),
        ], status=1)
        self.assertEqual(results[1]["issues"], [])
        self.assertEqual(results[2]["issues"], ["unit mismatch"])

    def test_duplicate_ids_are_invalid_input(self):
        error = self.check([quantity("x", "1"), quantity("x", "2")], status=2)
        self.assertIn("duplicate id", error)


class WordProfileTests(ScriptTest):
    def write_package(self, document, styles=""):
        namespace = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        with ZipFile(self.work / "sample.docx", "w") as package:
            package.writestr("word/document.xml",
                             f'<w:document xmlns:w="{namespace}">{document}</w:document>')
            package.writestr("word/styles.xml",
                             f'<w:styles xmlns:w="{namespace}">{styles}</w:styles>')

    def test_explicit_layout_style_inheritance_and_private_text(self):
        self.write_package("""
            <w:body>
              <w:p><w:pPr><w:pStyle w:val="Intro"/></w:pPr>
                <w:r><w:rPr><w:b/></w:rPr><w:t>Private draft</w:t></w:r>
              </w:p>
              <w:tbl><w:tr><w:tc><w:p><w:fldSimple w:instr="PAGE"/></w:p></w:tc></w:tr></w:tbl>
              <w:sectPr><w:pgMar w:left="1440" w:right="720"/></w:sectPr>
            </w:body>""", """
            <w:style w:type="paragraph" w:styleId="Normal" w:default="1">
              <w:rPr><w:rFonts w:ascii="Times New Roman"/><w:sz w:val="24"/>
                <w:color w:val="000000"/></w:rPr>
            </w:style>
            <w:style w:type="paragraph" w:styleId="Intro"><w:basedOn w:val="Normal"/></w:style>
        """)
        report = self.run_script("profile_docx.py", "sample.docx")
        self.assertNotIn("Private draft", json.dumps(report))
        self.assertEqual(report["sections"][0]["pgMar"], {"left_mm": 25.4, "right_mm": 12.7})
        styles = report["paragraph_styles"]
        self.assertEqual(styles["Intro"]["based_on"], "Normal")
        self.assertEqual(styles["Normal"]["rFonts"]["ascii"], "Times New Roman")
        self.assertEqual(styles["Normal"]["sz"]["val"], "24")
        self.assertEqual(styles["Normal"]["color"]["val"], "000000")
        self.assertEqual(styles["Normal"]["count"], 1)
        self.assertEqual(report["paragraphs_with_direct_settings"], 1)
        self.assertEqual(report["tables"], 1)
        self.assertEqual(report["fields"], 1)

    def test_missing_body_is_invalid_input(self):
        self.write_package("")
        error = self.run_script("profile_docx.py", "sample.docx", status=2)
        self.assertIn("Missing Word body", error)
