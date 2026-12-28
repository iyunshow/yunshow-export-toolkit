#!/usr/bin/env python3
"""Zero-dependency multilingual CLI to slice and export the 2026 Q4 Industrial Sourcing Benchmark.

Usage examples:
    python3 scripts/query_benchmark.py --section summary --lang en
    python3 scripts/query_benchmark.py --section regions --lang de --format markdown
    python3 scripts/query_benchmark.py --section certifications --lang es --top 5 --format json
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "datasets" / "2026-q4-industrial-rfq" / "benchmark-2026-q4.json"

LANG_MAP = {
    "en": "label_en",
    "zh": "label_zh",
    "zh-cn": "label_zh",
    "de": "label_de",
    "es": "label_es",
}

SECTION_MAP = {
    "regions": ("regions", "count", "share_pct"),
    "verticals": ("verticals", "count", "share_pct"),
    "modes": ("procurement_modes", "count", "share_pct"),
    "certs": ("certifications", "mentions", "mention_rate_pct"),
    "certifications": ("certifications", "mentions", "mention_rate_pct"),
    "countries": ("top_countries", "count", "share_pct"),
}

HEADERS = {
    "en": ("Key", "Label", "Count", "Share (%)"),
    "zh": ("标识", "名称", "数量", "占比 (%)"),
    "de": ("Schlüssel", "Bezeichnung", "Anzahl", "Anteil (%)"),
    "es": ("Clave", "Etiqueta", "Cantidad", "Cuota (%)"),
}


def load_benchmark(path: Path = JSON_PATH) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def query_section(
    data: dict[str, Any],
    section: str,
    lang: str = "en",
    top: int | None = None,
    contains: str | None = None,
) -> list[dict[str, Any]]:
    norm_lang = lang.lower()
    if norm_lang not in LANG_MAP:
        raise ValueError(f"Unsupported language: {lang}. Choose from en, zh, de, es.")
    label_key = LANG_MAP[norm_lang]

    if section == "summary":
        return [
            {
                "key": "snapshot_date",
                "label": data["snapshot_date"],
                "count": data["sample_size"],
                "share_pct": 100.0,
            },
            {
                "key": "non_us_markets",
                "label": "Non-US Markets" if norm_lang == "en" else ("非美市场" if norm_lang.startswith("zh") else ("Märkte außerhalb der USA" if norm_lang == "de" else "Mercados fuera de EE. UU.")),
                "count": int(data["sample_size"]) - next(int(c["count"]) for c in data["top_countries"] if c["iso2"] == "US"),
                "share_pct": data["non_us_share_pct"],
            },
            {
                "key": "commercial_non_tender",
                "label": "Commercial Non-Tender Direct" if norm_lang == "en" else ("商业非招标直采" if norm_lang.startswith("zh") else ("Direktbeschaffung ohne Ausschreibung" if norm_lang == "de" else "Compra comercial directa")),
                "count": data["commercial_non_tender_count"],
                "share_pct": data["commercial_non_tender_pct"],
            },
        ]

    if section not in SECTION_MAP:
        raise ValueError(f"Unsupported section: {section}")

    json_key, count_key, pct_key = SECTION_MAP[section]
    rows: list[dict[str, Any]] = []
    for item in data[json_key]:
        row = {
            "key": item["key"],
            "label": item[label_key],
            "count": item[count_key],
            "share_pct": item[pct_key],
        }
        if contains:
            needle = contains.lower()
            haystack = " ".join(
                str(item.get(k, "")).lower() for k in ("key", "label_en", "label_zh", "label_de", "label_es")
            )
            if needle not in haystack:
                continue
        rows.append(row)

    if top is not None:
        if top <= 0:
            raise ValueError("--top must be a positive integer (>= 1).")
        rows = rows[:top]
    return rows


def format_output(rows: list[dict[str, Any]], fmt: str, lang: str = "en") -> str:
    h_lang = "zh" if lang.lower().startswith("zh") else lang.lower()
    _, h_label, h_count, h_pct = HEADERS.get(h_lang, HEADERS["en"])

    if fmt == "json":
        return json.dumps(rows, ensure_ascii=False, indent=2)

    if fmt == "csv":
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=["key", "label", "count", "share_pct"])
        writer.writeheader()
        writer.writerows(rows)
        return buf.getvalue().strip()

    if fmt == "markdown":
        lines = [
            f"| {h_label} | {h_count} | {h_pct} |",
            "|---|---:|---:|",
        ]
        for r in rows:
            lines.append(f"| {r['label']} | {r['count']} | {r['share_pct']}% |")
        return "\n".join(lines)

    # Plain aligned ASCII table
    col1_w = max([len(h_label)] + [len(str(r["label"])) for r in rows])
    lines = [
        f"{h_label:<{col1_w}}  {h_count:>8}  {h_pct:>10}",
        "-" * (col1_w + 22),
    ]
    for r in rows:
        lines.append(f"{str(r['label']):<{col1_w}}  {str(r['count']):>8}  {str(r['share_pct']) + '%':>10}")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Query the 2026 Q4 Global Industrial Direct-Sourcing Benchmark (N=753)."
    )
    parser.add_argument(
        "--section",
        default="regions",
        choices=["summary", "regions", "verticals", "modes", "certs", "certifications", "countries"],
        help="Dataset slice to query.",
    )
    parser.add_argument(
        "--lang",
        default="en",
        choices=["en", "zh", "zh-cn", "de", "es"],
        help="Output language.",
    )
    parser.add_argument(
        "--format",
        default="table",
        choices=["table", "markdown", "json", "csv"],
        help="Output format.",
    )
    parser.add_argument("--top", type=int, default=None, help="Limit results to top N rows.")
    parser.add_argument("--filter", dest="contains", default=None, help="Case-insensitive substring filter.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    data = load_benchmark()
    rows = query_section(data, args.section, lang=args.lang, top=args.top, contains=args.contains)
    print(format_output(rows, fmt=args.format, lang=args.lang))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
