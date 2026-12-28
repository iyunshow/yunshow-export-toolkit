#!/usr/bin/env python3
"""Deterministic integrity verifier for the YunShow Industrial Sourcing Benchmark dataset.

Zero external dependencies (Python 3.9+ standard library only).
Validates:
1. Mathematical cross-totals across regions, verticals, and procurement modes.
2. Exact JSON <-> CSV parity across the flat benchmark CSV and all 5 normalized tables.
3. Four-language completeness (EN / ZH / DE / ES) with zero Chinese character leakage into non-ZH columns.
4. Frictionless Data package resource existence and required repository documentation parity.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = ROOT / "datasets" / "2026-q4-industrial-rfq"
JSON_PATH = DATASET_DIR / "benchmark-2026-q4.json"
FLAT_CSV_PATH = DATASET_DIR / "2026-q4-industrial-rfq-benchmark.csv"
TABLES_DIR = DATASET_DIR / "tables"
DATAPACKAGE_PATH = DATASET_DIR / "datapackage.json"
SCHEMA_PATH = DATASET_DIR / "schema" / "benchmark.schema.json"

CJK_RE = re.compile(r"[\u4e00-\u9fff\u3000-\u303f\uff01-\uff0f\uff1a-\uff20]")


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def verify_all(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    dataset_dir = root / "datasets" / "2026-q4-industrial-rfq"
    json_path = dataset_dir / "benchmark-2026-q4.json"
    flat_csv_path = dataset_dir / "2026-q4-industrial-rfq-benchmark.csv"
    tables_dir = dataset_dir / "tables"
    datapackage_path = dataset_dir / "datapackage.json"
    schema_path = dataset_dir / "schema" / "benchmark.schema.json"

    required_files = [
        root / "README.md",
        root / "README.en.md",
        root / "README.zh-CN.md",
        root / "README.de.md",
        root / "README.es.md",
        root / "CITATION.cff",
        root / "CHANGELOG.md",
        root / "LICENSE",
        root / "llms.txt",
        json_path,
        flat_csv_path,
        datapackage_path,
        schema_path,
        dataset_dir / "README.md",
        dataset_dir / "README.zh-CN.md",
        dataset_dir / "README.de.md",
        dataset_dir / "README.es.md",
        tables_dir / "regions.csv",
        tables_dir / "verticals.csv",
        tables_dir / "procurement_modes.csv",
        tables_dir / "certifications.csv",
        tables_dir / "top_countries.csv",
    ]
    for path in required_files:
        if not path.is_file():
            errors.append(f"Missing required file: {path.relative_to(root)}")
    if errors:
        return errors

    data: dict[str, Any] = json.loads(json_path.read_text(encoding="utf-8"))
    sample_size = int(data["sample_size"])

    # 1. Mathematical cross-totals
    region_sum = sum(int(r["count"]) for r in data["regions"])
    vertical_sum = sum(int(v["count"]) for v in data["verticals"])
    mode_sum = sum(int(m["count"]) for m in data["procurement_modes"])

    if region_sum != sample_size:
        errors.append(f"Region counts sum to {region_sum}, expected {sample_size}")
    if vertical_sum != sample_size:
        errors.append(f"Vertical counts sum to {vertical_sum}, expected {sample_size}")
    if mode_sum != sample_size:
        errors.append(f"Procurement mode counts sum to {mode_sum}, expected {sample_size}")

    commercial_sum = 0
    tender_sum = 0
    for region in data["regions"]:
        direct = int(region["commercial_direct"])
        tender = int(region["public_tender"])
        total = int(region["count"])
        commercial_sum += direct
        tender_sum += tender
        if direct + tender != total:
            errors.append(
                f"Region {region['key']}: commercial_direct ({direct}) + public_tender ({tender}) != count ({total})"
            )
        expected_pct = round(direct / total * 100.0, 1)
        if abs(float(region["commercial_pct"]) - expected_pct) > 0.11:
            errors.append(
                f"Region {region['key']}: commercial_pct {region['commercial_pct']} != {expected_pct}"
            )

    if commercial_sum != int(data["commercial_non_tender_count"]):
        errors.append(
            f"Regional commercial_direct sum ({commercial_sum}) != commercial_non_tender_count ({data['commercial_non_tender_count']})"
        )

    us_entry = next((c for c in data["top_countries"] if c["iso2"] == "US"), None)
    if us_entry is None:
        errors.append("Missing US entry in top_countries")
    else:
        non_us_pct = round((sample_size - int(us_entry["count"])) / sample_size * 100.0, 1)
        if abs(float(data["non_us_share_pct"]) - non_us_pct) > 0.11:
            errors.append(f"non_us_share_pct {data['non_us_share_pct']} != computed {non_us_pct}")

    # 2. Four-language completeness & CJK leak check across JSON records
    for section in ("regions", "verticals", "procurement_modes", "certifications", "top_countries"):
        for item in data[section]:
            for lang_field in ("label_en", "label_zh", "label_de", "label_es"):
                val = str(item.get(lang_field, "")).strip()
                if not val:
                    errors.append(f"Empty {lang_field} in {section}/{item.get('key')}")
                if lang_field != "label_zh" and CJK_RE.search(val):
                    errors.append(f"CJK character leaked into {lang_field} in {section}/{item.get('key')}: {val}")

    # 3. Verify normalized tables match JSON exact counts
    table_checks = [
        ("regions.csv", data["regions"], "count"),
        ("verticals.csv", data["verticals"], "count"),
        ("procurement_modes.csv", data["procurement_modes"], "count"),
        ("certifications.csv", data["certifications"], "mentions"),
        ("top_countries.csv", data["top_countries"], "count"),
    ]
    for filename, expected_items, count_field in table_checks:
        rows = read_csv_rows(tables_dir / filename)
        if len(rows) != len(expected_items):
            errors.append(f"{filename}: {len(rows)} rows != {len(expected_items)} JSON entries")
            continue
        for row, item in zip(rows, expected_items):
            if row["key"] != item["key"]:
                errors.append(f"{filename}: key mismatch {row['key']} != {item['key']}")
            if int(row[count_field]) != int(item[count_field]):
                errors.append(f"{filename}/{row['key']}: count mismatch {row[count_field]} != {item[count_field]}")
            for lf in ("label_en", "label_de", "label_es"):
                if CJK_RE.search(row[lf]):
                    errors.append(f"{filename}/{row['key']}: CJK leak in {lf}: {row[lf]}")

    # 4. Verify flat CSV parity (row count, numeric values, and zero CJK leak)
    flat_rows = read_csv_rows(flat_csv_path)
    expected_flat_map: dict[tuple[str, str], tuple[int, float]] = {}
    for cat, sec, ck, pk in [
        ("region", "regions", "count", "share_pct"),
        ("vertical", "verticals", "count", "share_pct"),
        ("procurement_mode", "procurement_modes", "count", "share_pct"),
        ("certification", "certifications", "mentions", "mention_rate_pct"),
        ("top_country", "top_countries", "count", "share_pct"),
    ]:
        for item in data[sec]:
            expected_flat_map[(cat, item["key"])] = (int(item[ck]), float(item[pk]))
            calc_pct = round(int(item[ck]) / sample_size * 100.0, 1)
            if abs(float(item[pk]) - calc_pct) > 0.11:
                errors.append(f"{sec}/{item['key']}: {pk} {item[pk]} != computed {calc_pct}")

    if len(flat_rows) != len(expected_flat_map):
        errors.append(f"Flat CSV row count {len(flat_rows)} != expected {len(expected_flat_map)}")
    for row in flat_rows:
        pair = (row.get("category", ""), row.get("key", ""))
        if pair not in expected_flat_map:
            errors.append(f"Flat CSV unexpected row: {pair}")
        else:
            exp_c, exp_p = expected_flat_map[pair]
            if int(row["count"]) != exp_c or abs(float(row["share_pct"]) - exp_p) > 0.05:
                errors.append(f"Flat CSV numeric mismatch for {pair}: ({row['count']}, {row['share_pct']}) != ({exp_c}, {exp_p})")
        for lf in ("label_en", "label_de", "label_es"):
            if not row.get(lf, "").strip():
                errors.append(f"Flat CSV missing {lf} for {row.get('category')}/{row.get('key')}")
            if CJK_RE.search(row.get(lf, "")):
                errors.append(f"Flat CSV CJK leak in {lf}: {row.get(lf)}")

    # Verify commercial_non_tender_pct and region top_countries subset consistency
    expected_comm_pct = round(int(data["commercial_non_tender_count"]) / sample_size * 100.0, 1)
    if abs(float(data["commercial_non_tender_pct"]) - expected_comm_pct) > 0.11:
        errors.append(f"commercial_non_tender_pct {data['commercial_non_tender_pct']} != {expected_comm_pct}")

    top20_by_iso = {c["iso2"]: int(c["count"]) for c in data["top_countries"]}
    for region in data["regions"]:
        sub_sum = sum(int(tc["count"]) for tc in region.get("top_countries", []))
        if sub_sum > int(region["count"]):
            errors.append(f"Region {region['key']} top_countries sum ({sub_sum}) > region count ({region['count']})")
        for tc in region.get("top_countries", []):
            if tc["iso2"] in top20_by_iso and top20_by_iso[tc["iso2"]] != int(tc["count"]):
                errors.append(f"Country {tc['iso2']} count mismatch between regions and top_countries")

    # 5. Verify Frictionless datapackage resources exist & validate JSON against benchmark.schema.json
    dp = json.loads(datapackage_path.read_text(encoding="utf-8"))
    for res in dp.get("resources", []):
        res_path = dataset_dir / res["path"]
        if not res_path.is_file():
            errors.append(f"datapackage.json references missing resource: {res['path']}")

    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    for req_field in schema.get("required", []):
        if req_field not in data:
            errors.append(f"JSON missing schema-required field: {req_field}")
    for prop_name, rules in schema.get("properties", {}).items():
        if prop_name not in data:
            continue
        val = data[prop_name]
        ptype = rules.get("type")
        if ptype == "integer" and not (isinstance(val, int) and not isinstance(val, bool)):
            errors.append(f"Schema type mismatch for {prop_name}: expected integer")
        elif ptype == "number" and not (isinstance(val, (int, float)) and not isinstance(val, bool)):
            errors.append(f"Schema type mismatch for {prop_name}: expected number")
        elif ptype == "array" and (not isinstance(val, list) or len(val) < int(rules.get("minItems", 0))):
            errors.append(f"Schema array validation failed for {prop_name}")
        if "minimum" in rules and isinstance(val, (int, float)) and val < rules["minimum"]:
            errors.append(f"Schema minimum violation for {prop_name}: {val} < {rules['minimum']}")
        if "maximum" in rules and isinstance(val, (int, float)) and val > rules["maximum"]:
            errors.append(f"Schema maximum violation for {prop_name}: {val} > {rules['maximum']}")

    return errors


def main() -> int:
    errors = verify_all()
    if errors:
        print("DATASET INTEGRITY CHECK FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    print(
        f"OK: Verified {data['report_id']} (N={data['sample_size']}, "
        f"{len(data['regions'])} regions, {len(data['verticals'])} verticals, "
        f"{len(data['certifications'])} certifications, {len(data['top_countries'])} top countries, "
        f"4 languages EN/ZH/DE/ES, 0 errors)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
