"""Deterministic 2D N02 simulator v0.2.

Research fixture only. Geometry-derived labels are synthetic ground truth.
This is not a calibrated sensor model, hazard detector, or safety system.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any, Iterable

SCHEMA_VERSION = 2
SECTORS = ("FRONT", "LEFT", "REAR", "RIGHT")
SENSOR_CONFIG = {
    "CAM_FRONT": {"fov_deg": 120.0, "range_m": 6.0, "cost_mj": 3.0, "utility": 4.0},
    "PROX_RING": {"fov_deg": 360.0, "range_m": 2.5, "cost_mj": 1.0, "utility": 2.0},
}
DEFAULT_SCENARIOS = (
    "static_nominal", "moving_luggage", "crossing_object",
    "clock_uncertainty", "camera_dropout", "tight_energy_budget",
)


def _sector(x: float, y: float) -> str:
    angle = math.degrees(math.atan2(y, x)) % 360.0
    if angle < 45.0 or angle >= 315.0:
        return "FRONT"
    if angle < 135.0:
        return "LEFT"
    if angle < 225.0:
        return "REAR"
    return "RIGHT"


def _pose(t: float, speed: float, yaw_rate: float) -> tuple[float, float, float]:
    """Declared planar luggage trajectory; x/y in metres, yaw in radians."""
    yaw = yaw_rate * t
    if abs(yaw_rate) < 1e-12:
        return speed * t, 0.0, yaw
    radius = speed / yaw_rate
    return radius * math.sin(yaw), radius * (1.0 - math.cos(yaw)), yaw


def _object_world(t: float, scenario: str) -> tuple[float, float]:
    if scenario == "crossing_object":
        return 4.0, -2.0 + 0.8 * t
    return 4.0, 0.8


def _relative_geometry(
    t: float, scenario: str, speed: float, yaw_rate: float
) -> tuple[str, float, float]:
    """Return body-relative sector, range and signed bearing in degrees."""
    lx, ly, yaw = _pose(t, speed, yaw_rate)
    ox, oy = _object_world(t, scenario)
    dx, dy = ox - lx, oy - ly
    cosine, sine = math.cos(yaw), math.sin(yaw)
    body_x = cosine * dx + sine * dy
    body_y = -sine * dx + cosine * dy
    return (
        _sector(body_x, body_y),
        math.hypot(body_x, body_y),
        math.degrees(math.atan2(body_y, body_x)),
    )


def _inside_sensor_fov(sensor_id: str, bearing_deg: float) -> bool:
    """Check angular FOV; a 360-degree sensor covers every bearing."""
    fov = SENSOR_CONFIG[sensor_id]["fov_deg"]
    wrapped = (bearing_deg + 180.0) % 360.0 - 180.0
    return abs(wrapped) <= fov / 2.0 + 1e-9


def _interval_samples(
    low_s: float, high_s: float, max_step_s: float = 0.01
) -> list[float]:
    """Deterministic bounded-step coverage, not a continuous-time proof."""
    if not all(math.isfinite(v) for v in (low_s, high_s, max_step_s)):
        raise ValueError("interval bounds and step must be finite")
    if max_step_s <= 0 or high_s < low_s:
        raise ValueError("invalid interval or sampling step")
    if high_s == low_s:
        return [low_s]
    count = max(1, math.ceil((high_s - low_s) / max_step_s))
    return [low_s + (high_s - low_s) * i / count for i in range(count + 1)]


def _select_sensors(budget_mj: float) -> tuple[list[str], float]:
    if not math.isfinite(budget_mj) or budget_mj < 0:
        raise ValueError("energy budget must be finite and >= 0")
    ranked = sorted(
        SENSOR_CONFIG,
        key=lambda sid: (
            -(SENSOR_CONFIG[sid]["utility"] / SENSOR_CONFIG[sid]["cost_mj"]),
            sid,
        ),
    )
    selected: list[str] = []
    spent = 0.0
    for sensor_id in ranked:
        cost = SENSOR_CONFIG[sensor_id]["cost_mj"]
        if spent + cost <= budget_mj + 1e-12:
            selected.append(sensor_id)
            spent += cost
    return selected, spent


def _validate_scenario_parameters(
    scenario: str,
    duration_s: float,
    dt_s: float,
    speed_mps: float,
    yaw_rate_dps: float,
    clock_offset_s: float,
    clock_drift_ppm: float,
    timestamp_uncertainty_s: float,
    energy_budget_mj_per_frame: float,
) -> None:
    if scenario not in DEFAULT_SCENARIOS:
        raise ValueError(f"unknown scenario: {scenario}")
    values = (
        duration_s, dt_s, speed_mps, yaw_rate_dps, clock_offset_s,
        clock_drift_ppm, timestamp_uncertainty_s, energy_budget_mj_per_frame,
    )
    if not all(math.isfinite(value) for value in values):
        raise ValueError("all numeric parameters must be finite")
    if duration_s <= 0 or dt_s <= 0 or speed_mps < 0:
        raise ValueError("duration and timestep must be > 0; speed must be >= 0")
    if timestamp_uncertainty_s < 0:
        raise ValueError("timestamp uncertainty must be >= 0")
    if energy_budget_mj_per_frame < 0:
        raise ValueError("energy budget must be >= 0")


def simulate_scenario(
    scenario: str,
    duration_s: float = 5.0,
    dt_s: float = 0.25,
    speed_mps: float = 0.8,
    yaw_rate_dps: float = 8.0,
    clock_offset_s: float = 0.04,
    clock_drift_ppm: float = 80.0,
    timestamp_uncertainty_s: float = 0.03,
    energy_budget_mj_per_frame: float = 4.0,
    unavailable_sensors: tuple[str, ...] = (),
) -> dict[str, Any]:
    _validate_scenario_parameters(
        scenario, duration_s, dt_s, speed_mps, yaw_rate_dps,
        clock_offset_s, clock_drift_ppm, timestamp_uncertainty_s,
        energy_budget_mj_per_frame,
    )
    unknown_sensors = set(unavailable_sensors) - set(SENSOR_CONFIG)
    if unknown_sensors:
        raise ValueError(f"unknown sensor ids: {sorted(unknown_sensors)}")

    if scenario == "static_nominal":
        speed_mps, yaw_rate_dps = 0.0, 0.0
    elif scenario == "moving_luggage":
        yaw_rate_dps = 0.0
    elif scenario == "clock_uncertainty":
        timestamp_uncertainty_s = max(timestamp_uncertainty_s, 0.18)
    elif scenario == "tight_energy_budget":
        energy_budget_mj_per_frame = min(energy_budget_mj_per_frame, 1.0)

    selected, modeled_energy = _select_sensors(energy_budget_mj_per_frame)
    yaw_rate = math.radians(yaw_rate_dps)
    frames: list[dict[str, Any]] = []
    frame_count = int(math.floor(duration_s / dt_s + 1e-9)) + 1

    for index in range(frame_count):
        capture_time = index * dt_s
        gt_sector, gt_distance, _ = _relative_geometry(
            capture_time, scenario, speed_mps, yaw_rate
        )
        evidence: list[dict[str, Any]] = []

        for sensor_id in selected:
            if sensor_id in unavailable_sensors:
                evidence.append({
                    "sensor_id": sensor_id,
                    "state": "UNKNOWN",
                    "reason": "SYNTHETIC_SENSOR_UNAVAILABLE",
                })
                continue
            if (
                sensor_id == "CAM_FRONT"
                and scenario == "camera_dropout"
                and 1.5 <= capture_time < 3.0
            ):
                evidence.append({
                    "sensor_id": sensor_id,
                    "state": "UNKNOWN",
                    "reason": "SYNTHETIC_DROPOUT",
                })
                continue

            reported_time = (
                capture_time + clock_offset_s
                + clock_drift_ppm * 1e-6 * capture_time
            )
            low_time = max(0.0, reported_time - timestamp_uncertainty_s)
            high_time = max(low_time, reported_time + timestamp_uncertainty_s)
            sample_times = _interval_samples(low_time, high_time, 0.01)
            point_time = min(max(reported_time, low_time), high_time)
            point_sector, point_distance, point_bearing = _relative_geometry(
                point_time, scenario, speed_mps, yaw_rate
            )
            sample_geometry = [
                _relative_geometry(t, scenario, speed_mps, yaw_rate)
                for t in sample_times
            ]
            config = SENSOR_CONFIG[sensor_id]

            def covered(geometry: tuple[str, float, float]) -> bool:
                _, distance, bearing = geometry
                in_angle = (
                    sensor_id != "CAM_FRONT"
                    or _inside_sensor_fov(sensor_id, bearing)
                )
                return distance <= config["range_m"] + 1e-9 and in_angle

            coverage = [covered(geometry) for geometry in sample_geometry]
            if not any(coverage):
                evidence.append({
                    "sensor_id": sensor_id,
                    "state": "NOT_COVERED",
                    "point_estimate_sector": point_sector,
                    "point_estimate_bearing_deg": round(point_bearing, 6),
                    "interval_sample_count": len(sample_times),
                    "timestamp_reported_s": round(reported_time, 6),
                    "timestamp_uncertainty_s": timestamp_uncertainty_s,
                })
                continue

            possible_sectors = sorted({
                geometry[0]
                for geometry, is_covered in zip(sample_geometry, coverage)
                if is_covered
            })
            point_is_covered = covered((point_sector, point_distance, point_bearing))
            state = (
                "OBSERVED"
                if all(coverage) and len(possible_sectors) == 1 and point_is_covered
                else "DEGRADED"
            )
            evidence.append({
                "sensor_id": sensor_id,
                "state": state,
                "point_estimate_sector": point_sector,
                "point_estimate_bearing_deg": round(point_bearing, 6),
                "possible_sectors": possible_sectors,
                "interval_sample_count": len(sample_times),
                "interval_max_step_s": 0.01,
                "timestamp_reported_s": round(reported_time, 6),
                "timestamp_uncertainty_s": timestamp_uncertainty_s,
            })

        valid = [item for item in evidence if item["state"] in ("OBSERVED", "DEGRADED")]
        if not valid:
            attribution_state, attributed_sector = "UNKNOWN", None
        elif any(item["state"] == "DEGRADED" for item in valid):
            attribution_state, attributed_sector = "DEGRADED", None
        else:
            sectors = {item["point_estimate_sector"] for item in valid}
            if len(sectors) == 1:
                attribution_state, attributed_sector = "OBSERVED", next(iter(sectors))
            else:
                attribution_state, attributed_sector = "DEGRADED", None

        frames.append({
            "frame_index": index,
            "capture_time_s": round(capture_time, 6),
            "luggage_pose_gt": [
                round(value, 6)
                for value in _pose(capture_time, speed_mps, yaw_rate)
            ],
            "object_world_gt": [
                round(value, 6)
                for value in _object_world(capture_time, scenario)
            ],
            "ground_truth": {
                "source": "deterministic_analytic_geometry",
                "sector": gt_sector,
                "distance_m": round(gt_distance, 6),
            },
            "sensor_evidence": evidence,
            "attribution": {
                "state": attribution_state,
                "sector": attributed_sector,
            },
            "hazard_detection": "UNKNOWN",
        })

    observed = [
        frame for frame in frames
        if frame["attribution"]["state"] == "OBSERVED"
    ]
    correct = sum(
        frame["attribution"]["sector"] == frame["ground_truth"]["sector"]
        for frame in observed
    )
    return {
        "schema_version": SCHEMA_VERSION,
        "scenario_id": scenario,
        "data_class": "SYNTHETIC",
        "frames": frames,
        "energy_model": {
            "type": "DECLARED_PER_FRAME_COST_MODEL",
            "selected_sensors": selected,
            "budget_mj_per_frame": energy_budget_mj_per_frame,
            "modeled_cost_mj_per_frame": modeled_energy,
            "measured_energy": False,
        },
        "summary": {
            "frame_count": len(frames),
            "observed_count": sum(
                frame["attribution"]["state"] == "OBSERVED" for frame in frames
            ),
            "degraded_count": sum(
                frame["attribution"]["state"] == "DEGRADED" for frame in frames
            ),
            "unknown_count": sum(
                frame["attribution"]["state"] == "UNKNOWN" for frame in frames
            ),
            "observed_sector_accuracy": correct / len(observed) if observed else None,
        },
        "ground_truth_policy": {
            "source": "analytic_geometry_and_scripted_state",
            "human_annotation": False,
            "manual_label_correction": False,
            "pseudo_labels": False,
            "ai_predictions_as_ground_truth": False,
            "training_authorized": False,
        },
        "limitations": [
            "2D analytic kinematics only; not a calibrated physical sensor simulator.",
            "Sensor fields of view, ranges and costs are illustrative assumptions.",
            "Timestamp uncertainty uses <=10 ms deterministic sampling, not a formal continuous-time proof.",
            "Energy is modeled, not measured on hardware.",
            "No perception model is evaluated; hazard detection remains UNKNOWN.",
            "This fixture does not establish novelty, product safety or Q1 readiness.",
        ],
    }


def generate_dataset(
    out_dir: str | Path, scenarios: Iterable[str] = DEFAULT_SCENARIOS
) -> dict[str, Any]:
    scenario_ids = tuple(scenarios)
    if not scenario_ids:
        raise ValueError("at least one scenario is required")
    if len(set(scenario_ids)) != len(scenario_ids):
        raise ValueError("scenario list must not contain duplicates")
    rows = [simulate_scenario(name) for name in scenario_ids]

    output = Path(out_dir)
    output.mkdir(parents=True, exist_ok=True)
    payload = "".join(
        json.dumps(row, sort_keys=True, allow_nan=False) + "\n" for row in rows
    ).encode("utf-8")
    data_path = output / "nomad_n02_v02.jsonl"
    data_path.write_bytes(payload)
    manifest = {
        "manifest_version": 2,
        "generator": "research_tools.nomad_n02_simulator_v02",
        "scenario_ids": list(scenario_ids),
        "record_count": len(rows),
        "data_file": data_path.name,
        "data_sha256": hashlib.sha256(payload).hexdigest(),
        "data_bytes": len(payload),
        "data_class": "SYNTHETIC",
        "training_authorized": False,
        "physical_validation": False,
        "measured_energy": False,
    }
    manifest_bytes = (
        json.dumps(manifest, sort_keys=True, indent=2) + "\n"
    ).encode("utf-8")
    (output / "manifest.json").write_bytes(manifest_bytes)
    return {
        **manifest,
        "manifest_sha256": hashlib.sha256(manifest_bytes).hexdigest(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="artifacts/nomad_n02_v02")
    parser.add_argument("--scenario", choices=DEFAULT_SCENARIOS, action="append")
    args = parser.parse_args()
    result = generate_dataset(
        args.out, tuple(args.scenario or DEFAULT_SCENARIOS)
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
