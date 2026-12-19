"""Deterministic 2D N02 simulator v0.2: motion/timing uncertainty and energy budgets.

Research fixture only. Geometry-derived labels are synthetic ground truth.
This is not a calibrated sensor model, hazard detector, or safety system.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 2
SECTORS = ("FRONT", "LEFT", "REAR", "RIGHT")
SENSOR_CONFIG = {
    "CAM_FRONT": {"fov_deg": 120.0, "range_m": 6.0, "cost_mj": 3.0, "utility": 4.0},
    "PROX_RING": {"fov_deg": 360.0, "range_m": 2.5, "cost_mj": 1.0, "utility": 2.0},
}
DEFAULT_SCENARIOS = ("static_nominal", "moving_luggage", "crossing_object",
                     "clock_uncertainty", "camera_dropout", "tight_energy_budget")


def _sector(x: float, y: float) -> str:
    a = math.degrees(math.atan2(y, x)) % 360.0
    if a < 45.0 or a >= 315.0:
        return "FRONT"
    if a < 135.0:
        return "LEFT"
    if a < 225.0:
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


def _relative_geometry(t: float, scenario: str, speed: float,
                       yaw_rate: float) -> tuple[str, float, float]:
    """Return sector, range and signed body-relative bearing in degrees."""
    lx, ly, yaw = _pose(t, speed, yaw_rate)
    ox, oy = _object_world(t, scenario)
    dx, dy = ox - lx, oy - ly
    c, sn = math.cos(yaw), math.sin(yaw)
    bx, by = c * dx + sn * dy, -sn * dx + c * dy
    return _sector(bx, by), math.hypot(bx, by), math.degrees(math.atan2(by, bx))


def _relative_sector(t: float, scenario: str, speed: float, yaw_rate: float) -> tuple[str, float]:
    sector, distance, _ = _relative_geometry(t, scenario, speed, yaw_rate)
    return sector, distance


def _inside_sensor_fov(sensor_id: str, bearing_deg: float) -> bool:
    """Check angular FOV, not coarse sector membership."""
    fov = SENSOR_CONFIG[sensor_id]["fov_deg"]
    wrapped = (bearing_deg + 180.0) % 360.0 - 180.0
    return abs(wrapped) <= fov / 2.0 + 1e-9


def _interval_samples(low_s: float, high_s: float,
                      max_step_s: float = 0.01) -> list[float]:
    """Deterministic bounded-step coverage of the complete time interval."""
    if high_s <= low_s:
        return [low_s]
    count = max(1, math.ceil((high_s - low_s) / max_step_s))
    return [low_s + (high_s - low_s) * i / count for i in range(count + 1)]


def _select_sensors(budget_mj: float) -> tuple[list[str], float]:
    if not math.isfinite(budget_mj) or budget_mj < 0:
        raise ValueError("energy budget must be finite and >= 0")
    ranked = sorted(SENSOR_CONFIG, key=lambda k: (
        -(SENSOR_CONFIG[k]["utility"] / SENSOR_CONFIG[k]["cost_mj"]), k))
    chosen: list[str] = []
    spent = 0.0
    for sid in ranked:
        cost = SENSOR_CONFIG[sid]["cost_mj"]
        if spent + cost <= budget_mj + 1e-12:
            chosen.append(sid)
            spent += cost
    return chosen, spent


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
    if scenario not in DEFAULT_SCENARIOS:
        raise ValueError(f"unknown scenario: {scenario}")
    unknown_sensors = set(unavailable_sensors) - set(SENSOR_CONFIG)
    if unknown_sensors:
        raise ValueError(f"unknown sensor ids: {sorted(unknown_sensors)}")
    values = (duration_s, dt_s, speed_mps, yaw_rate_dps, clock_offset_s,
              clock_drift_ppm, timestamp_uncertainty_s, energy_budget_mj_per_frame)
    if not all(math.isfinite(v) for v in values):
        raise ValueError("all numeric parameters must be finite")
    if duration_s <= 0 or dt_s <= 0 or speed_mps < 0 or timestamp_uncertainty_s < 0:
        raise ValueError("invalid duration, timestep, speed or timestamp uncertainty")
    if scenario == "static_nominal":
        speed_mps, yaw_rate_dps = 0.0, 0.0
    if scenario == "moving_luggage":
        yaw_rate_dps = 0.0
    if scenario == "clock_uncertainty":
        timestamp_uncertainty_s = max(timestamp_uncertainty_s, 0.18)
    if scenario == "tight_energy_budget":
        energy_budget_mj_per_frame = min(energy_budget_mj_per_frame, 1.0)
    if scenario == "camera_dropout":
        pass

    selected, modeled_energy = _select_sensors(energy_budget_mj_per_frame)
    yaw_rate = math.radians(yaw_rate_dps)
    frames = []
    t = 0.0
    index = 0
    while t <= duration_s + 1e-9:
        gt_sector, gt_distance = _relative_sector(t, scenario, speed_mps, yaw_rate)
        sensor_evidence = []
        for sid in selected:
            if sid in unavailable_sensors:
                sensor_evidence.append({"sensor_id": sid, "state": "UNKNOWN",
                                        "reason": "SYNTHETIC_SENSOR_UNAVAILABLE"})
                continue
            if sid == "CAM_FRONT" and scenario == "camera_dropout" and 1.5 <= t < 3.0:
                sensor_evidence.append({"sensor_id": sid, "state": "UNKNOWN",
                                        "reason": "SYNTHETIC_DROPOUT"})
                continue
            cfg = SENSOR_CONFIG[sid]
            reported = t + clock_offset_s + clock_drift_ppm * 1e-6 * t
            if scenario == "clock_uncertainty":
                uncertainty = timestamp_uncertainty_s
            else:
                uncertainty = timestamp_uncertainty_s
            # Check the complete bounded time interval at <=10 ms deterministic steps.
            # This is conservative numerical sampling, not a continuous-time proof.
            low_t = max(0.0, reported - uncertainty)
            high_t = max(low_t, reported + uncertainty)
            point_sector, point_distance, point_bearing = _relative_geometry(
                reported, scenario, speed_mps, yaw_rate)
            samples = _interval_samples(low_t, high_t)
            geometries = [
                _relative_geometry(sample_t, scenario, speed_mps, yaw_rate)
                for sample_t in samples
            ]
            covered = [
                distance <= cfg["range_m"] + 1e-9
                and (sid != "CAM_FRONT" or _inside_sensor_fov(sid, bearing))
                for _, distance, bearing in geometries
            ]
            if not any(covered):
                sensor_evidence.append({"sensor_id": sid, "state": "NOT_COVERED",
                                        "point_sector": point_sector})
                continue
            possible = sorted({sector for (sector, _, _), is_covered
                               in zip(geometries, covered) if is_covered})
            interval_state = ("OBSERVED" if all(covered) and len(possible) == 1
                              else "DEGRADED")
            sensor_evidence.append({"sensor_id": sid, "state": "NOT_COVERED",
                                        "point_sector": point_sector})
                continue
            if sid == "CAM_FRONT" and point_sector not in ("FRONT", "LEFT", "RIGHT"):
                sensor_evidence.append({"sensor_id": sid, "state": "NOT_COVERED",
                                        "point_sector": point_sector})
                continue
            low_sector, _ = _relative_sector(max(0.0, reported - uncertainty),
                                              scenario, speed_mps, yaw_rate)
            high_sector, _ = _relative_sector(reported + uncertainty,
                                               scenario, speed_mps, yaw_rate)
            possible = sorted({low_sector, point_sector, high_sector})
            interval_state = "OBSERVED" if len(possible) == 1 else "DEGRADED"
            sensor_evidence.append({
                "sensor_id": sid,
                "state": interval_state,
                "point_estimate_sector": point_sector,
                "point_estimate_bearing_deg": round(point_bearing, 6),
                "possible_sectors": possible,
                "interval_sample_count": len(samples),
                "interval_max_step_s": 0.01,
                "timestamp_reported_s": round(reported, 6),
                "timestamp_uncertainty_s": timestamp_uncertainty_s,
                "synthetic_capture_sector": bearing_sector,
            })

        valid = [e for e in sensor_evidence if e["state"] in ("OBSERVED", "DEGRADED")]
        if not valid:
            attribution_state, attributed = "UNKNOWN", None
        elif any(e["state"] == "DEGRADED" for e in valid):
            attribution_state, attributed = "DEGRADED", None
        else:
            sectors = {e["point_estimate_sector"] for e in valid}
            attribution_state = "OBSERVED" if len(sectors) == 1 else "DEGRADED"
            attributed = next(iter(sectors)) if attribution_state == "OBSERVED" else None

        frames.append({
            "frame_index": index, "capture_time_s": round(t, 6),
            "luggage_pose_gt": [round(v, 6) for v in _pose(t, speed_mps, yaw_rate)],
            "object_world_gt": [round(v, 6) for v in _object_world(t, scenario)],
            "ground_truth": {"source": "deterministic_analytic_geometry",
                             "sector": gt_sector, "distance_m": round(gt_distance, 6)},
            "sensor_evidence": sensor_evidence,
            "attribution": {"state": attribution_state, "sector": attributed},
            "hazard_detection": "UNKNOWN",
        })
        t += dt_s
        index += 1

    observable = [f for f in frames if f["attribution"]["state"] == "OBSERVED"]
    correct = sum(f["attribution"]["sector"] == f["ground_truth"]["sector"]
                  for f in observable)
    return {
        "schema_version": SCHEMA_VERSION, "scenario_id": scenario,
        "data_class": "SYNTHETIC", "frames": frames,
        "energy_model": {
            "type": "DECLARED_PER_FRAME_COST_MODEL",
            "selected_sensors": selected,
            "budget_mj_per_frame": energy_budget_mj_per_frame,
            "modeled_cost_mj_per_frame": modeled_energy,
            "measured_energy": False,
        },
        "summary": {
            "frame_count": len(frames),
            "observed_count": sum(f["attribution"]["state"] == "OBSERVED" for f in frames),
            "degraded_count": sum(f["attribution"]["state"] == "DEGRADED" for f in frames),
            "unknown_count": sum(f["attribution"]["state"] == "UNKNOWN" for f in frames),
            "observed_sector_accuracy": correct / len(observable) if observable else None,
        },
        "ground_truth_policy": {
            "source": "analytic_geometry_and_scripted_state",
            "human_annotation": False, "manual_label_correction": False,
            "pseudo_labels": False, "ai_predictions_as_ground_truth": False,
            "training_authorized": False,
        },
        "limitations": [
            "2D analytic kinematics only; not a calibrated physical sensor simulator.",
            "Sensor fields of view, ranges and costs are illustrative assumptions.",
            "Timestamp uncertainty is checked at <=10 ms deterministic steps; this is not a formal continuous-time proof or measured clock behavior.",
            "Front-camera FOV uses angular bearing (120 degrees total), not coarse sector membership.",
            "Energy is modeled, not measured on hardware.",
            "No perception model is evaluated; hazard detection remains UNKNOWN.",
            "This fixture does not establish novelty, product safety or Q1 readiness."
        ],
    }


def generate_dataset(out_dir: str | Path, scenarios=DEFAULT_SCENARIOS) -> dict[str, Any]:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    rows = [simulate_scenario(name) for name in scenarios]
    payload = "".join(json.dumps(row, sort_keys=True, allow_nan=False) + "\n"
                      for row in rows).encode("utf-8")
    data_path = out / "nomad_n02_v02.jsonl"
    data_path.write_bytes(payload)
    manifest = {
        "manifest_version": 2, "generator": "research_tools.nomad_n02_simulator_v02",
        "scenario_ids": list(scenarios), "record_count": len(rows),
        "data_file": data_path.name, "data_sha256": hashlib.sha256(payload).hexdigest(),
        "data_bytes": len(payload), "data_class": "SYNTHETIC",
        "training_authorized": False, "physical_validation": False,
        "measured_energy": False,
    }
    manifest_bytes = (json.dumps(manifest, sort_keys=True, indent=2) + "\n").encode()
    (out / "manifest.json").write_bytes(manifest_bytes)
    return {**manifest, "manifest_sha256": hashlib.sha256(manifest_bytes).hexdigest()}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="artifacts/nomad_n02_v02")
    parser.add_argument("--scenario", choices=DEFAULT_SCENARIOS, action="append")
    args = parser.parse_args()
    print(json.dumps(generate_dataset(args.out, tuple(args.scenario or DEFAULT_SCENARIOS)),
                     indent=2))


if __name__ == "__main__":
    main()
