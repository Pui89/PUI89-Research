#!/usr/bin/env python3
"""Read-only PUI89 G2 design-gate checker. Never approves or launches work."""
import argparse
import json
import sys
from pathlib import Path

REQUIRED = (
    "research_question", "falsifiable_hypothesis", "novelty_boundary_and_claims",
    "simulation_environment_and_toolchain", "independent_variables_and_ranges",
    "scenario_matrix_and_coverage", "automatic_ground_truth_definition",
    "baselines_and_comparators", "primary_metrics_and_success_thresholds",
    "data_splits_and_leakage_controls", "reproducibility_configuration",
    "resource_and_cost_budget", "risks_limitations_and_falsification",
)
PLACEHOLDERS = {"", "TBD", "TODO", "UNKNOWN", "N/A", "NOT ASSESSED", "PENDING"}

def substantive(value):
    if not isinstance(value, str):
        return False
    cleaned = value.strip()
    return bool(cleaned) and cleaned.upper() not in PLACEHOLDERS and len(cleaned) >= 12

def evaluate(topic):
    blockers = []
    if topic.get("g1_decision") != "PASS":
        blockers.append("G1 decision is not PASS")
    if not topic.get("g1_evidence_refs"):
        blockers.append("G1 evidence references are missing")
    design = topic.get("design") or {}
    for field in REQUIRED:
        if not substantive(design.get(field)):
            blockers.append("design field incomplete: " + field)
    approval = topic.get("approval") or {}
    if not substantive(approval.get("reviewer")):
        blockers.append("explicit reviewer missing")
    if not substantive(approval.get("approval_date")):
        blockers.append("approval date missing")
    if not approval.get("evidence_refs"):
        blockers.append("G2 evidence references missing")
    if not substantive(approval.get("decision_note")):
        blockers.append("approval decision note missing")
    if topic.get("g2_decision") != "PASS":
        blockers.append("G2 decision is not explicitly PASS")
    return blockers

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--register", required=True, type=Path)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--topic")
    group.add_argument("--all", action="store_true")
    args = parser.parse_args(argv)
    try:
        data = json.loads(args.register.read_text(encoding="utf-8"))
        topics = data["topics"]
        if not isinstance(topics, list):
            raise ValueError("topics must be a list")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print("REGISTER ERROR:", exc, file=sys.stderr)
        return 2
    selected = topics if args.all else [t for t in topics if t.get("topic_id") == args.topic]
    if not selected:
        print("UNKNOWN TOPIC" if not args.all else "EMPTY REGISTER")
        return 2
    blocked = 0
    for topic in selected:
        blockers = evaluate(topic)
        if blockers:
            blocked += 1
            print(f'{topic.get("topic_id")}: BLOCKED / HOLD')
            for item in blockers:
                print("  -", item)
        else:
            print(f'{topic.get("topic_id")}: ELIGIBLE FOR HUMAN G2 APPROVAL RECORD')
    print(f"Summary: {len(selected)-blocked}/{len(selected)} eligible; {blocked} blocked.")
    print("Read-only check: no approvals, data generation, simulation, downloads or training performed.")
    return 1 if blocked else 0

if __name__ == "__main__":
    raise SystemExit(main())
