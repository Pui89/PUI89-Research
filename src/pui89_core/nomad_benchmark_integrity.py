"""Independent integrity checks for AI NOMAD N02 benchmark results.

This validates report structure and internal consistency only. SHA-256 is not
a signature and does not establish source authenticity or physical truth.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from typing import Any

EXPECTED_BENCHMARK_ID = "AI_NOMAD_N02_FAULT_INJECTION_RECOVERY_V1"
EXPECTED_SCENARIOS = {
    "nominal",
    "physical_camera_shutter",
    "physical_camera_power_cut",
    "sensor_dropout",
    "clock_ahead",
    "stale_clock",
    "correlated_camera_fault",
    "recovery_after_sensor_failure",
    "cross_sensor_disagreement",
    "stale_health_telemetry",
}
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def validate_n02_fault_injection_benchmark(result: dict[str, Any]) -> dict[str, Any]:
    """Return independent structural/integrity findings without changing result."""
    errors: list[str] = []
    if not isinstance(result, dict):
        return {
            "validator_id": "AI_NOMAD_N02_BENCHMARK_INTEGRITY_V1",
            "valid": False,
            "errors": ["benchmark result must be a dictionary"],
        }

    required = {
        "schema_version", "benchmark_id", "data_class", "scenario_count",
        "passed_scenarios", "failed_scenarios", "overall_status",
        "configuration", "cases", "ground_truth_policy", "limitations",
        "benchmark_sha256",
    }
    missing = sorted(required - set(result))
    if missing:
        errors.append(f"missing required fields: {missing}")

    if result.get("schema_version") != 1:
        errors.append("unsupported schema_version")
    if result.get("benchmark_id") != EXPECTED_BENCHMARK_ID:
        errors.append("unexpected benchmark_id")
    if result.get("data_class") != "SYNTHETIC":
        errors.append("data_class must be SYNTHETIC")

    cases = result.get("cases")
    if not isinstance(cases, list):
        errors.append("cases must be a list")
        cases = []
    ids = [case.get("scenario_id") for case in cases if isinstance(case, dict)]
    if len(ids) != len(cases):
        errors.append("every case must be a dictionary with a scenario_id")
    if len(ids) != len(set(ids)):
        errors.append("duplicate scenario_id values")
    if set(ids) != EXPECTED_SCENARIOS or len(ids) != len(EXPECTED_SCENARIOS):
        errors.append("scenario set does not match the fixed V1 benchmark matrix")

    passed = 0
    failed = 0
    safety_boundary_valid = True
    for index, case in enumerate(cases):
        if not isinstance(case, dict):
            continue
        status = case.get("status")
        checks = case.get("checks")
        if not isinstance(checks, dict) or not checks or any(type(value) is not bool for value in checks.values()):
            errors.append(f"case[{index}] checks must be a non-empty dictionary of booleans")
            checks_valid = False
        else:
            checks_valid = True
        expected_status = None
        if checks_valid:
            expected_status = "PASS" if all(checks.values()) else "FAIL"
        if status != expected_status:
            errors.append(f"case[{index}] status does not agree with its checks")
        if status == "PASS":
            passed += 1
        elif status == "FAIL":
            failed += 1
        else:
            errors.append(f"case[{index}] has an invalid status")
        if case.get("risk_and_detection_policy") != "UNKNOWN":
            safety_boundary_valid = False
            errors.append(f"case[{index}] must keep risk_and_detection_policy UNKNOWN")
        digest = case.get("scenario_sha256")
        if not isinstance(digest, str) or not _SHA256_RE.fullmatch(digest):
            errors.append(f"case[{index}] has an invalid scenario_sha256")
        frames = case.get("frame_evidence")
        if not isinstance(frames, list) or not frames:
            errors.append(f"case[{index}] must contain frame_evidence")
            continue
        previous_time = -math.inf
        for frame_index, frame in enumerate(frames):
            if not isinstance(frame, dict):
                errors.append(f"case[{index}] frame[{frame_index}] must be a dictionary")
                continue
            time_s = frame.get("time_s")
            if (not isinstance(time_s, (int, float)) or isinstance(time_s, bool)
                    or not math.isfinite(time_s) or time_s < previous_time):
                errors.append(f"case[{index}] frame[{frame_index}] has invalid/non-monotonic time_s")
            else:
                previous_time = float(time_s)
            if frame.get("scene_risk") != "UNKNOWN":
                safety_boundary_valid = False
                errors.append(f"case[{index}] frame[{frame_index}] scene_risk must remain UNKNOWN")

    counts_valid = (
        result.get("scenario_count") == len(cases)
        and result.get("passed_scenarios") == passed
        and result.get("failed_scenarios") == failed
        and passed + failed == len(cases)
        and result.get("overall_status") == ("PASS" if failed == 0 and passed == len(cases) else "FAIL")
    )
    if not counts_valid:
        errors.append("summary counts or overall_status do not agree with case results")

    policy = result.get("ground_truth_policy")
    policy_valid = isinstance(policy, dict) and all(
        policy.get(key) is False for key in (
            "human_annotation", "manual_label_correction", "pseudo_labels",
            "ai_predictions_used_as_ground_truth", "training_authorized",
        )
    )
    if not policy_valid:
        errors.append("ground-truth policy must prohibit annotation, pseudo-labels and training authorization")

    supplied_digest = result.get("benchmark_sha256")
    hash_valid = False
    if isinstance(supplied_digest, str) and _SHA256_RE.fullmatch(supplied_digest):
        payload = dict(result)
        payload.pop("benchmark_sha256", None)
        try:
            canonical = json.dumps(
                payload, sort_keys=True, separators=(",", ":"), allow_nan=False
            ).encode("utf-8")
            hash_valid = hashlib.sha256(canonical).hexdigest() == supplied_digest
        except (TypeError, ValueError):
            errors.append("benchmark result cannot be canonicalized for SHA-256 verification")
    else:
        errors.append("benchmark_sha256 is missing or malformed")
    if isinstance(supplied_digest, str) and _SHA256_RE.fullmatch(supplied_digest) and not hash_valid:
        errors.append("benchmark_sha256 does not match the canonical report payload")

    return {
        "validator_id": "AI_NOMAD_N02_BENCHMARK_INTEGRITY_V1",
        "valid": not errors,
        "errors": errors,
        "benchmark_sha256_valid": hash_valid,
        "scenario_set_valid": set(ids) == EXPECTED_SCENARIOS and len(ids) == len(EXPECTED_SCENARIOS),
        "summary_counts_valid": counts_valid,
        "ground_truth_policy_valid": policy_valid,
        "safety_boundary_valid": safety_boundary_valid,
        "validated_case_count": len(cases),
    }
