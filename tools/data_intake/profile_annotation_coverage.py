#!/usr/bin/env python3
"""Profile annotation coverage and class balance; never grants approval."""
from __future__ import annotations
import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path


def profile(path: Path, schema: dict, min_class_count: int = 2) -> dict:
    if min_class_count < 1:
        raise ValueError("min_class_count must be >= 1")
    tasks = schema.get("tasks")
    if not isinstance(tasks, dict) or not tasks:
        raise ValueError("schema.tasks must be a non-empty object")
    counts = {task: Counter() for task in tasks}
    assets = {task: set() for task in tasks}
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
            task, label, asset = row.get("task"), row.get("label"), row.get("asset_id")
            if task not in tasks:
                errors.append({"line": line_no, "code": "UNKNOWN_TASK"})
                continue
            if not isinstance(label, str) or not label:
                errors.append({"line": line_no, "code": "INVALID_LABEL"})
                continue
            if label not in tasks[task].get("labels", []):
                errors.append({"line": line_no, "code": "LABEL_NOT_IN_SCHEMA"})
                continue
            if not isinstance(asset, str) or not asset.strip():
                errors.append({"line": line_no, "code": "INVALID_ASSET_ID"})
                continue
            counts[task][label] += 1
            assets[task].add(asset)
    task_reports = {}
    warnings = []
    for task, definition in tasks.items():
        declared = definition.get("labels", [])
        distribution = {label: counts[task].get(label, 0) for label in declared}
        missing = [label for label, count in distribution.items() if count == 0]
        rare = [label for label, count in distribution.items()
                if 0 < count < min_class_count]
        if missing:
            warnings.append({"task": task, "code": "MISSING_CLASSES", "labels": missing})
        if rare:
            warnings.append({"task": task, "code": "LOW_SUPPORT_CLASSES", "labels": rare})
        total = sum(distribution.values())
        task_reports[task] = {
            "annotation_count": total,
            "unique_asset_count": len(assets[task]),
            "class_counts": distribution,
            "missing_classes": missing,
            "low_support_classes": rare,
        }
    return {
        "schema_version": 1,
        "records_seen": records,
        "valid_records_profiled": sum(sum(c.values()) for c in counts.values()),
        "error_count": len(errors),
        "errors": errors,
        "min_class_count_threshold": min_class_count,
        "tasks": task_reports,
        "warnings": warnings,
        "annotation_coverage_approved": False,
        "training_approved": False,
        "notice": "Descriptive profiling only. It does not assess visual correctness, rights, privacy, representativeness, or training readiness.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--annotations", required=True, type=Path)
    parser.add_argument("--schema", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--min-class-count", type=int, default=2)
    args = parser.parse_args()
    try:
        schema = json.loads(args.schema.read_text(encoding="utf-8"))
        report = profile(args.annotations, schema, args.min_class_count)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({
        "records_seen": report["records_seen"],
        "valid_records_profiled": report["valid_records_profiled"],
        "error_count": report["error_count"],
        "warning_count": len(report["warnings"]),
        "annotation_coverage_approved": False,
        "report": str(args.out),
    }, indent=2))
    return 1 if report["error_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
