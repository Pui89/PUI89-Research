"""Correlated synthetic temporal trajectories for physics-defined Section 1 topics.

This supplemental generator deliberately covers N01 and N02 only. It does not
reinterpret independent-scene datasets for the other ten topics as trajectories.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
from typing import Any

from .topic_generators import TOPIC_PRODUCTS

TEMPORAL_TOPICS = ("N01", "N02")
TRAJECTORY_SCHEMA = "pui89.section1.temporal_trajectory.v1"


def _round(value: float, digits: int = 5) -> float:
    return round(float(value), digits)


def _record_id(topic: str, seed: int, index: int) -> str:
    return f"{topic}-trajectory-v1-{seed}-{index:06d}"


def generate_n01_trajectory(seed: int, trajectory_index: int, *, steps: int = 120,
                            dt_s: float = 0.05) -> dict[str, Any]:
    """Generate one complete luggage handling event trajectory from event dynamics."""
    rng = random.Random((seed << 20) ^ trajectory_index ^ 0x4E3031)
    event = rng.choice(("pickup", "set_down", "tilt", "impact", "rolling", "stationary"))
    payload = rng.uniform(2.0, 18.0)
    onset = rng.randint(max(3, steps // 5), max(4, steps // 2))
    duration = rng.randint(3, max(4, steps // 8))
    offset = min(steps - 1, onset + duration)
    orientation0 = rng.uniform(-8.0, 8.0)
    accel = []
    gyro = []
    contact = []
    impulse = []
    labels = []
    for t in range(steps):
        # "stationary" is the no-handling-event reference state, not an
        # active event interval. Labeling it as active would create an
        # unobservable frame target under this motion-only sensor model.
        active = event != "stationary" and onset <= t <= offset
        phase = (t - onset) / max(duration, 1)
        ax = rng.gauss(0, 0.035)
        ay = rng.gauss(0, 0.035)
        az = rng.gauss(0, 0.045)
        angular = rng.gauss(0, 0.012)
        is_contact = False
        contact_impulse = 0.0
        if active:
            envelope = math.sin(math.pi * min(1.0, max(0.0, phase)))
            if event == "pickup":
                az += 2.2 * envelope
                angular += 0.8 * envelope
            elif event == "set_down":
                az -= 4.0 * envelope
                is_contact = t == onset
                contact_impulse = rng.uniform(2.0, 8.0) if is_contact else 0.0
            elif event == "impact":
                az -= 7.0 * envelope
                ax += rng.uniform(-1.8, 1.8) * envelope
                ay += rng.uniform(-1.8, 1.8) * envelope
                is_contact = t == onset
                contact_impulse = rng.uniform(8.0, 18.0) if is_contact else 0.0
            elif event == "tilt":
                angular += 2.0 * envelope
            elif event == "rolling":
                ax += 0.35 * envelope
                angular += 0.3 * envelope
        accel.append([_round(ax, 5), _round(ay, 5), _round(az, 5)])
        gyro.append(_round(angular, 5))
        contact.append(is_contact)
        impulse.append(_round(contact_impulse, 5))
        labels.append(event if active else "background")
    return {
        "schema_version": TRAJECTORY_SCHEMA,
        "topic_code": "N01",
        "product": TOPIC_PRODUCTS["N01"],
        "trajectory_id": _record_id("N01", seed, trajectory_index),
        "record_id": _record_id("N01", seed, trajectory_index),
        "sequence_id": _record_id("N01", seed, trajectory_index),
        "seed": seed,
        "data_class": "SYNTHETIC",
        "sample_period_s": dt_s,
        "frame_count": steps,
        "payload_mass_kg": _round(payload, 4),
        "time_s": [_round(i * dt_s, 5) for i in range(steps)],
        "inputs": {
            "imu_accel_xyz_mps2": accel,
            "imu_angular_speed_rad_s": gyro,
            "contact_event_observed": contact,
            "contact_impulse_ns_observed": impulse,
        },
        "ground_truth": {
            "event_type": event,
            "event_onset_s": _round(onset * dt_s, 5) if event != "stationary" else None,
            "event_offset_s": _round(offset * dt_s, 5) if event != "stationary" else None,
            "frame_event_state": labels,
            "peak_contact_impulse_ns": max(impulse),
            "human_annotation": False,
            "manual_label_correction": False,
            "pseudo_label": False,
            "ai_prediction_used_as_ground_truth": False,
            "source": "deterministic_event_conditioned_rigid_body_proxy_and_contact_impulse",
        },
        "limitations": [
            "Simplified rigid-body proxy; not calibrated to a physical suitcase or sensor.",
            "Synthetic event labels are simulator states, not human annotations.",
            "Impact exposure is not a luggage-damage or protection claim.",
        ],
    }


def generate_n02_trajectory(seed: int, trajectory_index: int, *, steps: int = 180,
                            dt_s: float = 5.0) -> dict[str, Any]:
    """Generate correlated degraded/healthy-reference thermal RC trajectories."""
    rng = random.Random((seed << 20) ^ trajectory_index ^ 0x4E3032)
    ambient = rng.uniform(20.0, 40.0)
    workload = rng.uniform(3.0, 18.0)
    baseline_rth = rng.uniform(0.65, 1.05)
    cth = 1800.0
    degradation = rng.choice(("healthy", "heatsink_resistance_increase",
                              "fan_efficiency_loss", "airflow_obstruction"))
    severity = rng.uniform(1.25, 2.0) if degradation != "healthy" else 1.0
    actual_rth = baseline_rth * severity if degradation == "heatsink_resistance_increase" else baseline_rth
    fan_efficiency = 1.0 / severity if degradation == "fan_efficiency_loss" else 1.0
    airflow_factor = 1.0 / severity if degradation == "airflow_obstruction" else 1.0
    actual_temp = ambient + 2.0
    healthy_temp = ambient + 2.0
    telemetry = []
    reference = []
    fan_rpm_series = []
    fan_power_series = []
    residual_truth = []
    for _ in range(steps):
        fan_rpm = 0.0 if actual_temp < 48.0 else min(4200.0, 900.0 + (actual_temp - 48.0) * 115.0)
        fan_power = 0.0 if fan_rpm == 0 else 0.7 + 2.3 * (fan_rpm / 4200.0) ** 2
        fan_gain = (fan_rpm / 4200.0) * 0.55 * fan_efficiency * airflow_factor
        actual_conductance = (1.0 / actual_rth) + fan_gain
        actual_heat_out = max(0.0, (actual_temp - ambient) * actual_conductance)
        actual_temp += ((workload - actual_heat_out) / cth) * dt_s
        healthy_gain = (fan_rpm / 4200.0) * 0.55
        healthy_conductance = (1.0 / baseline_rth) + healthy_gain
        healthy_heat_out = max(0.0, (healthy_temp - ambient) * healthy_conductance)
        healthy_temp += ((workload - healthy_heat_out) / cth) * dt_s
        observed = actual_temp + rng.gauss(0.0, 0.18)
        telemetry.append(_round(observed, 4))
        reference.append(_round(healthy_temp, 4))
        fan_rpm_series.append(_round(fan_rpm, 2))
        fan_power_series.append(_round(fan_power, 4))
        residual_truth.append(_round(actual_temp - healthy_temp, 4))
    sensor_fault = rng.random() < 0.06
    stale = rng.random() < 0.04
    if stale and steps >= 12:
        telemetry[-1] = telemetry[-12]
    if sensor_fault:
        telemetry = [None for _ in telemetry]
    known = not sensor_fault and not stale
    residual_observed = [
        _round(t - ref, 4) if t is not None else None
        for t, ref in zip(telemetry, reference)
    ]
    energy_wh = _round(sum(fan_power_series) * dt_s / 3600.0, 6)
    return {
        "schema_version": TRAJECTORY_SCHEMA,
        "topic_code": "N02",
        "product": TOPIC_PRODUCTS["N02"],
        "trajectory_id": _record_id("N02", seed, trajectory_index),
        "record_id": _record_id("N02", seed, trajectory_index),
        "sequence_id": _record_id("N02", seed, trajectory_index),
        "time_s": [_round(i * dt_s, 5) for i in range(steps)],
        "seed": seed,
        "data_class": "SYNTHETIC",
        "sample_period_s": dt_s,
        "frame_count": steps,
        "inputs": {
            "ambient_temperature_c": _round(ambient, 4),
            "workload_heat_w": _round(workload, 4),
            "healthy_thermal_resistance_k_per_w": _round(baseline_rth, 5),
            "thermal_capacitance_j_per_k": cth,
            "temperature_telemetry_c": telemetry,
            "healthy_reference_temperature_c": reference,
            "fan_rpm": fan_rpm_series,
            "fan_power_w": fan_power_series,
            "temperature_sensor_fault": sensor_fault,
            "temperature_sensor_stale": stale,
        },
        "ground_truth": {
            "status": "KNOWN" if known else "UNKNOWN",
            "degradation_state": degradation if known else None,
            "residual_observed_c": residual_observed if known else None,
            "residual_physics_reference_c": residual_truth if known else None,
            "fan_energy_wh": energy_wh,
            "human_annotation": False,
            "manual_label_correction": False,
            "pseudo_label": False,
            "ai_prediction_used_as_ground_truth": False,
            "source": "lumped_thermal_rc_state_and_injected_degradation_parameters",
        },
        "limitations": [
            "Lumped RC simulator is simplified and not identified from physical hardware.",
            "The healthy reference is a declared simulator model, not a validated product model.",
            "Thermal degradation labels are synthetic; no physical safety or cooling claim follows.",
        ],
    }


def generate_temporal_trajectories(topic_code: str, count: int = 100, seed: int = 89,
                                   *, steps: int | None = None) -> list[dict[str, Any]]:
    code = topic_code.upper()
    if code not in TEMPORAL_TOPICS:
        raise ValueError(f"correlated trajectory generator not yet specified for {code}")
    if not isinstance(count, int) or isinstance(count, bool) or count < 3 or count > 100000:
        raise ValueError("count must be an integer between 3 and 100000")
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise ValueError("seed must be an integer")
    if steps is not None and (not isinstance(steps, int) or isinstance(steps, bool) or steps < 3 or steps > 100000):
        raise ValueError("steps must be an integer between 3 and 100000")
    output = []
    for index in range(count):
        if code == "N01":
            output.append(generate_n01_trajectory(seed, index, steps=steps or 120))
        else:
            output.append(generate_n02_trajectory(seed, index, steps=steps or 180))
    return output


def validate_temporal_trajectories(rows: list[dict[str, Any]]) -> dict[str, Any]:
    errors: list[str] = []
    if not rows:
        errors.append("trajectory_dataset_empty")
    topic_codes = set()
    seen = set()
    for i, row in enumerate(rows):
        if not isinstance(row, dict):
            errors.append(f"row_{i}:not_object")
            continue
        code = row.get("topic_code")
        topic_codes.add(code)
        if code not in TEMPORAL_TOPICS:
            errors.append(f"row_{i}:unsupported_temporal_topic")
            continue
        if row.get("trajectory_id") in seen or not row.get("trajectory_id"):
            errors.append(f"row_{i}:duplicate_or_missing_trajectory_id")
        seen.add(row.get("trajectory_id"))
        n = row.get("frame_count")
        times = row.get("time_s") if code == "N01" else None
        inputs = row.get("inputs", {})
        if not isinstance(n, int) or n < 3:
            errors.append(f"row_{i}:invalid_frame_count")
            continue
        if code == "N01":
            gt = row.get("ground_truth", {})
            series = (inputs.get("imu_accel_xyz_mps2"), inputs.get("imu_angular_speed_rad_s"),
                      inputs.get("contact_event_observed"), inputs.get("contact_impulse_ns_observed"),
                      gt.get("frame_event_state"), times)
            if any(not isinstance(v, list) or len(v) != n for v in series):
                errors.append(f"row_{i}:n01_series_length_mismatch")
            elif any(times[j] <= times[j-1] for j in range(1, n)):
                errors.append(f"row_{i}:n01_timestamps_not_monotonic")
            elif any(bool(series[2][j]) != (series[3][j] > 0) for j in range(n)):
                errors.append(f"row_{i}:n01_contact_impulse_consistency_error")
            else:
                event = gt.get("event_type")
                labels = gt.get("frame_event_state", [])
                active = [j for j, label in enumerate(labels) if label != "background"]
                if event not in {"pickup", "set_down", "tilt", "impact", "rolling", "stationary"}:
                    errors.append(f"row_{i}:n01_invalid_event_type")
                elif event == "stationary":
                    if active or gt.get("event_onset_s") is not None or gt.get("event_offset_s") is not None:
                        errors.append(f"row_{i}:n01_stationary_must_be_no_event_reference")
                elif (not active or any(labels[j] != event for j in active)
                      or active != list(range(active[0], active[-1] + 1))
                      or abs(float(gt.get("event_onset_s", -1)) - times[active[0]]) > 1e-6
                      or abs(float(gt.get("event_offset_s", -1)) - times[active[-1]]) > 1e-6):
                    errors.append(f"row_{i}:n01_event_interval_ground_truth_mismatch")
        else:
            names = ("temperature_telemetry_c", "healthy_reference_temperature_c",
                     "fan_rpm", "fan_power_w")
            if any(not isinstance(inputs.get(k), list) or len(inputs[k]) != n for k in names):
                errors.append(f"row_{i}:n02_series_length_mismatch")
            times = row.get("time_s")
            if not isinstance(times, list) or len(times) != n or any(times[j] <= times[j-1] for j in range(1, n)):
                errors.append(f"row_{i}:n02_timestamps_invalid")
            gt = row.get("ground_truth", {})
            if gt.get("status") == "KNOWN":
                residual = gt.get("residual_observed_c")
                if not isinstance(residual, list) or len(residual) != n:
                    errors.append(f"row_{i}:n02_residual_series_length_mismatch")
                else:
                    observed = inputs.get("temperature_telemetry_c", [])
                    reference = inputs.get("healthy_reference_temperature_c", [])
                    if any(t is None or abs(float(residual[j]) - (float(t) - float(reference[j]))) > 0.001
                           for j, t in enumerate(observed)):
                        errors.append(f"row_{i}:n02_residual_observation_consistency_error")
            if gt.get("status") == "UNKNOWN" and gt.get("degradation_state") is not None:
                errors.append(f"row_{i}:n02_unknown_must_not_expose_degradation_label")
            if gt.get("status") == "KNOWN" and gt.get("degradation_state") not in {
                "healthy", "heatsink_resistance_increase", "fan_efficiency_loss", "airflow_obstruction"
            }:
                errors.append(f"row_{i}:n02_invalid_degradation_label")
        gt = row.get("ground_truth", {})
        if any(gt.get(k) is not False for k in (
            "human_annotation", "manual_label_correction", "pseudo_label",
            "ai_prediction_used_as_ground_truth"
        )):
            errors.append(f"row_{i}:label_policy_violation")
    return {
        "status": "PASS" if not errors else "FAIL",
        "records_checked": len(rows),
        "topic_codes": sorted(topic_codes),
        "errors": errors,
        "scope": "Temporal schema, sequence continuity and declared synthetic label policy; not physical validation.",
        "training_authorized": False,
        "experiments_executed": False,
    }


def canonical_temporal_jsonl(rows: list[dict[str, Any]]) -> bytes:
    return ("".join(json.dumps(row, sort_keys=True, separators=(",", ":"),
                               ensure_ascii=False, allow_nan=False) + "\n"
                    for row in rows)).encode("utf-8")


def temporal_dataset_manifest(rows: list[dict[str, Any]]) -> dict[str, Any]:
    if not rows:
        raise ValueError("cannot manifest an empty trajectory dataset")
    raw = canonical_temporal_jsonl(rows)
    return {
        "schema_version": TRAJECTORY_SCHEMA,
        "topic_code": rows[0]["topic_code"],
        "product": rows[0]["product"],
        "trajectory_count": len(rows),
        "frame_count_total": sum(row["frame_count"] for row in rows),
        "dataset_sha256": hashlib.sha256(raw).hexdigest(),
        "trajectory_ids": sorted(row["trajectory_id"] for row in rows),
        "ground_truth_policy": "deterministic_physics_and_simulator_states_only",
        "human_annotation": False,
        "manual_label_correction": False,
        "pseudo_labels": False,
        "training_authorized": False,
        "experiments_executed": False,
        "physical_validation_completed": False,
    }



def build_temporal_trajectory_portfolio(output_dir: str, *, count: int = 300,
                                        seed: int = 89) -> dict[str, Any]:
    """Write audited N01/N02 trajectories with frozen trajectory-level splits."""
    from pathlib import Path
    from .frozen_protocol import build_frozen_experiment_manifest

    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)
    results: dict[str, Any] = {}
    for code in TEMPORAL_TOPICS:
        rows = generate_temporal_trajectories(code, count=count, seed=seed)
        audit = validate_temporal_trajectories(rows)
        if audit["status"] != "PASS":
            raise ValueError(f"{code} trajectory audit failed: {audit['errors']}")
        split = build_frozen_experiment_manifest(rows, seed=seed)
        raw = canonical_temporal_jsonl(rows)
        manifest = temporal_dataset_manifest(rows)
        manifest["frozen_split"] = split
        manifest["validation"] = audit
        manifest["training_authorized"] = False
        manifest["experiments_executed"] = False
        folder = root / code
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "trajectories.jsonl").write_bytes(raw)
        manifest_raw = (json.dumps(manifest, sort_keys=True, indent=2,
                                   ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")
        (folder / "manifest.json").write_bytes(manifest_raw)
        results[code] = {
            "trajectory_count": len(rows),
            "frame_count_total": manifest["frame_count_total"],
            "dataset_sha256": manifest["dataset_sha256"],
            "records_sha256": hashlib.sha256(raw).hexdigest(),
            "manifest_sha256": hashlib.sha256(manifest_raw).hexdigest(),
            "split_leakage_check": split["split_leakage_check"],
        }
    portfolio = {
        "schema_version": "pui89.section1.temporal_portfolio.v1",
        "seed": seed,
        "trajectory_count_per_topic": count,
        "topics": results,
        "topic_count": len(results),
        "training_authorized": False,
        "experiments_executed": False,
        "physical_validation_completed": False,
    }
    raw = (json.dumps(portfolio, sort_keys=True, indent=2,
                      ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")
    (root / "temporal_portfolio_manifest.json").write_bytes(raw)
    return {
        "status": "PASS",
        "topic_count": len(results),
        "trajectory_count_per_topic": count,
        "portfolio_manifest_sha256": hashlib.sha256(raw).hexdigest(),
        "topics": results,
        "training_authorized": False,
        "experiments_executed": False,
    }
