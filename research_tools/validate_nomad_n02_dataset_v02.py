"""Independent integrity checks for generated N02 v0.2 JSONL artifacts.

This validates artifact structure and declared invariants only. It does not
validate sensor realism, hazard detection, safety, novelty, or training rights.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any

ALLOWED_ATTRIBUTION_STATES = {"OBSERVED", "DEGRADED", "UNKNOWN"}
ALLOWED_SENSOR_STATES = ALLOWED_ATTRIBUTION_STATES | {"NOT_COVERED"}


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def validate_dataset(data_path: str | Path, manifest_path: str | Path) -> dict[str, Any]:
    """Validate a JSONL dataset and manifest without trusting nested input shapes.

    File/JSON errors are returned as validation errors instead of uncaught
    exceptions. The result is an integrity gate, not a scientific validator.
    """
    data_file = Path(data_path)
    manifest_file = Path(manifest_path)
    errors: list[str] = []

    try:
        raw = data_file.read_bytes()
    except OSError as exc:
        return _result([f"DATA_READ_ERROR:{type(exc).__name__}"], 0, None)

    actual_hash = hashlib.sha256(raw).hexdigest()
    try:
        manifest_value = json.loads(manifest_file.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return _result(
            [f"MANIFEST_READ_OR_PARSE_ERROR:{type(exc).__name__}"],
            0,
            actual_hash,
        )
    if not isinstance(manifest_value, dict):
        return _result(["MANIFEST_NOT_OBJECT"], 0, actual_hash)
    manifest = manifest_value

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

    try:
        decoded = raw.decode("utf-8")
    except UnicodeDecodeError:
        errors.append("JSONL_UTF8_DECODE_ERROR")
        return _result(errors, 0, actual_hash)

    records: list[dict[str, Any]] = []
    for line_number, line in enumerate(decoded.splitlines(), start=1):
        if not line.strip():
            errors.append(f"JSONL_EMPTY_LINE_{line_number}")
            continue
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
    declared_ids = manifest.get("scenario_ids")
    if not isinstance(declared_ids, list) or scenario_ids != declared_ids:
        errors.append("SCENARIO_ID_LIST_MISMATCH")
    if len(set(sid for sid in scenario_ids if isinstance(sid, (str, int, float)))) != len(scenario_ids):
        errors.append("DUPLICATE_OR_INVALID_SCENARIO_ID")

    for record_index, record in enumerate(records):
        prefix = f"RECORD_{record_index}"
        if record.get("schema_version") != 2:
            errors.append(f"{prefix}_SCHEMA_VERSION_INVALID")
        if record.get("data_class") != "SYNTHETIC":
            errors.append(f"{prefix}_DATA_CLASS_INVALID")

        policy = record.get("ground_truth_policy")
        if not isinstance(policy, dict):
            errors.append(f"{prefix}_GROUND_TRUTH_POLICY_INVALID")
            policy = {}
        for flag in (
            "human_annotation", "manual_label_correction",
            "pseudo_labels", "ai_predictions_as_ground_truth",
        ):
            if policy.get(flag) is not False:
                errors.append(f"{prefix}_{flag.upper()}_MUST_BE_FALSE")
        if policy.get("training_authorized") is not False:
            errors.append(f"{prefix}_TRAINING_FLAG_MUST_BE_FALSE")

        energy = record.get("energy_model")
        if not isinstance(energy, dict):
            errors.append(f"{prefix}_ENERGY_MODEL_INVALID")
            energy = {}
        budget = energy.get("budget_mj_per_frame")
        cost = energy.get("modeled_cost_mj_per_frame")
        if not _is_number(budget) or not _is_number(cost):
            errors.append(f"{prefix}_ENERGY_VALUES_MISSING_OR_INVALID")
        elif cost < 0 or budget < 0 or cost > budget + 1e-9:
            errors.append(f"{prefix}_ENERGY_BUDGET_EXCEEDED")
        if energy.get("measured_energy") is not False:
            errors.append(f"{prefix}_MEASURED_ENERGY_FLAG_MUST_BE_FALSE")

        frames = record.get("frames")
        if not isinstance(frames, list) or not frames:
            errors.append(f"{prefix}_FRAMES_MISSING_OR_INVALID")
            continue
        summary = record.get("summary")
        if not isinstance(summary, dict):
            errors.append(f"{prefix}_SUMMARY_INVALID")
            summary = {}
        if summary.get("frame_count") != len(frames):
            errors.append(f"{prefix}_FRAME_COUNT_MISMATCH")

        counts = {"OBSERVED": 0, "DEGRADED": 0, "UNKNOWN": 0}
        previous_time = -math.inf
        for frame_index, frame in enumerate(frames):
            frame_prefix = f"{prefix}_FRAME_{frame_index}"
            if not isinstance(frame, dict):
                errors.append(f"{frame_prefix}_NOT_OBJECT")
                continue
            if frame.get("frame_index") != frame_index:
                errors.append(f"{frame_prefix}_INDEX_INVALID")
            capture_time = frame.get("capture_time_s")
            if not _is_number(capture_time) or capture_time < previous_time:
                errors.append(f"{frame_prefix}_TIME_INVALID")
            else:
                previous_time = capture_time
            if frame.get("hazard_detection") != "UNKNOWN":
                errors.append(f"{frame_prefix}_HAZARD_DETECTION_MUST_BE_UNKNOWN")

            attribution = frame.get("attribution")
            if not isinstance(attribution, dict):
                errors.append(f"{frame_prefix}_ATTRIBUTION_INVALID")
                attribution = {}
            state = attribution.get("state")
            if state not in ALLOWED_ATTRIBUTION_STATES:
                errors.append(f"{frame_prefix}_ATTRIBUTION_STATE_INVALID")
            else:
                counts[state] += 1
            sector = attribution.get("sector")
            if (state == "OBSERVED") != (sector is not None):
                errors.append(f"{frame_prefix}_ATTRIBUTION_SECTOR_INCONSISTENT")

            evidence_list = frame.get("sensor_evidence")
            if not isinstance(evidence_list, list):
                errors.append(f"{frame_prefix}_SENSOR_EVIDENCE_INVALID")
                continue
            for evidence_index, evidence in enumerate(evidence_list):
                if not isinstance(evidence, dict):
                    errors.append(f"{frame_prefix}_SENSOR_{evidence_index}_NOT_OBJECT")
                elif evidence.get("state") not in ALLOWED_SENSOR_STATES:
                    errors.append(f"{frame_prefix}_SENSOR_STATE_INVALID")

        for state, count in counts.items():
            if summary.get(f"{state.lower()}_count") != count:
                errors.append(f"{prefix}_{state}_SUMMARY_COUNT_MISMATCH")

    return _result(errors, len(records), actual_hash)


def _result(errors: list[str], record_count: int, data_hash: str | None) -> dict[str, Any]:
    return {
        "valid": not errors,
        "error_count": len(errors),
        "errors": errors,
        "record_count": record_count,
        "data_sha256": data_hash,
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
