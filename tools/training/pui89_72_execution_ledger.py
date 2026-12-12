#!/usr/bin/env python3
"""Create and report an evidence-backed execution ledger for all PUI89 workstream slots.

This tool never downloads data, trains models, or runs inference. It records evidence
and refuses to promote a stage based on a status string alone.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
MATRIX = ROOT / "tools/training/pui89_72_workstream_matrix.json"
DEFAULT_LEDGER = ROOT / "tools/training/pui89_72_execution_ledger.json"
STAGES = ("discovery", "rights_review", "quarantine", "dataset_validation",
          "annotation_qc", "training", "inference", "evaluation")
INITIAL = {
    "discovery": "NOT_STARTED",
    "rights_review": "BLOCKED_NO_ASSET_EVIDENCE",
    "quarantine": "NOT_STARTED",
    "dataset_validation": "BLOCKED_NO_APPROVED_ASSETS",
    "annotation_qc": "BLOCKED_NO_APPROVED_DATASET",
    "training": "BLOCKED_NO_APPROVED_DATASET_OR_BACKEND",
    "inference": "BLOCKED_NO_APPROVED_MODEL",
    "evaluation": "BLOCKED_NO_REAL_EVALUATION_EVIDENCE",
}

def load_json(path: Path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)

def init_ledger(matrix):
    now = datetime.now(timezone.utc).isoformat()
    return {
        "schema_version": "1.0",
        "generated_at_utc": now,
        "policy": "Evidence-only ledger. No stage is complete without immutable evidence references and reviewer approval.",
        "workstreams": [
            {
                "workstream_id": row["workstream_id"],
                "product_id": row["product_id"],
                "research_topic_id": row["research_topic_id"],
                "relationship": row["relationship"],
                "stages": {
                    stage: {"status": INITIAL[stage], "evidence": [], "reviewer": None, "updated_at_utc": now}
                    for stage in STAGES
                },
                "metrics": {},
                "notes": []
            } for row in matrix["workstreams"]
        ]
    }

def validate(ledger, matrix):
    expected = {r["workstream_id"] for r in matrix["workstreams"]}
    rows = ledger.get("workstreams", [])
    actual = [r.get("workstream_id") for r in rows]
    if len(actual) != len(set(actual)):
        raise ValueError("Duplicate workstream_id in ledger")
    if set(actual) != expected:
        raise ValueError(f"Ledger/matrix mismatch: missing={sorted(expected-set(actual))}, extra={sorted(set(actual)-expected)}")
    for row in rows:
        if set(row.get("stages", {})) != set(STAGES):
            raise ValueError(f"{row['workstream_id']}: stage keys must be exactly {STAGES}")
        for stage, record in row["stages"].items():
            if not isinstance(record.get("evidence"), list):
                raise ValueError(f"{row['workstream_id']}/{stage}: evidence must be a list")
            if record.get("status") in {"PASS", "COMPLETED", "VALIDATED"} and not record["evidence"]:
                raise ValueError(f"{row['workstream_id']}/{stage}: completion requires evidence references")
    return True

def report(ledger, matrix):
    print("PUI89 72-workstream execution status (evidence-backed)")
    print(f"Slots: {len(ledger['workstreams'])} | products: {matrix['product_count']} | topics: {matrix['canonical_research_topic_count']}")
    print("No training/inference/evaluation is implied by this ledger.")
    for stage in STAGES:
        counts = {}
        for row in ledger["workstreams"]:
            status = row["stages"][stage]["status"]
            counts[status] = counts.get(status, 0) + 1
        print(f"\n{stage}:")
        for status, count in sorted(counts.items()):
            print(f"  {status}: {count}")
    ready = sum(
        1 for row in ledger["workstreams"]
        if all(row["stages"][s]["status"] in {"PASS", "COMPLETED", "VALIDATED"} and row["stages"][s]["evidence"] for s in STAGES)
    )
    print(f"\nEnd-to-end evidence-complete slots: {ready}/{len(ledger['workstreams'])}")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", type=Path, default=DEFAULT_LEDGER)
    parser.add_argument("--init", action="store_true", help="create an initial blocked/not-started ledger")
    parser.add_argument("--report", action="store_true", help="validate and print stage counts")
    args = parser.parse_args()
    matrix = load_json(MATRIX)
    if args.init:
        if args.ledger.exists():
            parser.error(f"refusing to overwrite existing ledger: {args.ledger}")
        ledger = init_ledger(matrix)
        validate(ledger, matrix)
        args.ledger.parent.mkdir(parents=True, exist_ok=True)
        args.ledger.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")
        print(f"Created {args.ledger} with {len(ledger['workstreams'])} slots; all stages explicitly blocked/not started.")
    if args.report:
        ledger = load_json(args.ledger)
        validate(ledger, matrix)
        report(ledger, matrix)
    if not args.init and not args.report:
        parser.error("choose --init and/or --report")

if __name__ == "__main__":
    main()
