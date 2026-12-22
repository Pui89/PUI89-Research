#!/usr/bin/env python3
"""Build a conservative 6-product x 12-topic evidence matrix from candidate CSV."""
from __future__ import annotations
import argparse, csv, json, sys
from pathlib import Path

PRODUCT_TOPICS = {
    "Coconut Harvest AI": ("P01", "P02"),
    "AI HOME": ("P03", "P04"),
    "PUI89 Sentinel": ("P05", "P06"),
    "AI NOMAD": ("P07", "P08"),
    "PUI89 AI Global SUV": ("P09", "P10"),
    "PUI89 AI Step-Through Scooter": ("P11", "P12"),
}
ALLOWED_STATUSES = {"APPROVED", "CONDITIONAL-HOLD",
    "CONDITIONAL PASS - RIGHTS/METADATA ONLY", "HOLD", "REJECT"}


def split_field(value: str) -> list[str]:
    return [item.strip() for item in (value or "").split(";") if item.strip()]


def build_matrix(csv_path: Path) -> dict:
    candidates, errors = [], []
    with csv_path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        required = {"candidate_id", "product", "topics", "candidate",
                    "preliminary_status", "commercial_rights", "source"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError("candidate CSV missing columns: " + ", ".join(sorted(missing)))
        seen = set()
        for line_no, row in enumerate(reader, 2):
            cid = (row.get("candidate_id") or "").strip()
            if not cid or cid in seen:
                errors.append({"line": line_no, "code": "MISSING_OR_DUPLICATE_CANDIDATE_ID"})
                continue
            seen.add(cid)
            topics, products = split_field(row.get("topics", "")), split_field(row.get("product", ""))
            unknown = [t for t in topics if t not in {f"P{i:02d}" for i in range(1, 13)}]
            if unknown:
                errors.append({"line": line_no, "code": "UNKNOWN_TOPIC", "values": unknown})
            if not products:
                errors.append({"line": line_no, "code": "MISSING_PRODUCT_MAPPING"})
            status = (row.get("preliminary_status") or "").strip()
            if status not in ALLOWED_STATUSES:
                errors.append({"line": line_no, "code": "UNKNOWN_PRELIMINARY_STATUS", "value": status})
            candidates.append({"candidate_id": cid, "name": (row.get("candidate") or "").strip(),
                "products": products, "topics": topics, "status": status,
                "commercial_rights": (row.get("commercial_rights") or "").strip(),
                "source": (row.get("source") or "").strip()})
    matrix = []
    for product, topics in PRODUCT_TOPICS.items():
        for topic in topics:
            matches = [c for c in candidates if topic in c["topics"] and product in c["products"]]
            matrix.append({"product": product, "topic": topic, "candidate_count": len(matches),
                "candidate_ids": [c["candidate_id"] for c in matches],
                "candidate_names": [c["name"] for c in matches],
                "candidate_dispositions": [{"candidate_id": c["candidate_id"], "status": c["status"],
                    "commercial_rights": c["commercial_rights"], "source": c["source"]} for c in matches],
                "evidence_status": "NOT_ENOUGH",
                "reason": "No candidates mapped." if not matches else
                    "Candidate leads only; exact-file rights, provenance, privacy, technical QA and human approval are not established."})
    return {"schema_version": 1, "portfolio": {"products": 6, "topics_per_product": 2,
        "product_topic_rows": len(matrix), "canonical_topics": 12},
        "candidate_count": len(candidates), "candidate_parse_errors": errors, "matrix": matrix,
        "summary": {"not_enough": len(matrix), "ready_for_human_review": 0,
                    "training_approved": 0, "binary_datasets_verified": 0},
        "training_approved": False,
        "notice": "A paper, code licence, landing page or candidate listing is not proof of dataset-level commercial ML rights. No files are inspected or downloaded; no topic can be promoted to ENOUGH."}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidates", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    try:
        report = build_matrix(args.candidates)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr); return 2
    print(json.dumps({"product_topic_rows": 72, "candidate_count": report["candidate_count"],
        "parse_errors": len(report["candidate_parse_errors"]), "not_enough": report["summary"]["not_enough"],
        "training_approved": False, "report": str(args.out)}, indent=2))
    return 1 if report["candidate_parse_errors"] else 0

if __name__ == "__main__":
    raise SystemExit(main())
