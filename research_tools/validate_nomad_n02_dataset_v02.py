"""Independent integrity checks for generated N02 v0.2 JSONL artifacts.

This validates artifact structure and declared invariants only. It does not
validate sensor realism, hazard detection, safety, novelty, or training rights.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

ALLOWED_ATTRIBUTION_STATES = {"OBSERVED", "DEGRADED", "UNKNOWN"}
ALLOWED_SENSOR_STATES = ALLOWED_ATTRIBUTION_STATES | {"NOT_COVERED"}


def validate_dataset(data_path: str | Path, manifest_path: str | Path) -> dict[str, Any]:
    data_file = Path(data_path)
    manifest_file = Path(manifest_path)
    raw = data_file.read_bytes()
    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))

    errors: list[str] = []
    actual_hash = hashlib.sha256(raw).hexdigest()
    if manifest.get("data_sha256") != actual_hash:
        errors.append("DATA_SHA256_MISMATCH")
    if manifest.get("data_bytes") != len(raw):
        errors.append("DATA_BYTE_COUNT_MISMATCH")
    if manifest.get("data_file") != data_file.name:
        errors.append("DATA_FILENAME_MISMATCH")
    if manifest.get("data_class") != "SYNTHETIC":
        errors.append("MANIFEST_DATA_CLASS_INVALID")
    if manifest.get("training_authorized") is not False:
        errors.append("MANIFEST_TRAINING_FLAG_MUST_BE_FALSE")
    if manifest.get("physical_validation") is not False:
        errors.append("MANIFEST_PHYSICAL_VALIDATION_FLAG_MUST_BE_FALSE")
    if manifest.get("measured_energy") is not False:
        errors.append("MANIFEST_MEASURED_ENERGY_FLAG_MUST_BE_FALSE")

    records: list[dict[str, Any]] = []
    for line_number, line in enumerate(raw.decode("utf-8").splitlines(), start=1):
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            errors.append(f"JSONL_PARSE_ERROR_LINE_{line_number}")
            continue
        if not isinstance(record, dict):
            errors.append(f"RECORD_NOT_OBJECT_LINE_{line_number}")
            continue
        records.append(record)

    if manifest.get("record_count") != len(records):
        errors.append("RECORD_COUNT_MISMATCH")
    scenario_ids = [record.get("scenario_id") for record in records]
    if scenario_ids != manifest.get("scenario_ids"):
        errors.append("SCENARIO_ID_LIST_MISMATCH")
    if len(set(scenario_ids)) != len(scenario_ids):
        errors.append("DUPLICATE_SCENARIO_ID")

    for record_index, record in enumerate(records):
        prefix = f"RECORD_{record_index}"
        if record.get("schema_version") != 2:
            errors.append(f"{prefix}_SCHEMA_VERSION_INVALID")
        if record.get("data_class") != "SYNTHETIC":
            errors.append(f"{prefix}_DATA_CLASS_INVALID")
        policy = record.get("ground_truth_policy", {})
        for flag in (
            "human_annotation", "manual_label_correction",
            "pseudo_labels", "ai_predictions_as_ground_truth",
        ):
            if policy.get(flag) is not False:
                errors.append(f"{prefix}_{flag.upper()}_MUST_BE_FALSE")
        if policy.get("training_authorized") is not False:
            errors.append(f"{prefix}_TRAINING_FLAG_MUST_BE_FALSE")

        energy = record.get("energy_model", {})
        budget = energy.get("budget_mj_per_frame")
        cost = energy.get("modeled_cost_mj_per_frame")
        if not isinstance(budget, (int, float)) or not isinstance(cost, (int, float)):
            errors.append(f"{prefix}_ENERGY_VALUES_MISSING")
        elif cost < 0 or budget < 0 or cost > budget + 1e-9:
            errors.append(f"{prefix}_ENERGY_BUDGET_EXCEEDED")
        if energy.get("measured_energy") is not False:
            errors.append(f"{prefix}_MEASURED_ENERGY_FLAG_MUST_BE_FALSE")

        frames = record.get("frames")
        if not isinstance(frames, list) or not frames:
            errors.append(f"{prefix}_FRAMES_MISSING")
            continue
        summary = record.get("summary", {})
        if summary.get("frame_count") != len(frames):
            errors.append(f"{prefix}_FRAME_COUNT_MISMATCH")
        counts = {"OBSERVED": 0, "DEGRADED": 0, "UNKNOWN": 0}
        previous_time = -1.0
        for frame_index, frame in enumerate(frames):
            frame_prefix = f"{prefix}_FRAME_{frame_index}"
            if frame.get("frame_index") != frame_index:
                errors.append(f"{frame_prefix}_INDEX_INVALID")
            capture_time = frame.get("capture_time_s")
            if not isinstance(capture_time, (int, float)) or capture_time < previous_time:
                errors.append(f"{frame_prefix}_TIME_INVALID")
            else:
                previous_time = capture_time
            if frame.get("hazard_detection") != "UNKNOWN":
                errors.append(f"{frame_prefix}_HAZARD_DETECTION_MUST_BE_UNKNOWN")
            attribution = frame.get("attribution", {})
            state = attribution.get("state")
            if state not in ALLOWED_ATTRIBUTION_STATES:
                errors.append(f"{frame_prefix}_ATTRIBUTION_STATE_INVALID")
            else:
                counts[state] += 1
            sector = attribution.get("sector")
            if (state == "OBSERVED") != (sector is not None):
                errors.append(f"{frame_prefix}_ATTRIBUTION_SECTOR_INCONSISTENT")
            for evidence in frame.get("sensor_evidence", []):
                if evidence.get("state") not in ALLOWED_SENSOR_STATES:
                    errors.append(f"{frame_prefix}_SENSOR_STATE_INVALID")
        for state, count in counts.items():
            if summary.get(f"{state.lower()}_count") != count:
                errors.append(f"{prefix}_{state}_SUMMARY_COUNT_MISMATCH")

    return {
        "valid": not errors,
        "error_count": len(errors),
        "errors": errors,
        "record_count": len(records),
        "data_sha256": actual_hash,
        "training_authorized": False,
        "scope": "ARTIFACT_INTEGRITY_ONLY_NOT_PHYSICAL_OR_SAFETY_VALIDATION",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", default="artifacts/nomad_n02_v02/nomad_n02_v02.jsonl")
    parser.add_argument("--manifest", default="artifacts/nomad_n02_v02/manifest.json")
    args = parser.parse_args()
    result = validate_dataset(args.data, args.manifest)
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
