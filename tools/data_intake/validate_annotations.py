#!/usr/bin/env python3
"""Validate JSONL annotations against a reviewed, project-owned label schema.

This tool checks structure and basic geometry only. It does not infer labels,
review visual correctness, clear rights, or approve training.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path


def load_schema(path: Path) -> dict:
    schema = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(schema, dict):
        raise ValueError("schema must be an object")
    if not isinstance(schema.get("tasks"), dict):
        workstreams = schema.get("workstreams")
        if isinstance(workstreams, dict):
            tasks = {}
            for workstream_id, definition in workstreams.items():
                if not isinstance(definition, dict):
                    raise ValueError(f"workstream {workstream_id!r} must be an object")
                task_name = definition.get("task")
                labels = definition.get("labels")
                if isinstance(labels, list) and labels:
                    normalized = {"labels": labels, "bbox_required": False,
                                  "workstream_id": workstream_id,
                                  "required_fields": definition.get("fields", [])}
                    tasks[workstream_id] = normalized
                    if isinstance(task_name, str) and task_name:
                        tasks[task_name] = normalized
            schema["tasks"] = tasks
        else:
            raise ValueError("schema must contain tasks or P01-P12 workstreams")
    for task, definition in schema["tasks"].items():
        if not isinstance(definition, dict):
            raise ValueError(f"task {task!r} definition must be an object")
        labels = definition.get("labels")
        if not isinstance(labels, list) or not labels or not all(
            isinstance(label, str) and label for label in labels
        ):
            raise ValueError(f"task {task!r} needs a non-empty labels list")
        if len(set(labels)) != len(labels):
            raise ValueError(f"task {task!r} contains duplicate labels")
    return schema


def validate_record(record: object, schema: dict, line_number: int) -> list[dict]:
    errors = []
    if not isinstance(record, dict):
        return [{"line": line_number, "code": "RECORD_NOT_OBJECT"}]
    task = record.get("task")
    if task not in schema["tasks"]:
        return [{"line": line_number, "code": "UNKNOWN_TASK", "value": task}]
    definition = schema["tasks"][task]
    for field in ("asset_id", "label"):
        if not isinstance(record.get(field), str) or not record[field].strip():
            errors.append({"line": line_number, "code": "MISSING_OR_INVALID_FIELD",
                           "field": field})
    label = record.get("label")
    if isinstance(label, str) and label not in definition["labels"]:
        errors.append({"line": line_number, "code": "LABEL_NOT_IN_SCHEMA",
                       "field": "label", "value": label})

    # Enforce the shared provenance fields when using the P01-P12 schema.
    if isinstance(schema.get("common"), dict):
        common_required = ("sample_id", "product_id", "workstream_id", "source_asset_id",
                           "capture_group_id", "capture_timestamp", "source_country",
                           "rights_record_id", "annotation_version", "annotator_id",
                           "review_status", "split")
        for field in common_required:
            if field not in record or (field != "capture_timestamp" and
                    (not isinstance(record.get(field), str) or not record[field].strip())):
                errors.append({"line": line_number, "code": "MISSING_PROVENANCE_FIELD",
                               "field": field})
        if definition.get("workstream_id") and record.get("workstream_id") != definition["workstream_id"]:
            errors.append({"line": line_number, "code": "WORKSTREAM_ID_MISMATCH"})
        if record.get("split") not in ("train", "validation", "test"):
            errors.append({"line": line_number, "code": "INVALID_SPLIT"})
        if "depth_or_pointcloud_ref" in definition.get("required_fields", []) or "camera_intrinsics_ref" in definition.get("required_fields", []):
            if not record.get("calibration_ref") and not record.get("camera_intrinsics_ref"):
                errors.append({"line": line_number, "code": "CALIBRATION_REFERENCE_REQUIRED"})
    bbox = record.get("bbox")
    if definition.get("bbox_required", False) and bbox is None:
        errors.append({"line": line_number, "code": "BBOX_REQUIRED"})
    if bbox is not None:
        if (not isinstance(bbox, list) or len(bbox) != 4 or
                not all(isinstance(v, (int, float)) and not isinstance(v, bool)
                        and math.isfinite(v) for v in bbox)):
            errors.append({"line": line_number, "code": "BBOX_INVALID_FORMAT"})
        else:
            x1, y1, x2, y2 = bbox
            if not (0 <= x1 < x2 <= 1 and 0 <= y1 < y2 <= 1):
                errors.append({"line": line_number, "code": "BBOX_OUT_OF_RANGE_OR_EMPTY"})
    return errors


def validate_jsonl(annotation_path: Path, schema: dict) -> dict:
    errors = []
    total = 0
    seen = set()
    with annotation_path.open("r", encoding="utf-8") as stream:
        for line_number, raw in enumerate(stream, 1):
            if not raw.strip():
                continue
            total += 1
            try:
                record = json.loads(raw)
            except json.JSONDecodeError:
                errors.append({"line": line_number, "code": "INVALID_JSON"})
                continue
            record_errors = validate_record(record, schema, line_number)
            errors.extend(record_errors)
            if isinstance(record, dict):
                asset = record.get("asset_id")
                task = record.get("task")
                if isinstance(asset, str) and isinstance(task, str):
                    key = (asset, task)
                    if key in seen:
                        errors.append({"line": line_number, "code": "DUPLICATE_ASSET_TASK",
                                      "asset_id": asset, "task": task})
                    seen.add(key)
    return {
        "schema_version": 1,
        "records_checked": total,
        "error_count": len(errors),
        "errors": errors,
        "annotation_quality_approved": False,
        "training_approved": False,
        "notice": "Structural validation only; human visual review and all data clearance gates remain required.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--annotations", required=True, type=Path)
    parser.add_argument("--schema", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    try:
        schema = load_schema(args.schema)
        report = validate_jsonl(args.annotations, schema)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({"records_checked": report["records_checked"],
                      "error_count": report["error_count"],
                      "annotation_quality_approved": False,
                      "report": str(args.out)}, indent=2))
    return 0 if report["error_count"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
