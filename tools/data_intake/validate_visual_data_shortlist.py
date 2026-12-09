#!/usr/bin/env python3
"""Validate PUI89 Wave64 visual-data shortlist without downloading or clearing data.

The report is deliberately conservative: this tool never promotes a candidate to
training-approved. It checks required evidence fields and emits a review queue.
"""
from __future__ import annotations
import argparse, csv, json
from pathlib import Path

REQUIRED = {
    "candidate_id", "product", "topics", "dataset", "modality",
    "real_or_synthetic", "reported_license", "commercial_use_status",
    "privacy_status", "technical_fit", "disposition", "required_action",
    "official_source", "evidence_source",
}
BLOCKING = {"HOLD", "CONDITIONAL-HOLD", "REJECT-FOR-COMMERCIAL-TRAINING", "GAP"}

def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    with args.input.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise SystemExit("BLOCKED: missing columns: " + ", ".join(sorted(missing)))
        rows = list(reader)
    ids = [r["candidate_id"].strip() for r in rows]
    if not rows or any(not x for x in ids) or len(ids) != len(set(ids)):
        raise SystemExit("BLOCKED: empty manifest, blank candidate ID, or duplicate ID")
    unknown = [r["candidate_id"] for r in rows if r["disposition"] not in BLOCKING | {"CONDITIONAL-PASS-RIGHTS-METADATA-ONLY"}]
    if unknown:
        raise SystemExit("BLOCKED: unrecognized disposition for " + ", ".join(unknown))
    # Intentionally no READY or training-approved state in this tool.
    report = {
        "schema_version": 1,
        "candidate_count": len(rows),
        "disposition_counts": {},
        "training_approved_count": 0,
        "download_authorized_count": 0,
        "review_queue": [
            {
                "candidate_id": r["candidate_id"],
                "dataset": r["dataset"],
                "disposition": r["disposition"],
                "required_action": r["required_action"],
                "official_source": r["official_source"],
            } for r in rows
        ],
        "notice": "Screening metadata only. No file was downloaded or inspected. This report does not grant commercial rights or training approval."
    }
    for r in rows:
        report["disposition_counts"][r["disposition"]] = report["disposition_counts"].get(r["disposition"], 0) + 1
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("candidate_count", "disposition_counts", "training_approved_count", "download_authorized_count")}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
