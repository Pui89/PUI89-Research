#!/usr/bin/env python3
"""Fail-closed validator for the PUI89 independent-reference gap register.

This validates honest status accounting only. It does not implement an oracle,
prove simulator fidelity, establish physical ground truth, or clear Q1 novelty.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

TOPICS = ("C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02")
GAP_CLASSES = {
    "INTERNAL_RULE_RECOMPUTATION_CANDIDATE_ONLY",
    "SEPARATE_REFERENCE_SOURCE_REQUIRED",
}
FORBIDDEN_PROMOTIONS = {
    "independent_computational_reference_status": {"PASS","VERIFIED","IMPLEMENTED_AND_VERIFIED"},
    "independent_physical_reference_status": {"PASS","VERIFIED","AVAILABLE"},
    "physical_validation_status": {"PASS","VERIFIED","COMPLETED"},
    "q1_readiness": {"READY","SUBMISSION_READY","CLEARED"},
}

def validate(data: dict) -> list[str]:
    errors = []
    if data.get("status") != "GAP_OPEN_ALL_TOPICS":
        errors.append("portfolio status must remain GAP_OPEN_ALL_TOPICS")
    policy = data.get("policy", {})
    required_false = (
        "generator_derived_synthetic_labels_are_independent_reference",
        "synthetic_seed_replicates_are_physical_validation",
        "model_predictions_are_ground_truth",
        "human_annotation_or_pseudo_labels_permitted",
        "unknown_is_safe",
    )
    for key in required_false:
        if policy.get(key) is not False:
            errors.append(f"policy.{key} must be false")
    rows = data.get("topics")
    if not isinstance(rows, list):
        return errors + ["topics must be a list"]
    ids = [row.get("topic_id") for row in rows if isinstance(row, dict)]
    if len(rows) != len(TOPICS) or set(ids) != set(TOPICS) or len(ids) != len(set(ids)):
        errors.append("register must contain each canonical topic exactly once")
    by_id = {row.get("topic_id"): row for row in rows if isinstance(row, dict)}
    required = {
        "synthetic_ground_truth_status": "GENERATOR_DERIVED_SYNTHETIC_ONLY",
        "independent_computational_reference_status": "NOT_IMPLEMENTED",
        "independent_physical_reference_status": "NOT_AVAILABLE",
        "physical_validation_status": "NOT_PERFORMED",
        "q1_readiness": "BLOCKED",
    }
    for topic in TOPICS:
        row = by_id.get(topic)
        if row is None:
            continue
        for key, expected in required.items():
            if row.get(key) != expected:
                errors.append(f"{topic}: {key} must remain {expected}")
        if row.get("reference_gap_class") not in GAP_CLASSES:
            errors.append(f"{topic}: invalid or missing reference_gap_class")
        if not isinstance(row.get("next_required_evidence"), str) or len(row["next_required_evidence"].strip()) < 30:
            errors.append(f"{topic}: next_required_evidence is missing or underspecified")
        for key, forbidden in FORBIDDEN_PROMOTIONS.items():
            if str(row.get(key, "")).upper() in forbidden:
                errors.append(f"{topic}: forbidden evidence promotion in {key}")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", nargs="?", default="config/independent_reference_gaps.v1.json")
    args = parser.parse_args()
    data = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    errors = validate(data)
    print(json.dumps({
        "status": "GAP_REGISTER_VALID" if not errors else "HOLD",
        "topic_count": len(data.get("topics", [])),
        "independent_computational_references_implemented": 0,
        "independent_physical_references_available": 0,
        "physical_validation_performed": False,
        "q1_ready": False,
        "errors": errors,
    }, indent=2))
    return 0 if not errors else 2

if __name__ == "__main__":
    raise SystemExit(main())
