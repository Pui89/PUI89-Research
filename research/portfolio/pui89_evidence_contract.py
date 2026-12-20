"""Shared evidence/ground-truth contract for all PUI89 research topics.

This module audits records; it does not simulate physics, create labels from
predictions, or assert that a synthetic scene is physically realistic.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

TOPICS = {"C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02"}
EVIDENCE = {"SYNTHETIC","SIMULATED","BENCH","PHYSICAL"}
LABEL_SOURCES = {
    "SIMULATOR_STATE", "GEOMETRY", "PHYSICS",
    "DIRECT_SENSOR_MEASUREMENT", "CONTROLLED_FAULT_INJECTION",
    "TRACEABLE_METADATA", "UNKNOWN",
}
SPLITS = {"train","validation","test"}
SHA256 = re.compile(r"^[0-9a-f]{64}$")
REQUIRED = {
    "topic_id","sample_id","evidence_class","label_source","ground_truth",
    "unknown_reason","scenario_config_sha256","seed","base_family_id","split",
}

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def load_jsonl(path: Path):
    rows = []
    with path.open("r", encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"line {line_no}: invalid JSON: {exc}") from exc
            if not isinstance(row, dict):
                raise ValueError(f"line {line_no}: record must be an object")
            rows.append(row)
    return rows

def audit_records(records):
    errors, warnings = [], []
    seen, family_splits = set(), defaultdict(set)
    if not records:
        errors.append("manifest is empty")
    for i, row in enumerate(records, 1):
        missing = REQUIRED - set(row)
        if missing:
            errors.append(f"record {i}: missing {sorted(missing)}")
            continue
        topic = row["topic_id"]
        if topic not in TOPICS:
            errors.append(f"record {i}: unknown topic_id {topic!r}")
        sid = row["sample_id"]
        if not isinstance(sid, str) or not sid.strip():
            errors.append(f"record {i}: sample_id must be non-empty")
        elif sid in seen:
            errors.append(f"record {i}: duplicate sample_id {sid!r}")
        else:
            seen.add(sid)
        if row["evidence_class"] not in EVIDENCE:
            errors.append(f"record {i}: invalid evidence_class")
        source = row["label_source"]
        if source not in LABEL_SOURCES:
            errors.append(f"record {i}: prohibited or unknown label_source {source!r}")
        gt = row["ground_truth"]
        reason = row["unknown_reason"]
        if source == "UNKNOWN":
            if gt is not None or not isinstance(reason, str) or not reason.strip():
                errors.append(f"record {i}: UNKNOWN requires null ground_truth and a reason")
        elif not isinstance(gt, dict) or not gt:
            errors.append(f"record {i}: supported ground truth requires a non-empty object")
        if not isinstance(row["scenario_config_sha256"], str) or not SHA256.fullmatch(row["scenario_config_sha256"]):
            errors.append(f"record {i}: scenario_config_sha256 must be 64 lowercase hex characters")
        if not isinstance(row["seed"], int) or isinstance(row["seed"], bool):
            errors.append(f"record {i}: seed must be an integer")
        family, split = row["base_family_id"], row["split"]
        if not isinstance(family, str) or not family.strip():
            errors.append(f"record {i}: base_family_id must be non-empty")
        elif split not in SPLITS:
            errors.append(f"record {i}: invalid split")
        else:
            family_splits[family].add(split)
    for family, splits in sorted(family_splits.items()):
        if len(splits) > 1:
            errors.append(f"base family {family!r} leaks across splits {sorted(splits)}")
    return {"status":"PASS" if not errors else "FAIL",
            "records":len(records),"errors":errors,"warnings":warnings}

def main():
    parser = argparse.ArgumentParser(description="Audit a PUI89 topic evidence JSONL manifest.")
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        result = audit_records(load_jsonl(args.manifest))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
