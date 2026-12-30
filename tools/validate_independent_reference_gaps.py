#!/usr/bin/env python3
"""Fail-closed validator for the PUI89 independent-reference coverage register.

It checks implementation mapping and status accounting only. It does not establish
physical ground truth, simulator fidelity, calibration, rights clearance, novelty,
or Q1 readiness.
"""
from __future__ import annotations
import argparse
import ast
import json
from pathlib import Path

TOPICS = ("C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02")
GAP_CLASSES = {"INTERNAL_RULE_RECOMPUTATION_CANDIDATE_ONLY","SEPARATE_REFERENCE_SOURCE_REQUIRED"}
FORBIDDEN_PROMOTIONS = {
    "independent_physical_reference_status": {"PASS","VERIFIED","AVAILABLE"},
    "physical_validation_status": {"PASS","VERIFIED","COMPLETED"},
    "q1_readiness": {"READY","SUBMISSION_READY","CLEARED"},
}

def validate(data: dict, root: Path | None = None) -> list[str]:
    errors = []
    if data.get("status") not in {
        "GAP_OPEN_ALL_TOPICS", "ANALYTICAL_REFERENCE_CANDIDATES_IMPLEMENTED_PENDING_CI",
        "ANALYTICAL_REFERENCE_CANDIDATES_TESTS_PASS_PHYSICAL_GAPS_OPEN",
    }:
        errors.append("unrecognized portfolio status")
    policy = data.get("policy", {})
    required_false = (
        "generator_derived_synthetic_labels_are_independent_reference",
        "synthetic_seed_replicates_are_physical_validation",
        "model_predictions_are_ground_truth",
        "human_annotation_or_pseudo_labels_permitted",
        "unknown_is_safe",
        "independent_analytical_references_are_physical_ground_truth",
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
    for topic in TOPICS:
        row = by_id.get(topic)
        if row is None:
            continue
        if row.get("synthetic_ground_truth_status") != "GENERATOR_DERIVED_SYNTHETIC_ONLY":
            errors.append(f"{topic}: synthetic ground truth must remain generator-derived only")
        if row.get("independent_computational_reference_status") not in {
            "NOT_IMPLEMENTED", "IMPLEMENTED_CANDIDATE_PENDING_CI",
            "IMPLEMENTED_ANALYTICAL_CANDIDATE_TESTS_PASS",
        }:
            errors.append(f"{topic}: invalid computational-reference status")
        if row.get("reference_gap_class") not in GAP_CLASSES:
            errors.append(f"{topic}: invalid or missing reference_gap_class")
        if row.get("independent_physical_reference_status") != "NOT_AVAILABLE":
            errors.append(f"{topic}: physical reference must remain NOT_AVAILABLE")
        if row.get("physical_validation_status") != "NOT_PERFORMED":
            errors.append(f"{topic}: physical validation must remain NOT_PERFORMED")
        if row.get("q1_readiness") != "BLOCKED":
            errors.append(f"{topic}: Q1 readiness must remain BLOCKED")
        if row.get("synthetic_reference_candidate_audit_status") != "COMPLETE":
            errors.append(f"{topic}: synthetic reference candidate audit must be COMPLETE")
        if row.get("synthetic_reference_candidate_audit_seed_count") != 10 or row.get("synthetic_reference_candidate_audit_records") != 12000:
            errors.append(f"{topic}: synthetic reference candidate audit must cover 10 seeds and 12,000 records")
        eval_count = row.get("synthetic_reference_candidate_audit_evaluable")
        agree_count = row.get("synthetic_reference_candidate_audit_agreement")
        disagree_count = row.get("synthetic_reference_candidate_audit_disagreement")
        coverage = row.get("synthetic_reference_candidate_audit_coverage_rate")
        rate = row.get("synthetic_reference_candidate_audit_agreement_rate")
        if not all(isinstance(v, int) and not isinstance(v, bool) and v >= 0 for v in (eval_count, agree_count, disagree_count)):
            errors.append(f"{topic}: invalid candidate audit counts")
        elif agree_count + disagree_count != eval_count or eval_count > 12000:
            errors.append(f"{topic}: candidate audit count arithmetic mismatch")
        for label, value in (("coverage", coverage), ("agreement_rate", rate)):
            if not isinstance(value, (int, float)) or isinstance(value, bool) or not 0 <= value <= 1:
                errors.append(f"{topic}: invalid candidate audit {label}")
        if row.get("independent_computational_reference_status") != "NOT_IMPLEMENTED":
            if row.get("independent_computational_reference_module") != "pui89_core.independent_references":
                errors.append(f"{topic}: incorrect reference module mapping")
            if not isinstance(row.get("independent_computational_reference_function"), str):
                errors.append(f"{topic}: missing reference function mapping")
            if row.get("independent_reference_test_status") not in {"PENDING_CI","PASS"}:
                errors.append(f"{topic}: invalid reference test status")
        if not isinstance(row.get("next_required_evidence"), str) or len(row["next_required_evidence"].strip()) < 30:
            errors.append(f"{topic}: next_required_evidence is missing or underspecified")
        for key, forbidden in FORBIDDEN_PROMOTIONS.items():
            if str(row.get(key, "")).upper() in forbidden:
                errors.append(f"{topic}: forbidden evidence promotion in {key}")
    if root is not None:
        source = root / "src/pui89_core/independent_references.py"
        if not source.exists():
            errors.append("independent reference module is missing")
        else:
            tree = ast.parse(source.read_text(encoding="utf-8"))
            defined = {node.name for node in ast.walk(tree) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))}
            for topic, row in by_id.items():
                fn = row.get("independent_computational_reference_function")
                if row.get("independent_computational_reference_status") != "NOT_IMPLEMENTED" and fn not in defined:
                    errors.append(f"{topic}: mapped reference function {fn!r} is not defined")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", nargs="?", default="config/independent_reference_gaps.v1.json")
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    root = Path(args.root)
    data = json.loads((root / args.manifest).read_text(encoding="utf-8"))
    errors = validate(data, root)
    implemented = sum(row.get("independent_computational_reference_status") != "NOT_IMPLEMENTED"
                      for row in data.get("topics", []))
    print(json.dumps({
        "status": "REFERENCE_REGISTER_VALID" if not errors else "HOLD",
        "topic_count": len(data.get("topics", [])),
        "analytical_reference_candidates_mapped": implemented,
        "independent_physical_references_available": 0,
        "physical_validation_performed": False,
        "q1_ready": False,
        "errors": errors,
    }, indent=2))
    return 0 if not errors else 2

if __name__ == "__main__":
    raise SystemExit(main())
