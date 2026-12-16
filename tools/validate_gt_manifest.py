#!/usr/bin/env python3
"""Offline, standard-library validator for PUI89 synthetic/automatic-GT JSONL manifests.

Usage:
  python tools/validate_gt_manifest.py path/to/manifest.jsonl --root path/to/assets

Each JSONL record describes one sample. This tool checks schema, topic IDs,
known/UNKNOWN semantics, SHA-256 assets and group-level split leakage.
It does NOT validate scientific truth, simulator fidelity, licensing or safety.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

TOPICS = {
    "C01", "C02", "S01", "S02", "H01", "H02",
    "N01", "N02", "V01", "V02", "M01", "M02",
}
SPLITS = {"train", "validation", "test"}
REQUIRED = {
    "sample_id", "topic_id", "group_id", "split", "seed",
    "generator_version", "gt_source", "gt_rule_version",
    "label_status", "labels", "asset_path", "sha256",
}
FORBIDDEN_GT_KEYS = {
    "model_prediction", "pseudo_label", "human_annotation",
    "manual_label", "annotator_id",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inspect_forbidden(value, prefix=""):
    found = []
    if isinstance(value, dict):
        for key, child in value.items():
            key_text = str(key).lower()
            if key_text in FORBIDDEN_GT_KEYS:
                found.append(f"{prefix}{key}")
            found.extend(inspect_forbidden(child, f"{prefix}{key}."))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            found.extend(inspect_forbidden(child, f"{prefix}[{index}]."))
    return found


def validate(manifest: Path, root: Path):
    errors, warnings = [], []
    groups = {}
    seen_ids = set()
    total = 0
    with manifest.open("r", encoding="utf-8") as stream:
        for line_no, raw in enumerate(stream, 1):
            if not raw.strip():
                continue
            total += 1
            try:
                row = json.loads(raw)
            except json.JSONDecodeError as exc:
                errors.append(f"L{line_no}: invalid JSON: {exc}")
                continue
            if not isinstance(row, dict):
                errors.append(f"L{line_no}: record must be a JSON object")
                continue

            missing = REQUIRED - row.keys()
            if missing:
                errors.append(f"L{line_no}: missing fields: {', '.join(sorted(missing))}")
            sample_id = row.get("sample_id")
            if not isinstance(sample_id, str) or not sample_id.strip():
                errors.append(f"L{line_no}: sample_id must be a non-empty string")
            elif sample_id in seen_ids:
                errors.append(f"L{line_no}: duplicate sample_id {sample_id!r}")
            else:
                seen_ids.add(sample_id)

            topic = row.get("topic_id")
            if topic not in TOPICS:
                errors.append(f"L{line_no}: unsupported topic_id {topic!r}")
            split = row.get("split")
            if split not in SPLITS:
                errors.append(f"L{line_no}: split must be one of {sorted(SPLITS)}")
            group_id = row.get("group_id")
            if isinstance(group_id, str) and group_id and split in SPLITS:
                groups.setdefault(group_id, set()).add(split)

            if not isinstance(row.get("seed"), (int, str)):
                errors.append(f"L{line_no}: seed must be int or string")
            for field in ("generator_version", "gt_source", "gt_rule_version"):
                if not isinstance(row.get(field), str) or not row[field].strip():
                    errors.append(f"L{line_no}: {field} must be a non-empty string")

            status = row.get("label_status")
            labels = row.get("labels")
            if status not in {"known", "unknown"}:
                errors.append(f"L{line_no}: label_status must be known or unknown")
            if not isinstance(labels, dict):
                errors.append(f"L{line_no}: labels must be a JSON object")
            elif status == "unknown" and labels:
                errors.append(f"L{line_no}: UNKNOWN record must have empty labels")
            elif status == "known" and not labels:
                errors.append(f"L{line_no}: known record must contain at least one label")

            forbidden = inspect_forbidden(row)
            if forbidden:
                errors.append(f"L{line_no}: prohibited GT-like fields: {', '.join(forbidden)}")

            asset = row.get("asset_path")
            expected_hash = row.get("sha256")
            if not isinstance(asset, str) or not asset:
                errors.append(f"L{line_no}: asset_path must be non-empty")
            elif not isinstance(expected_hash, str) or len(expected_hash) != 64:
                errors.append(f"L{line_no}: sha256 must be 64 hexadecimal characters")
            else:
                try:
                    int(expected_hash, 16)
                    asset_path = (root / asset).resolve()
                    root_resolved = root.resolve()
                    if root_resolved not in asset_path.parents and asset_path != root_resolved:
                        errors.append(f"L{line_no}: asset_path escapes root directory")
                    elif not asset_path.is_file():
                        errors.append(f"L{line_no}: asset file not found: {asset}")
                    elif sha256_file(asset_path).lower() != expected_hash.lower():
                        errors.append(f"L{line_no}: SHA-256 mismatch: {asset}")
                except ValueError:
                    errors.append(f"L{line_no}: sha256 contains non-hex characters")

    for group_id, splits in groups.items():
        if len(splits) > 1:
            errors.append(f"group_id {group_id!r} leaks across splits: {sorted(splits)}")

    report = {
        "manifest": str(manifest),
        "asset_root": str(root),
        "records": total,
        "unique_sample_ids": len(seen_ids),
        "groups": len(groups),
        "split_leakage_groups": sum(1 for s in groups.values() if len(s) > 1),
        "errors": len(errors),
        "warnings": len(warnings),
        "status": "PASS_SCHEMA_AND_INTEGRITY" if not errors else "FAIL",
        "scope_limit": "Schema/hash/split checks only; not scientific GT validation.",
    }
    print(json.dumps(report, indent=2))
    for error in errors:
        print("ERROR:", error, file=sys.stderr)
    for warning in warnings:
        print("WARNING:", warning, file=sys.stderr)
    return 0 if not errors else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args()
    if not args.manifest.is_file():
        parser.error(f"manifest not found: {args.manifest}")
    if not args.root.is_dir():
        parser.error(f"asset root not found: {args.root}")
    raise SystemExit(validate(args.manifest, args.root))


if __name__ == "__main__":
    main()
