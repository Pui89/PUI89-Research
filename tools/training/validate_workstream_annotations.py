#!/usr/bin/env python3
"""Validate PUI89 per-workstream annotation JSONL against the shared label registry."""
import argparse
import json
import sys
from pathlib import Path

REGISTRY = Path(__file__).with_name("workstream_label_schemas.json")


def load_registry(path=REGISTRY):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    rows = data.get("workstreams", [])
    registry = {row["id"]: row for row in rows}
    if len(registry) != 12 or set(registry) != {f"P{i:02d}" for i in range(1, 13)}:
        raise ValueError("registry must define each workstream P01 through P12 exactly once")
    return registry


def validate_record(record, registry, line_no):
    errors = []
    if not isinstance(record, dict):
        return [f"line {line_no}: record must be an object"]
    for field in ("sample_id", "group_id", "workstream_id", "product_id", "labels"):
        if field not in record or record[field] in (None, ""):
            errors.append(f"line {line_no}: missing {field}")
    if errors:
        return errors
    schema = registry.get(record["workstream_id"])
    if schema is None:
        return [f"line {line_no}: unknown workstream_id"]
    if record["product_id"] != schema["product_id"]:
        errors.append(f"line {line_no}: product_id does not match {record['workstream_id']}")
    labels = record["labels"]
    if not isinstance(labels, dict):
        return errors + [f"line {line_no}: labels must be an object"]
    for field in schema["label_fields"]:
        if field not in labels:
            errors.append(f"line {line_no}: missing label field '{field}'")
    for field, allowed in schema.get("enums", {}).items():
        value = labels.get(field)
        if value is not None and value not in allowed:
            errors.append(f"line {line_no}: invalid {field} value {value!r}; expected one of {allowed}")
    return errors


def validate_file(path, registry):
    errors, count, ids = [], 0, set()
    groups = {}
    with Path(path).open(encoding="utf-8") as handle:
        for line_no, raw in enumerate(handle, 1):
            if not raw.strip() or raw.lstrip().startswith("#"):
                continue
            count += 1
            try:
                record = json.loads(raw)
            except json.JSONDecodeError as exc:
                errors.append(f"line {line_no}: invalid JSON: {exc}")
                continue
            errors.extend(validate_record(record, registry, line_no))
            if isinstance(record, dict):
                sid = record.get("sample_id")
                if sid and sid in ids:
                    errors.append(f"line {line_no}: duplicate sample_id {sid!r}")
                if sid:
                    ids.add(sid)
                group, split = record.get("group_id"), record.get("split")
                if group and split in {"train", "validation", "test"}:
                    groups.setdefault(group, set()).add(split)
    for group, splits in groups.items():
        if len(splits) > 1:
            errors.append(f"group leakage: {group!r} occurs in {sorted(splits)}")
    if count == 0:
        errors.append("annotation manifest is empty")
    return count, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="Annotation JSONL file")
    parser.add_argument("--registry", type=Path, default=REGISTRY)
    args = parser.parse_args()
    if not args.manifest.is_file():
        print(f"HOLD: annotation manifest not found: {args.manifest}", file=sys.stderr)
        return 2
    try:
        registry = load_registry(args.registry)
        count, errors = validate_file(args.manifest, registry)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"HOLD: cannot load schema/manifest: {exc}", file=sys.stderr)
        return 2
    if errors:
        print(f"HOLD: {len(errors)} annotation issue(s) across {count} record(s).")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"PASS: {count} annotation record(s) match the P01-P12 label contracts.")
    print("Annotation-schema validation only; this does not verify data rights or authorize training.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
