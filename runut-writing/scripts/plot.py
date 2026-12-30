"""Draw a monochrome report chart from a checked, ordered CSV using Matplotlib."""
import argparse
import csv
from decimal import Decimal, InvalidOperation
import math
from pathlib import Path
import re


def read_data(stream, category, measure):
    rows = csv.DictReader(stream, strict=True)
    cols = rows.fieldnames or []
    if category == measure or len(cols) != len(set(cols)) or {category, measure} - set(cols):
        raise ValueError("Specify distinct columns in a CSV with unique headers")
    labels, values = [], []
    seen = set()
    for row in rows:
        if None in row or None in row.values():
            raise ValueError(f"Malformed CSV at line {rows.line_num}")
        label, value = row[category].strip(), row[measure].strip()
        if not label or label in seen:
            raise ValueError(f"Missing or duplicate category at line {rows.line_num}")
        if not re.fullmatch(r"[+-]?[0-9]+(?:\.[0-9]+)?", value):
            raise ValueError(f"Expected a decimal with no grouping at line {rows.line_num}")
        number = Decimal(value)
        if not math.isfinite(float(number)) or (number and not float(number)):
            raise ValueError(f"Value outside plotting range at line {rows.line_num}")
        labels.append(label)
        values.append(number)
        seen.add(label)
    if len(labels) < 2:
        raise ValueError("Provide at least two verified observations")
    return labels, values


def build(labels, values, kind, ylabel, decimal_mark="."):
    from matplotlib.figure import Figure
    from matplotlib.ticker import FuncFormatter

    figure = Figure(figsize=(6.2, 3.8), facecolor="white", layout="constrained")
    axes = figure.subplots()
    axes.set_facecolor("white")
    positions = range(len(labels))
    numbers = list(map(float, values))
    if kind == "bar":
        axes.bar(positions, numbers, color="white", edgecolor="black", hatch="//")
        axes.axhline(0, color="black", linewidth=0.8)
    elif kind == "line":
        axes.plot(positions, numbers, color="black", marker="o", markersize=4)
    else:
        raise ValueError("Choose bar or line")
    axes.set_xticks(list(positions))
    axes.set_xticklabels(labels, rotation=35 if len(labels) > 6 else 0)
    axes.set_ylabel(ylabel, color="black")
    axes.tick_params(colors="black")
    for side in ("top", "right"):
        axes.spines[side].set_visible(False)
    for side in ("bottom", "left"):
        axes.spines[side].set_color("black")
    axes.yaxis.set_major_formatter(FuncFormatter(
        lambda value, _: format(value, ".12g").replace(".", decimal_mark)))
    for text in axes.get_xticklabels() + axes.get_yticklabels() + [axes.yaxis.label]:
        text.set_fontfamily("serif")
        text.set_parse_math(False)
    return figure


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--category", required=True)
    parser.add_argument("--measure", required=True)
    parser.add_argument("--ylabel", required=True, help="Measure and unit in the output language")
    parser.add_argument("--kind", choices=["bar", "line"], default="bar")
    parser.add_argument("--decimal", choices=[".", ","], default=".")
    args = parser.parse_args()
    fmt = args.output.suffix.lower().lstrip(".")
    if fmt not in {"svg", "png"} or not args.ylabel.strip():
        parser.error("Provide a PNG or SVG output and a descriptive axis label")
    try:
        from io import BytesIO
        with args.input.open(encoding="utf-8-sig", newline="") as stream:
            labels, values = read_data(stream, args.category, args.measure)
        figure = build(labels, values, args.kind, args.ylabel, args.decimal)
        buffer = BytesIO()
        figure.savefig(buffer, format=fmt, dpi=300)
        with args.output.open("xb") as output:
            output.write(buffer.getvalue())
    except (ImportError, OSError, ValueError, InvalidOperation, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
