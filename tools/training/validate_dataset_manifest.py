#!/usr/bin/env python3
"""Fail-closed PUI89 dataset rights/provenance gate. Python standard library only."""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

REQUIRED = (
    "sample_id", "source_url", "source_owner", "licence_name",
    "commercial_training", "commercial_deployment", "rights_evidence_url",
    "rights_review", "origin_country", "beneficial_owner_country",
    "processing_country", "china_control_review", "provenance_review",
    "group_id", "split", "label_status", "privacy_review",
    "product_id", "topic_id", "workstream_id", "asset_sha256",
)
PRODUCT_IDS = {"coconut-harvest-ai", "sentinel", "ai-home", "ai-nomad", "global-suv", "step-through-scooter"}
TOPIC_PRODUCTS = {"C01":"coconut-harvest-ai","C02":"coconut-harvest-ai","S01":"sentinel","S02":"sentinel","H01":"ai-home","H02":"ai-home","N01":"ai-nomad","N02":"ai-nomad","V01":"global-suv","V02":"global-suv","M01":"step-through-scooter","M02":"step-through-scooter"}
CANONICAL_TOPIC_IDS = set(TOPIC_PRODUCTS)
BLOCKED_COUNTRY_TOKENS = {"china", "prc", "people's republic of china", "mainland china"}
UNKNOWN_VALUES = {"unknown", "not disclosed", "n/a", "tbd"}
VALID_SPLITS = {"train", "validation", "test"}
PASS_VALUES = {"pass", "approved", "verified", "true"}

def norm(value):
    return str(value).strip().lower() if value is not None else ""

def valid_http_url(value):
    try:
        parsed = urlsplit(str(value))
        return parsed.scheme in {"http", "https"} and bool(parsed.netloc)
    except ValueError:
        return False

def validate_record(record, line_no):
    errors = []
    if not isinstance(record, dict):
        return [f"line {line_no}: record must be a JSON object"]
    for key in REQUIRED:
        if key not in record or record[key] in (None, ""):
            errors.append(f"line {line_no}: missing required field '{key}'")
    if errors:
        return errors
    for key in ("commercial_training", "commercial_deployment"):
        if record[key] is not True:
            errors.append(f"line {line_no}: {key} must be explicitly true")
    # Media origin and media rights-holder country are provenance fields, not technology origin.
    # China-origin media is permitted under the current PUI89 data-source exception.
    for key in ("origin_country", "beneficial_owner_country"):
        value = norm(record[key])
        if value in UNKNOWN_VALUES:
            errors.append(f"line {line_no}: unresolved {key}")
    # Processing infrastructure remains subject to the PUI89 technology-origin exclusion.
    value = norm(record["processing_country"])
    if any(token in value for token in BLOCKED_COUNTRY_TOKENS):
        errors.append(f"line {line_no}: China-based processing is prohibited in processing_country")
    if value in UNKNOWN_VALUES:
        errors.append(f"line {line_no}: unresolved processing_country")
    for key, message in (
        ("rights_review", "written commercial rights review has not passed"),
        ("china_control_review", "China-origin/control exclusion review has not passed"),
        ("provenance_review", "data provenance review has not passed"),
        ("label_status", "labels are not verified/approved"),
        ("privacy_review", "privacy/consent review has not passed"),
    ):
        if norm(record[key]) not in PASS_VALUES:
            errors.append(f"line {line_no}: {message}")
    if norm(record["split"]) not in VALID_SPLITS:
        errors.append(f"line {line_no}: split must be train, validation, or test")
    if record["product_id"] not in PRODUCT_IDS:
        errors.append(f"line {line_no}: product_id is not one of the six active products")
    if record["topic_id"] not in CANONICAL_TOPIC_IDS:
        errors.append(f"line {line_no}: topic_id must be one of the canonical topic IDs C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01, M02")
    elif record["product_id"] != TOPIC_PRODUCTS[record["topic_id"]]:
        errors.append(f"line {line_no}: topic/product ownership mismatch for {record['topic_id']}")
    if record["workstream_id"] != record["topic_id"]:
        errors.append(f"line {line_no}: legacy workstream_id must match canonical topic_id")
    if not re.fullmatch(r"[0-9a-fA-F]{64}", str(record["asset_sha256"])):
        errors.append(f"line {line_no}: asset_sha256 must be a 64-character SHA-256 hex digest")
    for key in ("source_url", "rights_evidence_url"):
        if not valid_http_url(record[key]):
            errors.append(f"line {line_no}: {key} must be a valid HTTP(S) URL")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="JSONL dataset manifest")
    args = parser.parse_args()
    if not args.manifest.is_file():
        print(f"FAIL: manifest not found: {args.manifest}", file=sys.stderr)
        return 2
    errors, count, groups, sample_ids = [], 0, {}, set()
    with args.manifest.open(encoding="utf-8") as handle:
        for line_no, raw in enumerate(handle, 1):
            if not raw.strip() or raw.lstrip().startswith("#"):
                continue
            count += 1
            try:
                record = json.loads(raw)
            except json.JSONDecodeError as exc:
                errors.append(f"line {line_no}: invalid JSON: {exc}")
                continue
            errors.extend(validate_record(record, line_no))
            if isinstance(record, dict):
                sample_id = record.get("sample_id")
                if sample_id:
                    if sample_id in sample_ids:
                        errors.append(f"line {line_no}: duplicate sample_id '{sample_id}'")
                    sample_ids.add(sample_id)
                if record.get("group_id") and record.get("split") in VALID_SPLITS:
                    groups.setdefault(record["group_id"], set()).add(record["split"])
    for group_id, splits in groups.items():
        if len(splits) > 1:
            errors.append(f"group leakage: group_id '{group_id}' appears in {sorted(splits)}")
    if count == 0:
        errors.append("manifest contains no samples")
    if errors:
        print(f"HOLD: {len(errors)} issue(s); training must not start.")
        for item in errors:
            print(f"- {item}")
        return 1
    print(f"PASS: {count} manifest record(s) passed the declared rights/provenance/label/privacy gate.")
    print("Metadata validation only; this does not independently verify licences or train a model.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
