"""Deterministic audit checks for C01 synthetic metadata manifests.

The auditor validates metadata and split integrity. It does not judge visual
realism and cannot substitute for independent scientific evaluation.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

GROUPS = {"G0", "G1", "G2", "G3"}
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
REQUIRED = {
    "sample_id", "group_id", "label_source", "evidence_class",
    "schema_version", "config_sha256", "seed", "class_parameters",
    "nuisance_parameters", "base_family_id", "split",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    records = []
    with path.open("r", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"line {line_number}: invalid JSON: {exc}") from exc
            if not isinstance(item, dict):
                raise ValueError(f"line {line_number}: each record must be a JSON object")
            records.append(item)
    return records


def audit_records(records: list[dict[str, Any]], image_root: Path | None = None) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    seen_ids: set[str] = set()
    family_splits: dict[str, set[str]] = defaultdict(set)
    group_counts: Counter[str] = Counter()
    pair_labels: dict[str, set[str]] = defaultdict(set)

    if not records:
        errors.append("manifest contains no records")

    for index, record in enumerate(records, 1):
        missing = REQUIRED - set(record)
        if missing:
            errors.append(f"record {index}: missing fields {sorted(missing)}")
            continue

        sample_id = record["sample_id"]
        if not isinstance(sample_id, str) or not sample_id.strip():
            errors.append(f"record {index}: sample_id must be a non-empty string")
        elif sample_id in seen_ids:
            errors.append(f"record {index}: duplicate sample_id {sample_id!r}")
        else:
            seen_ids.add(sample_id)

        group = record["group_id"]
        if group not in GROUPS:
            errors.append(f"record {index}: invalid group_id {group!r}")
        else:
            group_counts[group] += 1

        if record["label_source"] != "PRE_RENDER_SCENE_CONFIGURATION":
            errors.append(f"record {index}: unsupported label source")
        if record["evidence_class"] != "SYNTHETIC":
            errors.append(f"record {index}: evidence_class must be SYNTHETIC")
        if not isinstance(record["seed"], int) or isinstance(record["seed"], bool):
            errors.append(f"record {index}: seed must be an integer")
        if not isinstance(record["config_sha256"], str) or not SHA256_RE.fullmatch(record["config_sha256"]):
            errors.append(f"record {index}: config_sha256 must be 64 lowercase hex characters")

        family = record["base_family_id"]
        split = record["split"]
        if not isinstance(family, str) or not family.strip():
            errors.append(f"record {index}: base_family_id must be non-empty")
        elif split not in {"train", "validation", "test"}:
            errors.append(f"record {index}: split must be train, validation or test")
        else:
            family_splits[family].add(split)

        pair_id = record.get("counterfactual_pair_id")
        if pair_id is not None and group in GROUPS:
            pair_labels[pair_id].add(group)

        image_hash = record.get("image_sha256")
        image_relpath = record.get("image_path")
        if image_hash is not None:
            if not isinstance(image_hash, str) or not SHA256_RE.fullmatch(image_hash):
                errors.append(f"record {index}: image_sha256 is malformed")
            elif image_root is not None:
                if not image_relpath:
                    errors.append(f"record {index}: image_path required when checking image hashes")
                else:
                    image_path = (image_root / image_relpath).resolve()
                    root = image_root.resolve()
                    if root not in image_path.parents and image_path != root:
                        errors.append(f"record {index}: image_path escapes image_root")
                    elif not image_path.is_file():
                        errors.append(f"record {index}: image file missing: {image_relpath}")
                    elif sha256_file(image_path) != image_hash:
                        errors.append(f"record {index}: image SHA-256 mismatch: {image_relpath}")

    missing_groups = sorted(GROUPS - set(group_counts))
    if missing_groups:
        warnings.append(f"groups absent from manifest: {missing_groups}")

    for family, splits in sorted(family_splits.items()):
        if len(splits) > 1:
            errors.append(f"base family {family!r} crosses dataset splits: {sorted(splits)}")

    for pair_id, labels in sorted(pair_labels.items()):
        if len(labels) > 1:
            errors.append(f"counterfactual pair {pair_id!r} changes group label: {sorted(labels)}")

    return {
        "status": "PASS" if not errors else "FAIL",
        "records": len(records),
        "group_counts": dict(sorted(group_counts.items())),
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a C01 JSONL metadata manifest.")
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--image-root", type=Path)
    args = parser.parse_args()
    try:
        result = audit_records(load_jsonl(args.manifest), args.image_root)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
