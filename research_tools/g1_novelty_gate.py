#!/usr/bin/env python3
"""Read-only completeness checker for PUI89 G1 novelty audit packets."""
import argparse
import json
import sys
from pathlib import Path

REQUIRED = (
    "search_log_refs", "source_coverage", "closest_work_full_text_reviews",
    "patent_family_search", "claim_to_source_matrix_ref",
    "differentiation_and_falsification", "independent_review",
)
REQUIRED_SOURCE_TYPES = {"scholarly_metadata", "publisher_or_full_text", "patent_search"}
PLACEHOLDERS = {"", "TBD", "TODO", "UNKNOWN", "N/A", "NOT ASSESSED", "PENDING"}

def meaningful(value):
    return isinstance(value, str) and len(value.strip()) >= 12 and value.strip().upper() not in PLACEHOLDERS

def evaluate(topic):
    blockers = []
    evidence = topic.get("evidence") or {}
    for field in REQUIRED:
        value = evidence.get(field)
        if field in ("search_log_refs", "source_coverage", "closest_work_full_text_reviews", "patent_family_search"):
            if not isinstance(value, list) or not value:
                blockers.append("missing evidence list: " + field)
        elif not meaningful(value):
            blockers.append("missing evidence reference/content: " + field)
    coverage = evidence.get("source_coverage") or []
    observed = {x.get("source_type") for x in coverage if isinstance(x, dict) and x.get("status") == "REVIEWED"}
    for source_type in sorted(REQUIRED_SOURCE_TYPES - observed):
        blockers.append("source category not reviewed: " + source_type)
    for item in evidence.get("closest_work_full_text_reviews") or []:
        if not isinstance(item, dict) or item.get("access_level") != "FULL_TEXT_REVIEWED" or not meaningful(item.get("review_ref")):
            blockers.append("closest-work record is not a traceable full-text review")
            break
    for item in evidence.get("patent_family_search") or []:
        if not isinstance(item, dict) or not meaningful(item.get("search_ref")) or not meaningful(item.get("jurisdictions")):
            blockers.append("patent search record lacks traceable search reference or jurisdictions")
            break
    approval = topic.get("approval") or {}
    if not meaningful(approval.get("reviewer")):
        blockers.append("named independent reviewer missing")
    if not meaningful(approval.get("approval_date")):
        blockers.append("approval date missing")
    if not meaningful(approval.get("decision_note")):
        blockers.append("human decision note missing")
    if not approval.get("evidence_refs"):
        blockers.append("approval evidence references missing")
    if topic.get("decision") != "PASS":
        blockers.append("decision is not explicitly PASS")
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
            print(f'{topic.get("topic_id")}: HOLD')
            for item in blockers:
                print("  -", item)
        else:
            print(f'{topic.get("topic_id")}: COMPLETE PACKET — HUMAN DECISION REQUIRED')
    print(f"Summary: {len(selected)-blocked}/{len(selected)} packets complete; {blocked} held.")
    print("Read-only: no novelty verdict, approval, downloads, data generation or training performed.")
    return 1 if blocked else 0

if __name__ == "__main__":
    raise SystemExit(main())
