#!/usr/bin/env python3
"""Fail-closed structural validator for PUI89 Q1 topic submission dossiers.

This checks dossier completeness only. It cannot verify novelty, rights, science,
experiments, journal quartile, peer review or acceptance.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

TOPICS = ("C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02")
TEXT_FIELDS = ("question","unit","novelty","gt","primary","independent","reviewer")
LIST_FIELDS = ("baseline","secondary","ablations","shifts")
PAIRS = ("V01_vs_M01","V01_vs_V02","S01_vs_S02","N01_vs_N02","H01_vs_H02")

def validate(data):
    errors=[]
    if data.get("status") != "RESEARCH_DOSSIER_SPECIFIED_NOT_SUBMISSION_READY":
        errors.append("portfolio status must not imply submission readiness")
    rows=data.get("topics")
    if not isinstance(rows,list):
        return ["topics must be a list"]
    by_id={r.get("topic_id"):r for r in rows if isinstance(r,dict)}
    if set(by_id) != set(TOPICS) or len(rows) != len(TOPICS):
        errors.append("must contain each canonical topic exactly once")
    for topic in TOPICS:
        row=by_id.get(topic)
        if row is None:
            continue
        for field in TEXT_FIELDS:
            if not isinstance(row.get(field),str) or not row[field].strip():
                errors.append(f"{topic}: missing {field}")
        for field in LIST_FIELDS:
            if not isinstance(row.get(field),list) or not row[field]:
                errors.append(f"{topic}: {field} must be a non-empty list")
    policy=data.get("shared_standards",{})
    if policy.get("human_annotation") is not False:
        errors.append("human annotation must remain disabled")
    if policy.get("pseudo_labels") is not False:
        errors.append("pseudo-labels must remain disabled")
    if policy.get("model_predictions_as_ground_truth") is not False:
        errors.append("model predictions must not be ground truth")
    if policy.get("q1_gate",{}).get("status") != "BLOCKED_UNTIL_EVIDENCE_COMPLETE":
        errors.append("Q1 gate must remain fail-closed")
    if policy.get("statistics",{}).get("repeated_seeds_minimum",0) < 5:
        errors.append("minimum repeated seeds must be at least five")
    controls=data.get("collision_controls",{})
    for pair in PAIRS:
        if not isinstance(controls.get(pair),str) or not controls[pair].strip():
            errors.append(f"missing topic de-collision rule: {pair}")
    return errors

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest",nargs="?",default="config/q1_topic_submission_dossiers.v1.json")
    args=parser.parse_args()
    data=json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    errors=validate(data)
    print(json.dumps({"status":"STRUCTURE_PASS" if not errors else "HOLD",
        "topic_count":len(data.get("topics",[])),"errors":errors,
        "scientific_validity_verified":False,"q1_acceptance_guaranteed":False},indent=2))
    return 0 if not errors else 2
if __name__=="__main__":
    raise SystemExit(main())
