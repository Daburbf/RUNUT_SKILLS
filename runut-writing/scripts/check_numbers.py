"""Check literal transcriptions and recalculate simple arithmetic from recorded inputs."""
import argparse
import ast
import json
import operator
import re
from fractions import Fraction
from pathlib import Path

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.Pow: operator.pow}


def decimal(text):
    if not re.fullmatch(r"[+-]?[0-9]{1,60}(?:\.[0-9]{1,60})?", text):
        raise ValueError("Use plain decimal strings with a dot and no thousands separators")
    return Fraction(text)


def calculate(expression, values):
    # Walk a narrow arithmetic grammar. Never run source text or spreadsheet code.
    if len(expression) > 256 or not re.fullmatch(r"[a-zA-Z0-9_ +*/()\-]+", expression):
        raise ValueError("Unsupported arithmetic syntax")
    tree = ast.parse(expression, mode="eval")
    names = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}
    if not names:
        raise ValueError("Reference at least one checked input")
    missing = names - values.keys()
    if missing:
        raise ValueError("Missing or disputed input: " + ", ".join(sorted(missing)))

    def visit(node):
        if isinstance(node, ast.Name):
            return values[node.id]
        if isinstance(node, ast.Constant) and type(node.value) is int:
            if not re.fullmatch(r"[0-9]+", ast.get_source_segment(expression, node)):
                raise ValueError("Use base-ten integers")
            return Fraction(node.value)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            x = visit(node.operand)
            return -x if isinstance(node.op, ast.USub) else x
        if not isinstance(node, ast.BinOp) or type(node.op) not in OPS:
            raise ValueError("Unsupported operation")
        a, b = visit(node.left), visit(node.right)
        if isinstance(node.op, ast.Pow):
            if b.denominator != 1 or abs(b) > 12:
                raise ValueError("Only small integer powers are supported")
            if not a and not b:
                raise ValueError("Undefined power")
            b = int(b)
        answer = OPS[type(node.op)](a, b)
        if max(answer.numerator.bit_length(), answer.denominator.bit_length()) > 2048:
            raise ValueError("Result exceeds arithmetic limit")
        return answer

    return visit(tree.body)


def rounded(value, places, mode):
    if type(places) is not int or not 0 <= places <= 24 or mode not in ("half-up", "half-even"):
        raise ValueError("Specify 0 to 24 decimal places and half-up or half-even")
    scale = 10 ** places
    q, r = divmod(abs(value.numerator) * scale, value.denominator)
    if r * 2 > value.denominator or (r * 2 == value.denominator and (mode == "half-up" or q % 2)):
        q += 1
    return Fraction(-q if value < 0 else q, scale)


def field(row, name):
    text = row.get(name)
    if not isinstance(text, str) or not text.strip():
        raise ValueError(f"Missing string field {name}")
    return text.strip()


def check(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty JSON array")
    values, formulas, seen, results = {}, {}, set(), []
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            raise ValueError(f"Invalid row {index}")
        key = field(row, "id")
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", key) or key in seen:
            raise ValueError(f"Invalid or duplicate id at row {index}")
        seen.add(key)
        result = {"id": key, "issues": []}
        results.append(result)
        issues = result["issues"]
        try:
            kind = field(row, "kind")
            field(row, "location")
            field(row, "source_key")
            field(row, "locator")
            reported = field(row, "reported")
            if kind == "formula":
                if reported != field(row, "source"):
                    issues.append("formula transcription differs")
                else:
                    formulas[key] = reported
                continue
            if field(row, "unit") != field(row, "source_unit"):
                issues.append("unit mismatch")
            actual = decimal(reported)
            if kind == "value":
                original = field(row, "source")
                expected = decimal(original)
                target = expected
                if expected == actual and reported != original:
                    issues.append("numeric representation or precision differs")
            elif kind == "calculation":
                expression = field(row, "expression")
                if "formula_id" in row and formulas.get(field(row, "formula_id")) != expression:
                    issues.append("missing, disputed or different formula")
                expected = calculate(expression, values)
                target = expected
                result["exact_fraction"] = str(expected)
                if "places" in row or "rounding" in row:
                    target = rounded(expected, row.get("places"), row.get("rounding"))
                    if len(reported.partition(".")[2]) != row["places"]:
                        issues.append("display precision mismatch")
            else:
                raise ValueError("Unknown kind")
            if actual != target:
                issues.append("value mismatch")
                result["expected_fraction"] = str(target)
            if not issues:
                values[key] = expected
        except (ValueError, SyntaxError, ArithmeticError) as exc:
            issues.append(str(exc))
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    args = parser.parse_args()
    try:
        results = check(json.loads(args.ledger.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(results, indent=2))
    raise SystemExit(int(any(r["issues"] for r in results)))
