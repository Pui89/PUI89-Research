#!/usr/bin/env python3
"""Fail-closed PUI89 dataset rights/provenance gate. Python standard library only."""
import argparse
import json
import sys
from pathlib import Path

REQUIRED = (
    "sample_id", "source_url", "source_owner", "licence_name",
    "commercial_training", "commercial_deployment", "rights_evidence_url",
    "origin_country", "beneficial_owner_country", "processing_country",
    "group_id", "split", "label_status", "privacy_review",
)
BLOCKED_COUNTRY_TOKENS = {"china", "prc", "people's republic of china", "mainland china"}
VALID_SPLITS = {"train", "validation", "test"}
PASS_VALUES = {"pass", "approved", "verified", "true"}

def norm(value):
    return str(value).strip().lower() if value is not None else ""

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
    for key in ("origin_country", "beneficial_owner_country", "processing_country"):
        if norm(record[key]) in BLOCKED_COUNTRY_TOKENS:
            errors.append(f"line {line_no}: blocked China-origin/control/processing value in {key}")
        if norm(record[key]) in {"unknown", "not disclosed", "n/a", "tbd"}:
            errors.append(f"line {line_no}: unresolved {key}")
    if norm(record["label_status"]) not in PASS_VALUES:
        errors.append(f"line {line_no}: labels are not verified/approved")
    if norm(record["privacy_review"]) not in PASS_VALUES:
        errors.append(f"line {line_no}: privacy/consent review has not passed")
    if norm(record["split"]) not in VALID_SPLITS:
        errors.append(f"line {line_no}: split must be train, validation, or test")
    if not str(record["source_url"]).startswith(("https://", "http://")):
        errors.append(f"line {line_no}: source_url must be an HTTP(S) URL")
    if not str(record["rights_evidence_url"]).startswith(("https://", "http://")):
        errors.append(f"line {line_no}: rights_evidence_url must point to written evidence")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="JSONL dataset manifest")
    args = parser.parse_args()
    if not args.manifest.is_file():
        print(f"FAIL: manifest not found: {args.manifest}", file=sys.stderr)
        return 2
    errors, count, groups = [], 0, {}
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
            if isinstance(record, dict) and record.get("group_id") and record.get("split") in VALID_SPLITS:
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
    print("This validates metadata only; it does not verify the truth of licences or train a model.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
