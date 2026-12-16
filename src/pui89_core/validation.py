"""Dataset integrity and policy checks for PUI89 synthetic records."""
from collections import Counter
from typing import Any
from .topics import TOPIC_BY_CODE

def validate_records(records: list[dict[str, Any]]) -> dict[str, Any]:
    errors: list[str] = []; warnings: list[str] = []
    if not records: errors.append("dataset is empty")
    seen: set[str] = set(); labels = Counter(); topics = set()
    for i, row in enumerate(records):
        prefix = f"row[{i}]"; required = {"record_id", "topic_code", "synthetic_only", "inputs", "ground_truth", "seed"}
        missing = required - row.keys()
        if missing: errors.append(f"{prefix}: missing fields {sorted(missing)}"); continue
        if row["record_id"] in seen: errors.append(f"{prefix}: duplicate record_id")
        seen.add(row["record_id"]); topics.add(row["topic_code"])
        if row["topic_code"] not in TOPIC_BY_CODE: errors.append(f"{prefix}: unknown topic code")
        if row["synthetic_only"] is not True: errors.append(f"{prefix}: synthetic_only must be true for this pipeline")
        gt = row["ground_truth"]
        if not isinstance(gt, dict) or gt.get("source_type") != "deterministic_rule": errors.append(f"{prefix}: ground truth must have deterministic_rule provenance")
        elif gt.get("status") not in {"KNOWN", "UNKNOWN"}: errors.append(f"{prefix}: invalid ground-truth status")
        elif gt.get("status") == "KNOWN": labels[str(gt.get("value"))] += 1
        if "prediction" in row or "pseudo_label" in row: errors.append(f"{prefix}: model predictions/pseudo-labels cannot be ground truth fields")
    if len(topics) > 1: warnings.append("multiple topics in one dataset; split before topic-specific evaluation")
    return {"status": "PASS" if not errors else "FAIL", "record_count": len(records), "topic_codes": sorted(topics), "label_counts": dict(sorted(labels.items())), "errors": errors, "warnings": warnings, "human_annotation_used": False, "pseudo_labels_used": False}
