#!/usr/bin/env python3
"""Fail-closed structural validator for PUI89 Q1 topic submission dossiers.

This checks dossier completeness only. It cannot verify novelty, rights, science,
experiments, journal quartile, peer review or acceptance.
"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

TOPICS = ("C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02")
TEXT_FIELDS = ("question","unit","novelty","gt","primary","independent","reviewer","synthetic_data","protocol_boundary","protocol_reference","protocol_alignment")
LIST_FIELDS = ("baseline","secondary","ablations","shifts")
PAIRS = ("V01_vs_M01","V01_vs_V02","S01_vs_S02","N01_vs_N02","H01_vs_H02")
REGISTRY = Path("docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md")
ROW = re.compile(r"^\|\s*(C01|C02|S01|S02|H01|H02|N01|N02|V01|V02|M01|M02)\s*\|(.+)\|$")

def canonical_topics(path=REGISTRY):
    result={}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        match=ROW.match(line)
        if match:
            cells=[cell.strip() for cell in match.group(2).split("|")]
            if len(cells)>=3:
                result[match.group(1)]={"product":cells[0],"title":cells[1]}
    return result

def validate(data, registry_path=REGISTRY):
    errors=[]
    if data.get("status") != "RESEARCH_DOSSIER_SPECIFIED_NOT_SUBMISSION_READY":
        errors.append("portfolio status must not imply submission readiness")
    rows=data.get("topics")
    if not isinstance(rows,list):
        return ["topics must be a list"]
    by_id={r.get("topic_id"):r for r in rows if isinstance(r,dict)}
    if set(by_id) != set(TOPICS) or len(rows) != len(TOPICS):
        errors.append("must contain each canonical topic exactly once")
    try:
        canonical=canonical_topics(registry_path)
    except (OSError,UnicodeError) as exc:
        return errors+[f"canonical registry unavailable: {exc}"]
    if set(canonical) != set(TOPICS):
        errors.append("canonical registry does not contain exactly twelve topics")
    for topic in TOPICS:
        row=by_id.get(topic)
        if row is None:
            continue
        for field in TEXT_FIELDS:
            if not isinstance(row.get(field),str) or not row[field].strip():
                errors.append(f"{topic}: missing {field}")
        if row.get("protocol_alignment") != "ALIGNED_TO_CANONICAL_PROTOCOL_TEXT_NOT_EXECUTION_EVIDENCE":
            errors.append(f"{topic}: protocol alignment status missing or invalid")
        for field in LIST_FIELDS:
            if not isinstance(row.get(field),list) or not row[field]:
                errors.append(f"{topic}: {field} must be a non-empty list")
        if topic in canonical:
            if row.get("product") != canonical[topic]["product"]:
                errors.append(f"{topic}: product does not match canonical registry")
            if row.get("title") != canonical[topic]["title"]:
                errors.append(f"{topic}: title does not match canonical registry")
    policy=data.get("shared_standards",{})
    if policy.get("human_annotation") is not False:
        errors.append("human annotation must remain disabled")
    if policy.get("pseudo_labels") is not False:
        errors.append("pseudo-labels must remain disabled")
    if policy.get("model_predictions_as_ground_truth") is not False:
        errors.append("model predictions must not be ground truth")
    if policy.get("q1_gate",{}).get("status") != "BLOCKED_UNTIL_EVIDENCE_COMPLETE":
        errors.append("Q1 gate must remain fail-closed")
    if policy.get("statistics",{}).get("repeated_seeds_minimum",0) < 10:
        errors.append("minimum repeated seeds must be at least ten")
    controls=data.get("collision_controls",{})
    for pair in PAIRS:
        if not isinstance(controls.get(pair),str) or not controls[pair].strip():
            errors.append(f"missing topic de-collision rule: {pair}")

    # Cross-field scientific-scope checks. These are semantic guardrails, not
    # evidence that the topic is novel, implemented, or scientifically valid.
    def text_field(topic, field):
        value=by_id.get(topic,{}).get(field,"")
        return value.lower() if isinstance(value,str) else ""

    n01={field:text_field("N01",field) for field in ("product","unit","novelty","primary","independent","reviewer")}
    if n01["product"] != "ai-mobile-assistant-robot":
        errors.append("N01: product must be AI-Mobile-Assistant-Robot")
    if "event" not in n01["primary"] or "macro-f1" not in n01["primary"] or "slip" in n01["primary"]:
        errors.append("N01: primary endpoint must be event reconstruction, not wheel slip")
    if "slip" in n01["novelty"] or "slip" in n01["reviewer"]:
        errors.append("N01: novelty/reviewer scope must not substitute wheel-slip estimation")
    if "handling episode" not in n01["unit"]:
        errors.append("N01: independent unit must be a handling episode")

    n02={field:text_field("N02",field) for field in ("product","unit","novelty","primary","independent","reviewer")}
    if n02["product"] != "ai-mobile-assistant-robot":
        errors.append("N02: product must be AI-Mobile-Assistant-Robot")
    if "thermal" not in n02["unit"] or "thermal" not in n02["primary"]:
        errors.append("N02: unit and primary endpoint must be thermal-task specific")
    if "independent" not in n02["independent"] or "thermal" not in n02["independent"] or "kinematic" in n02["independent"] or "clearance" in n02["independent"]:
        errors.append("N02: independent reference must be an independent thermal/energy-balance reference")
    if "slip estimation" in n02["reviewer"] or "wheel slip" in n02["reviewer"]:
        errors.append("N02: reviewer comparison must not conflate N01 handling events/slip")

    s02={field:text_field("S02",field) for field in ("unit","novelty","primary","independent")}
    if "source-attribution" not in s02["primary"] or "macro-f1" not in s02["primary"]:
        errors.append("S02: primary endpoint must be event-level source attribution")
    if "recovery" in s02["novelty"]:
        errors.append("S02: novelty scope must not mix recovery-state estimation")
    if "independent" not in s02["independent"] or "dynamics" not in s02["independent"]:
        errors.append("S02: independent dynamics/source reference is required")

    h02={field:text_field("H02",field) for field in ("unit","primary","independent","reviewer")}
    if "home hazard episode" not in h02["unit"]:
        errors.append("H02: independent unit must be a home hazard episode")
    if "false-safe-go" not in h02["primary"] or "unknown" not in h02["primary"]:
        errors.append("H02: primary endpoint must define false-safe-go and exclude UNKNOWN from safe decisions")
    if "independent hazard" not in h02["independent"] or "sensor-response" not in h02["independent"] or "collision" in h02["independent"]:
        errors.append("H02: independent hazard-source and sensor-response oracle is required")
    if "unknown is not safe" not in h02["reviewer"]:
        errors.append("H02: reviewer rule must explicitly state UNKNOWN is not safe")

    expected_collision_terms={
        "N01_vs_N02":("handling-event","thermal"),
        "S01_vs_S02":("traversability","source attribution"),
        "H01_vs_H02":("occupancy","hazard evidence"),
        "V01_vs_V02":("road/water","asynchronous"),
        "V01_vs_M01":("vehicle-centric","rider-view")
    }
    for pair,terms in expected_collision_terms.items():
        value=controls.get(pair,"").lower()
        if any(term not in value for term in terms):
            errors.append(f"{pair}: de-collision rule does not distinguish canonical task scopes")
    return errors

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest",nargs="?",default="config/q1_topic_submission_dossiers.v1.json")
    parser.add_argument("--registry",default=str(REGISTRY))
    args=parser.parse_args()
    data=json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    errors=validate(data,args.registry)
    print(json.dumps({"status":"STRUCTURE_PASS" if not errors else "HOLD",
        "topic_count":len(data.get("topics",[])),"errors":errors,"canonical_alignment_checked":True,
        "scientific_validity_verified":False,"q1_acceptance_guaranteed":False},indent=2))
    return 0 if not errors else 2
if __name__=="__main__":
    raise SystemExit(main())
