"""Check citation keys, duplicate DOIs and optional claim evidence locally."""
import argparse
import csv
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import unquote


def normalize_doi(value):
    if not isinstance(value, str):
        raise ValueError("Invalid DOI field")
    text = re.sub(r"^doi:\s*", "", value.strip(), flags=re.I)
    resolver = re.match(r"^https?://(?:dx\.)?doi\.org/", text, flags=re.I)
    if resolver:
        text = unquote(re.split(r"[?#]", text[resolver.end():], maxsplit=1)[0])
    return text.lower()


def record_doi(record):
    values = {normalize_doi(record[name]) for name in ("DOI", "doi")
              if name in record and record[name] != ""}
    if len(values) > 1:
        raise ValueError("Conflicting DOI fields in the same record")
    return next(iter(values), "")


def audit(keys, records):
    if not isinstance(records, list):
        raise ValueError("Expected a CSL-JSON array")
    if not keys and not records:
        raise ValueError("Both inputs are empty. Check the citation export.")
    ids = set()
    duplicates = set()
    suspect = set()
    dois = defaultdict(list)
    for row, record in enumerate(records, 1):
        key = record.get("id") if isinstance(record, dict) else None
        if type(key) not in (str, int) or not str(key).strip():
            raise ValueError(f"Missing or invalid id at record {row}")
        key = str(key).strip()
        if key in ids:
            duplicates.add(key)
        ids.add(key)
        doi = record_doi(record)
        if (record.get("DOI") or record.get("doi")) and not re.fullmatch(
                r"10\.[0-9]{4,9}(?:\.[0-9]+)*/[^\s\uFFFD]+", doi):
            suspect.add(key)
        if doi:
            dois[doi].append(key)
    return {
        "missing_references": sorted(keys - ids),
        "uncited_references": sorted(ids - keys),
        "duplicate_ids": sorted(duplicates),
        "doi_format_review": sorted(suspect),
        "duplicate_dois": {k: v for k, v in dois.items() if len(v) > 1},
    }


def normalized(value):
    return " ".join(value.split()).casefold() if isinstance(value, str) else ""


def check_ledger(keys, records, path):
    by_id = {str(r["id"]).strip(): r for r in records}
    required = ("claim_id manuscript_location claim source_key source_title "
                "identifier_or_url version identity_status publication_status access "
                "locator evidence_or_calculation support checked_date").split()
    accepted = set()
    issues = []
    with path.open(encoding="utf-8-sig", newline="") as data:
        rows = csv.DictReader(data, strict=True)
        fields = rows.fieldnames or []
        if len(set(fields)) != len(fields) or set(required) - set(fields):
            raise ValueError("Invalid ledger header. Use assets/evidence.csv")
        for row in rows:
            if None in row or None in row.values():
                raise ValueError(f"Malformed ledger row ending on line {rows.line_num}")
            key = row["source_key"].strip()
            problems = [f"missing {f}" for f in required
                        if normalized(row[f]) in ("", "?", "-", "tbd", "unknown", "n/a")]
            record = by_id.get(key)
            if key not in keys or not record:
                problems.append("unmapped citation")
            else:
                if normalized(record.get("title")) != normalized(row["source_title"]):
                    problems.append("title mismatch")
                doi = record_doi(record)
                if doi and doi != normalize_doi(row["identifier_or_url"]):
                    problems.append("DOI mismatch")
            for field, choices in {
                "identity_status": {"matched"},
                "publication_status": {"checked", "corrected-reviewed"},
                "access": {"full-text", "original-data"},
                "support": {"supported"},
            }.items():
                if normalized(row[field]) not in choices:
                    problems.append(f"review {field}")
            try:
                if date.fromisoformat(row["checked_date"].strip()) > date.today():
                    raise ValueError
            except ValueError:
                problems.append("invalid check date")
            if problems:
                issues.append({"line": rows.line_num, "key": key, "issues": problems})
            else:
                accepted.add(key)
    return {"keys_without_complete_evidence": sorted(keys - accepted), "ledger_issues": issues}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cited", type=Path)
    parser.add_argument("library", type=Path)
    parser.add_argument("--evidence", type=Path, help="Check a completed assets/evidence.csv")
    args = parser.parse_args()
    try:
        keys = {s.strip() for s in args.cited.read_text("utf-8-sig").splitlines() if s.strip()}
        records = json.loads(args.library.read_text("utf-8-sig"))
        result = audit(keys, records)
        if args.evidence:
            result.update(check_ledger(keys, records, args.evidence))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return int(any(result.values()))


if __name__ == "__main__":
    raise SystemExit(main())
