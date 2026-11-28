#!/usr/bin/env python3
"""Validate the six structured PUI89 prototype BOM worksheets.

Uses only the Python standard library. It checks record structure and evidence
completeness; it does not approve a component, price, supplier or purchase.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOM_DIR = ROOT / "docs" / "bom"
FILES = (
    "01-coconut-harvest-ai.csv",
    "02-pui89-sentinel.csv",
    "03-ai-home.csv",
    "04-ai-nomad.csv",
    "05-ai-global-suv.csv",
    "06-step-through-scooter.csv",
)
REQUIRED_FIELDS = (
    "line_id", "subsystem", "category", "component_or_service",
    "function_or_scope", "specification_to_define", "quantity", "unit",
    "manufacturer", "exact_part_number", "country_of_origin",
    "origin_evidence_url", "supplier", "supplier_url", "unit_price",
    "currency", "price_type", "quote_or_capture_date", "shipping_cost",
    "tax_or_duty", "lead_time", "evidence_status", "compatibility_review",
    "notes",
)
UNKNOWN = {"", "TBD", "UNKNOWN", "NOT_KNOWN"}
VALID_PRICE_TYPES = {
    "SUPPLIER_QUOTE", "PUBLIC_LIST_PRICE", "HISTORICAL_PRICE",
    "ENGINEERING_ALLOWANCE",
}


def validate() -> list[str]:
    errors: list[str] = []
    if not BOM_DIR.is_dir():
        return [f"Missing BOM directory: {BOM_DIR}"]

    actual = {p.name for p in BOM_DIR.glob("*.csv")}
    expected = set(FILES)
    for name in sorted(expected - actual):
        errors.append(f"Missing product worksheet: {name}")
    for name in sorted(actual - expected):
        errors.append(f"Unexpected CSV in product worksheet directory: {name}")

    for filename in FILES:
        path = BOM_DIR / filename
        if not path.is_file():
            continue
        try:
            with path.open("r", encoding="utf-8-sig", newline="") as handle:
                reader = csv.DictReader(handle)
                if tuple(reader.fieldnames or ()) != REQUIRED_FIELDS:
                    errors.append(f"{filename}: header does not match the required 24-field schema")
                    continue
                seen_ids: set[str] = set()
                row_count = 0
                for line_number, row in enumerate(reader, start=2):
                    row_count += 1
                    line_id = (row.get("line_id") or "").strip()
                    if not line_id:
                        errors.append(f"{filename}:{line_number}: line_id is required")
                    elif line_id in seen_ids:
                        errors.append(f"{filename}:{line_number}: duplicate line_id {line_id}")
                    seen_ids.add(line_id)

                    for field in ("subsystem", "category", "component_or_service",
                                  "function_or_scope", "specification_to_define",
                                  "quantity", "unit", "evidence_status",
                                  "compatibility_review", "notes"):
                        if not (row.get(field) or "").strip():
                            errors.append(f"{filename}:{line_number}: {field} must not be blank")

                    manufacturer = (row.get("manufacturer") or "").strip()
                    part_number = (row.get("exact_part_number") or "").strip()
                    if manufacturer not in UNKNOWN and part_number in UNKNOWN:
                        errors.append(f"{filename}:{line_number}: exact_part_number required when manufacturer is named")
                    if part_number not in UNKNOWN and manufacturer in UNKNOWN:
                        errors.append(f"{filename}:{line_number}: manufacturer required when part number is named")

                    origin = (row.get("country_of_origin") or "").strip()
                    origin_evidence = (row.get("origin_evidence_url") or "").strip()
                    if origin not in UNKNOWN and origin_evidence in UNKNOWN:
                        errors.append(f"{filename}:{line_number}: origin evidence URL required for a claimed country of origin")
                    if origin.lower() in {"china", "prc", "people's republic of china", "mainland china"}:
                        errors.append(f"{filename}:{line_number}: Chinese-origin item is outside the approved sourcing preference")

                    supplier = (row.get("supplier") or "").strip()
                    supplier_url = (row.get("supplier_url") or "").strip()
                    if supplier not in UNKNOWN and supplier_url in UNKNOWN:
                        errors.append(f"{filename}:{line_number}: supplier URL required when supplier is named")

                    price = (row.get("unit_price") or "").strip()
                    if price not in UNKNOWN:
                        currency = (row.get("currency") or "").strip()
                        price_type = (row.get("price_type") or "").strip()
                        price_date = (row.get("quote_or_capture_date") or "").strip()
                        if currency in UNKNOWN:
                            errors.append(f"{filename}:{line_number}: currency required for a stated price")
                        if price_type not in VALID_PRICE_TYPES:
                            errors.append(f"{filename}:{line_number}: price_type must be one of {sorted(VALID_PRICE_TYPES)}")
                        if price_date in UNKNOWN:
                            errors.append(f"{filename}:{line_number}: dated price evidence required")
                        if supplier_url in UNKNOWN:
                            errors.append(f"{filename}:{line_number}: supplier/source URL required for a stated price")
                if row_count == 0:
                    errors.append(f"{filename}: worksheet contains no component rows")
        except (OSError, UnicodeError, csv.Error) as exc:
            errors.append(f"{filename}: cannot read CSV: {exc}")

    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems:
            print("FAIL:", problem)
        sys.exit(1)
    print(f"PASS: {len(FILES)} product BOM worksheets match the schema and evidence rules.")
    print("NOTE: Structural validation is not component approval, cost verification or procurement authorization.")
