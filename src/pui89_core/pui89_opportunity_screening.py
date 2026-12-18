#!/usr/bin/env python3
"""Dependency-free, evidence-aware research opportunity screening.

This tool ranks candidates for human review. It never declares novelty PASS,
Q1 readiness, or publication acceptance.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

SCORES = (
    "problem_importance",
    "novelty_evidence",
    "rq_clarity",
    "contribution_distinctness",
    "synthetic_feasibility",
    "rights_clearance",
    "baseline_feasibility",
    "protocol_readiness",
    "evidence_access",
    "journal_fit",
)
REQUIRED_EVIDENCE = {
    "novelty_evidence": "prior_art_refs",
    "contribution_distinctness": "closest_work_comparison",
    "rights_clearance": "rights_evidence",
    "protocol_readiness": "protocol_evidence",
}
HARD_GATES = ("novelty_evidence", "contribution_distinctness", "rights_clearance")


def assess(row: dict[str, str]) -> dict[str, object]:
    """Return a transparent screening result; blank scores are treated as missing."""
    values: dict[str, int] = {}
    missing: list[str] = []
    invalid: list[str] = []
    for field in SCORES:
        raw = (row.get(field) or "").strip()
        if not raw:
            missing.append(field)
            continue
        try:
            value = int(raw)
        except ValueError:
            invalid.append(field)
            continue
        if value not in (0, 1, 2):
            invalid.append(field)
            continue
        values[field] = value

    evidence_missing = [
        evidence for score, evidence in REQUIRED_EVIDENCE.items()
        if values.get(score, 0) == 2 and not (row.get(evidence) or "").strip()
    ]
    hard_blockers = [
        field for field in HARD_GATES
        if values.get(field) != 2
    ]
    complete = len(values) == len(SCORES) and not invalid
    score = round(sum(values.values()) / (2 * len(SCORES)) * 100, 1)

    if invalid:
        decision = "INVALID_INPUT"
    elif not complete or evidence_missing or hard_blockers:
        decision = "HOLD_FOR_EVIDENCE"
    elif score >= 75:
        decision = "PRIORITIZE_FOR_HUMAN_REVIEW"
    else:
        decision = "LOWER_PRIORITY_REVIEW"

    return {
        "candidate_id": (row.get("candidate_id") or "").strip(),
        "title": (row.get("title") or "").strip(),
        "score_percent": score,
        "decision": decision,
        "missing_scores": ";".join(missing),
        "invalid_scores": ";".join(invalid),
        "hard_blockers": ";".join(hard_blockers),
        "missing_evidence": ";".join(evidence_missing),
        "novelty_status": "NOT_ESTABLISHED",
        "q1_status": "NOT_ASSESSED",
    }


def read_candidates(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or not {"candidate_id", "title", *SCORES}.issubset(reader.fieldnames):
            raise ValueError("CSV is missing required columns; see the template header.")
        return list(reader)


def write_results(rows: list[dict[str, object]], output: Path) -> None:
    fields = list(rows[0]) if rows else [
        "candidate_id", "title", "score_percent", "decision", "missing_scores",
        "invalid_scores", "hard_blockers", "missing_evidence", "novelty_status", "q1_status",
    ]
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="Candidate CSV")
    parser.add_argument("--output", type=Path, default=Path("screening_results.csv"))
    args = parser.parse_args()
    try:
        candidates = read_candidates(args.input)
        results = [assess(row) for row in candidates]
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    results.sort(key=lambda item: (item["decision"] != "PRIORITIZE_FOR_HUMAN_REVIEW",
                                   -float(item["score_percent"])))
    write_results(results, args.output)
    print(f"Screened {len(results)} candidate(s); wrote {args.output}")
    print("Reminder: ranking is triage only. Novelty and Q1 readiness require human evidence review.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
