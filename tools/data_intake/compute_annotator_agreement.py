#!/usr/bin/env python3
"""Compute pairwise Cohen's kappa for independently annotated assets.

Input JSONL rows: asset_id, task, annotator_id, label.
This is an agreement statistic, not proof of label correctness or training clearance.
"""
from __future__ import annotations
import argparse
import itertools
import json
import sys
from collections import Counter
from pathlib import Path


def cohen_kappa(left, right):
    if len(left) != len(right) or not left:
        raise ValueError("paired labels must be non-empty and equal length")
    n = len(left)
    observed = sum(a == b for a, b in zip(left, right)) / n
    labels = set(left) | set(right)
    left_counts, right_counts = Counter(left), Counter(right)
    expected = sum((left_counts[x] / n) * (right_counts[x] / n) for x in labels)
    if expected == 1:
        return (1.0 if observed == 1 else 0.0), observed, expected
    return (observed - expected) / (1 - expected), observed, expected


def compute_agreement(path: Path, schema: dict, min_pairs: int = 2) -> dict:
    if min_pairs < 1:
        raise ValueError("min_pairs must be >= 1")
    tasks = schema.get("tasks")
    if not isinstance(tasks, dict) or not tasks:
        raise ValueError("schema.tasks must be a non-empty object")
    rows = {}
    errors = []
    records = 0
    with path.open("r", encoding="utf-8") as stream:
        for line_no, raw in enumerate(stream, 1):
            if not raw.strip():
                continue
            records += 1
            try:
                row = json.loads(raw)
            except json.JSONDecodeError:
                errors.append({"line": line_no, "code": "INVALID_JSON"})
                continue
            if not isinstance(row, dict):
                errors.append({"line": line_no, "code": "RECORD_NOT_OBJECT"})
                continue
            asset, task, annotator, label = (row.get(k) for k in
                ("asset_id", "task", "annotator_id", "label"))
            if not all(isinstance(v, str) and v.strip()
                       for v in (asset, task, annotator, label)):
                errors.append({"line": line_no, "code": "MISSING_REQUIRED_FIELD"})
                continue
            if task not in tasks:
                errors.append({"line": line_no, "code": "UNKNOWN_TASK"})
                continue
            if label not in tasks[task].get("labels", []):
                errors.append({"line": line_no, "code": "LABEL_NOT_IN_SCHEMA"})
                continue
            key = (task, asset, annotator)
            if key in rows:
                errors.append({"line": line_no, "code": "DUPLICATE_ANNOTATOR_ASSET_TASK"})
                continue
            rows[key] = label

    task_reports = {}
    for task in tasks:
        annotators = sorted({a for (t, _, a) in rows if t == task})
        pair_reports = []
        for a1, a2 in itertools.combinations(annotators, 2):
            common = sorted(asset for (t, asset, who) in rows
                            if t == task and who == a1 and (task, asset, a2) in rows)
            if len(common) < min_pairs:
                pair_reports.append({
                    "annotator_a": a1, "annotator_b": a2,
                    "paired_asset_count": len(common),
                    "status": "INSUFFICIENT_OVERLAP",
                })
                continue
            labels_a = [rows[(task, asset, a1)] for asset in common]
            labels_b = [rows[(task, asset, a2)] for asset in common]
            kappa, observed, expected = cohen_kappa(labels_a, labels_b)
            disagreements = [
                {"asset_id": asset, "label_a": la, "label_b": lb}
                for asset, la, lb in zip(common, labels_a, labels_b) if la != lb
            ]
            pair_reports.append({
                "annotator_a": a1, "annotator_b": a2,
                "paired_asset_count": len(common),
                "observed_agreement": round(observed, 6),
                "chance_expected_agreement": round(expected, 6),
                "cohens_kappa": round(kappa, 6),
                "disagreement_count": len(disagreements),
                "disagreements": disagreements,
                "status": "COMPUTED",
            })
        task_reports[task] = {
            "annotator_count": len(annotators),
            "pairwise_comparisons": pair_reports,
        }
    return {
        "schema_version": 1,
        "records_seen": records,
        "valid_annotations": len(rows),
        "error_count": len(errors),
        "errors": errors,
        "tasks": task_reports,
        "agreement_review_approved": False,
        "training_approved": False,
        "notice": "Pairwise nominal-label agreement only. Kappa can be unstable with small or highly imbalanced samples; human adjudication and all rights/privacy/training gates remain required.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--annotations", required=True, type=Path)
    parser.add_argument("--schema", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--min-pairs", type=int, default=2)
    args = parser.parse_args()
    try:
        schema = json.loads(args.schema.read_text(encoding="utf-8"))
        report = compute_agreement(args.annotations, schema, args.min_pairs)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({
        "records_seen": report["records_seen"],
        "valid_annotations": report["valid_annotations"],
        "error_count": report["error_count"],
        "agreement_review_approved": False,
        "report": str(args.out),
    }, indent=2))
    return 1 if report["error_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
