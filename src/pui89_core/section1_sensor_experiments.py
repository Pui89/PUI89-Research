"""Deterministic candidate-sensor experiments for Section 1.

All outputs are idealized procedural proxies, not RF/EM propagation, radar,
material-property, or calibrated hardware simulations. Ground truth is generated
from independent scenario state, never from sensor readings or model predictions.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
from typing import Any

from concurrent.futures import ThreadPoolExecutor

from .multimodal_synthetic import SENSOR_CHANNELS, TOPIC_PRODUCTS

VERSION = "0.1.0"
TOPIC_CANDIDATES = {
    "C01": (),
    "C02": ("FMCW_MMWAVE_RADAR", "UWB"),
    "S01": ("FMCW_MMWAVE_RADAR",),
    "S02": ("INDUCTIVE_EDDY_CURRENT",),
    "H01": ("WIFI_CSI", "UWB", "BLE_CHANNEL_SOUNDING", "FMCW_MMWAVE_RADAR"),
    "H02": ("CAPACITIVE", "MICROWAVE_DIELECTRIC"),
    "N01": ("UWB",),
    "N02": (),
    "V01": ("FMCW_MMWAVE_RADAR",),
    "V02": ("FMCW_MMWAVE_RADAR",),
    "M01": ("FMCW_MMWAVE_RADAR",),
    "M02": (),
}
UNITS = {
    "FMCW_MMWAVE_RADAR": {"range_m": "metre", "snr_db": "dB", "valid": "boolean"},
    "UWB": {"range_m": "metre", "range_std_m": "metre", "valid": "boolean"},
    "WIFI_CSI": {"amplitude_var": "normalized_variance", "phase_var_rad": "rad2", "valid": "boolean"},
    "BLE_CHANNEL_SOUNDING": {"range_m": "metre", "quality": "ratio", "valid": "boolean"},
    "RFID_NFC": {"tag_detected": "boolean", "rssi_dbm": "dBm", "valid": "boolean"},
    "CAPACITIVE": {"capacitance_pf": "pF", "delta_pf": "pF", "valid": "boolean"},
    "INDUCTIVE_EDDY_CURRENT": {"impedance_delta": "ratio", "conductivity_proxy": "ratio", "valid": "boolean"},
    "MICROWAVE_DIELECTRIC": {"permittivity_proxy": "ratio", "loss_proxy": "ratio", "valid": "boolean"},
    "THZ": {"spectral_contrast_proxy": "ratio", "valid": "boolean"},
    "GPR": {"subsurface_reflection_proxy": "ratio", "valid": "boolean"},
}
# These variables define simulated scenario state; no sensor output is used to
# construct them. Topic-specific target is explicit to prevent claim drift.
GROUND_TRUTH_FIELDS = {
    "C01": ("appearance_group", "appearance_hue_deg", "surface_texture_index", "surface_reflectance"),
    "C02": ("target_range_m", "target_visible"),
    "S01": ("terrain_slope_deg", "terrain_roughness_index", "robot_support_margin", "traversable", "obstacle_range_m", "obstacle_present"),
    "S02": ("terrain_excitation_level", "robot_anomaly_injected", "component_fault", "fault_severity"),
    "H01": ("occupancy_present", "room_zone", "anchor_range_m"),
    "H02": ("home_hazard_present", "home_hazard_type", "water_present", "sensor_fault_injected", "leak_location"),
    "N01": ("handling_event", "luggage_zone", "luggage_anchor_range_m", "impact_impulse"),
    "N02": ("cooling_fault_injected", "thermal_residual_c", "fan_rpm", "fan_power_w", "ambient_temperature_c", "workload_w"),
    "V01": ("obstacle_range_m", "obstacle_present", "water_depth_mm", "water_surface_range_m", "road_plane_range_m"),
    "V02": ("hazard_present", "hazard_time_s", "hazard_range_m", "sensor_fault_injected"),
    "M01": ("water_surface_range_m", "road_plane_range_m", "water_depth_mm"),
    "M02": ("stability_anomaly", "sensor_fault_injected", "stability_margin", "steering_input"),
}
RISK_TOPICS = {"S01", "V01", "V02", "M01"}

def _clip(x: float, lo: float, hi: float) -> float:
    return min(hi, max(lo, x))

def _scenario(topic: str, index: int, rng: random.Random) -> dict[str, Any]:
    # Independent latent state; values are deliberately generic and synthetic.
    present = bool(index % 3 != 0)
    range_m = 1.0 + (index % 9) * 0.65
    fault = bool(index % 4 == 0)
    water_mm = (index % 6) * 35 if topic in ("M01", "V01") else 0
    terrain_slope = float((index % 7) * 6)
    terrain_roughness = (index % 5) / 4.0
    support_margin = max(0.05, 0.8 - terrain_slope / 60.0 - terrain_roughness * 0.25)
    stability_anomaly = bool(index % 5 == 0)
    sensor_fault = bool(index % 7 == 0)
    home_hazard_present = bool(index % 4 != 0)
    home_hazard_type = ("water", "smoke", "electrical")[index % 3] if home_hazard_present else "none"
    water_present = bool(home_hazard_present and home_hazard_type == "water")
    state = {
        "appearance_group": index % 4,
        "appearance_hue_deg": (index % 4) * 72.0 + rng.uniform(-4, 4),
        "surface_texture_index": (index % 7) / 6.0,
        "surface_reflectance": 0.25 + (index % 5) * 0.12,
        "target_range_m": range_m, "target_visible": present,
        "obstacle_range_m": range_m, "obstacle_present": present,
        "component_fault": fault, "fault_severity": 0.8 if fault else 0.05,
        "terrain_slope_deg": terrain_slope, "terrain_roughness_index": terrain_roughness,
        "robot_support_margin": support_margin,
        "traversable": bool(terrain_slope <= 24 and terrain_roughness <= 0.75 and support_margin > 0.2),
        "terrain_excitation_level": (index % 6) * 0.15,
        "robot_anomaly_injected": fault,
        "occupancy_present": present, "room_zone": f"zone_{index % 3}",
        "water_present": water_present,
        "home_hazard_present": home_hazard_present, "home_hazard_type": home_hazard_type,
        "sensor_fault_injected": sensor_fault, "leak_location": f"sector_{index % 2}",
        "tagged_item_present": present, "tagged_item_zone": f"zone_{index % 3}",
        "handling_event": ("lift", "tilt", "roll", "set_down", "impact")[index % 5],
        "luggage_zone": f"zone_{index % 3}", "luggage_anchor_range_m": 0.5 + (index % 6) * 0.3,
        "impact_impulse": 1.1 if index % 5 == 4 else 0.08,
        "hazard_present": present, "hazard_time_s": index * 0.1,
        "hazard_range_m": 1.5 + (index % 7) * 0.55,
        "anchor_range_m": 1.0 + (index % 5) * 0.4,
        "tagged_item_range_m": 0.5 + (index % 6) * 0.3,
        "cooling_fault_injected": bool(index % 4 == 0),
        "thermal_residual_c": 1.2 if index % 4 == 0 else 0.08,
        "fan_rpm": 1500 if index % 4 == 0 else 2100,
        "fan_power_w": 3.8 if index % 4 == 0 else 4.4,
        "ambient_temperature_c": 25.0 + (index % 5), "workload_w": 8.0 + (index % 4) * 2.0,
        "water_surface_range_m": 1.2 + water_mm / 1000.0,
        "road_plane_range_m": 1.2, "water_depth_mm": water_mm,
        "stability_anomaly": stability_anomaly, "stability_margin": 0.75 if not stability_anomaly else 0.12,
        "steering_input": 0.1 + (index % 3) * 0.05,
        "scenario_id": f"{topic}-scenario-{index:05d}",
    }
    return state

def _measure(modality: str, state: dict[str, Any], topic: str,
             rng: random.Random, noise_scale: float, dropout: bool) -> dict[str, Any]:
    valid = not dropout
    if modality in ("FMCW_MMWAVE_RADAR", "UWB", "BLE_CHANNEL_SOUNDING"):
        if topic == "H01":
            target = state["anchor_range_m"]
        elif topic == "N01":
            target = state["luggage_anchor_range_m"]
        elif topic == "V02":
            target = state["hazard_range_m"]
        elif topic == "M01":
            target = state["water_surface_range_m"]
        elif topic == "C02":
            target = state["target_range_m"]
        else:
            target = state["obstacle_range_m"]
        noise = rng.gauss(0, noise_scale * (0.02 if modality != "FMCW_MMWAVE_RADAR" else 0.05))
        if modality == "FMCW_MMWAVE_RADAR":
            return {"range_m": round(_clip(target + noise, 0.05, 100), 5),
                    "snr_db": round(_clip(25 - noise_scale * 8 + rng.gauss(0, 1), -10, 40), 3),
                    "valid": valid}
        if modality == "UWB":
            return {"range_m": round(_clip(target + noise, 0.05, 100), 5),
                    "range_std_m": round(abs(noise) + 0.005, 5), "valid": valid}
        return {"range_m": round(_clip(target + noise * 1.5, 0.05, 100), 5),
                "quality": round(_clip(1 - noise_scale * 0.4, 0, 1), 4), "valid": valid}
    if modality == "WIFI_CSI":
        occ = float(state.get("occupancy_present", False))
        return {"amplitude_var": round(max(0, 0.1 + occ * 0.7 + rng.gauss(0, noise_scale * .1)), 5),
                "phase_var_rad": round(max(0, 0.05 + occ * .4 + rng.gauss(0, noise_scale * .05)), 5),
                "valid": valid}
    if modality == "RFID_NFC":
        detected = bool(state.get("tagged_item_present", False)) and rng.random() > noise_scale * .2
        return {"tag_detected": detected, "rssi_dbm": round(-55 + rng.gauss(0, 4 + noise_scale * 5), 3),
                "valid": valid}
    if modality == "CAPACITIVE":
        wet = float(state.get("water_present", False))
        delta = wet * 18.0 + rng.gauss(0, noise_scale * 1.2)
        return {"capacitance_pf": round(22 + delta, 5), "delta_pf": round(delta, 5), "valid": valid}
    if modality == "INDUCTIVE_EDDY_CURRENT":
        severity = float(state.get("fault_severity", 0))
        delta = severity * .5 + rng.gauss(0, noise_scale * .03)
        return {"impedance_delta": round(delta, 5),
                "conductivity_proxy": round(_clip(1 - delta, 0, 1), 5), "valid": valid}
    if modality == "MICROWAVE_DIELECTRIC":
        wet = float(state.get("water_present", False))
        return {"permittivity_proxy": round(2 + wet * 4 + rng.gauss(0, noise_scale * .2), 5),
                "loss_proxy": round(0.1 + wet * .3 + rng.gauss(0, noise_scale * .03), 5), "valid": valid}
    if modality == "THZ":
        return {"spectral_contrast_proxy": round(rng.random(), 5), "valid": valid}
    if modality == "GPR":
        return {"subsurface_reflection_proxy": round(rng.random(), 5), "valid": valid}
    raise ValueError(f"unsupported modality: {modality}")

def _measure_baseline(topic: str, state: dict[str, Any], rng: random.Random,
                      noise_scale: float) -> dict[str, Any]:
    """Generate procedural proxies for each topic's already-declared Section 1 channels."""
    out = {}
    for channel in SENSOR_CHANNELS[topic]:
        noise = rng.gauss(0, 0.01 * noise_scale)
        if channel in ("surface_hue",):
            value = state["appearance_hue_deg"] + noise * 10
        elif channel == "surface_reflectance":
            value = state["surface_reflectance"] + noise
        elif channel == "rgb_mean":
            value = _clip(state["surface_reflectance"] + noise, 0, 1)
        elif channel in ("depth", "camera_range", "radar_range"):
            value = state.get("target_range_m", state.get("obstacle_range_m", 2.0)) + noise
        elif channel == "disparity":
            value = max(0.0, 100.0 / max(0.1, state.get("target_range_m", 2.0)) + noise)
        elif channel == "left_camera_u":
            value = 320.0 + noise * 100
        elif channel == "right_camera_u":
            value = 300.0 + noise * 100
        elif channel == "water_depth":
            value = float(state.get("water_depth_mm", 0)) + noise * 10
        elif channel == "water_leak":
            value = bool(state.get("water_present", False))
        elif channel in ("temperature",):
            value = 32.0 + float(state.get("thermal_residual_c", 0.0)) + noise
        elif channel == "fan_rpm":
            value = float(state.get("fan_rpm", 0)) + noise * 100
        elif channel == "fan_power":
            value = float(state.get("fan_power_w", 0)) + noise
        elif channel == "battery_state":
            value = 85.0 + noise
        elif channel in ("occupancy_present",):
            value = bool(state.get("occupancy_present", False))
        elif channel in ("pir_motion", "thermal_presence"):
            value = (0.8 if state.get("occupancy_present", False) else 0.1) + noise
        elif channel == "door_contact":
            value = bool(state.get("occupancy_present", False))
        elif channel == "foot_contact_count":
            value = int(2 + (state.get("obstacle_present", False)))
        elif channel == "terrain_slope":
            value = float(state.get("terrain_slope_deg", 5.0)) + noise
        elif channel in ("imu_accel_z", "chassis_accel_z"):
            value = 9.81 + noise
        elif channel in ("imu_accel_x", "imu_accel_y", "chassis_accel_x", "chassis_accel_y"):
            value = (0.9 if state.get("handling_event") == "impact" else 0.0) + noise
        elif channel == "motor_current":
            value = 2.0 + float(state.get("fault_severity", 0)) + noise
        elif channel == "contact_impulse":
            value = float(state.get("impact_impulse", 0.4)) + noise
        elif channel == "angular_speed":
            value = 0.2 + noise
        elif channel == "water_current":
            value = 0.15 + noise
        elif channel == "visibility":
            value = 0.9 + noise
        elif channel == "edge_clearance":
            value = 0.8 + noise
        elif channel == "wheel_speed":
            value = 4.0 + noise
        elif channel == "imu_yaw":
            value = 0.02 + noise
        elif channel == "steering":
            value = float(state.get("steering_input", 0.1)) + noise
        elif channel == "friction_estimate":
            value = 0.65 + noise
        elif channel == "camera_risk":
            value = 0.7 if state.get("hazard_present", False) else 0.1
        elif channel == "radar_risk":
            value = 0.65 if state.get("hazard_present", False) else 0.12
        elif channel == "timestamp_age":
            value = 0.02 + abs(noise)
        elif channel == "smoke":
            value = 0.05 + abs(noise)
        elif channel == "current":
            value = 1.5 + noise
        elif channel == "humidity":
            value = 55.0 + noise * 10
        else:
            value = noise
        out[channel] = round(float(value), 6) if isinstance(value, (int, float)) and not isinstance(value, bool) else value
    return out

def generate_topic_experiment(topic: str, samples: int = 100, seed: int = 8901,
                              noise_scale: float = 1.0, dropout_rate: float = 0.0) -> dict[str, Any]:
    if topic not in TOPIC_PRODUCTS:
        raise ValueError(f"unknown topic: {topic}")
    if not isinstance(samples, int) or isinstance(samples, bool) or samples < 1:
        raise ValueError("samples must be a positive integer")
    if not isinstance(noise_scale, (int, float)) or isinstance(noise_scale, bool) or not math.isfinite(noise_scale) or not 0 <= noise_scale <= 100:
        raise ValueError("noise_scale must be finite and in [0,100]")
    if not isinstance(dropout_rate, (int, float)) or isinstance(dropout_rate, bool) or not math.isfinite(dropout_rate) or not 0 <= dropout_rate <= 1:
        raise ValueError("dropout_rate must be finite and in [0,1]")
    rng = random.Random(seed)
    rows = []
    for i in range(samples):
        state = _scenario(topic, i, rng)
        signals = {}
        for modality in TOPIC_CANDIDATES[topic]:
            dropped = rng.random() < dropout_rate
            signals[modality] = _measure(modality, state, topic, rng, noise_scale, dropped)
        gt = {k: state[k] for k in GROUND_TRUTH_FIELDS.get(topic, ())}
        rows.append({
            "record_id": state["scenario_id"], "topic_code": topic,
            "product": TOPIC_PRODUCTS[topic], "scenario_state": state,
            "ground_truth": {"status": "KNOWN" if gt else "UNKNOWN",
                             "value": gt if gt else None,
                             "source": "independent_deterministic_scenario_state"},
            "baseline_signals": _measure_baseline(topic, state, rng, noise_scale),
            "baseline_valid": rng.random() >= dropout_rate,
            "signals": signals,
        })
    payload = json.dumps(rows, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return {
        "schema_version": "pui89.section1.candidate_sensor_experiment.v1",
        "generator_version": VERSION, "topic_code": topic,
        "product": TOPIC_PRODUCTS[topic], "sample_count": samples, "seed": seed,
        "noise_scale": noise_scale, "dropout_rate": dropout_rate,
        "candidate_modalities": list(TOPIC_CANDIDATES[topic]),
        "channel_units": {m: UNITS[m] for m in TOPIC_CANDIDATES[topic]},
        "records": rows, "sha256": hashlib.sha256(payload.encode("utf-8")).hexdigest(),
        "evidence_status": "PROCEDURAL_SYNTHETIC_PROXY_NOT_PHYSICALLY_VALIDATED",
        "calibration": "NOT_PERFORMED", "hardware_test": "NOT_PERFORMED",
        "model_training": "NOT_PERFORMED", "training_authorized": False,
        "human_annotation": False, "manual_label_correction": False,
        "ai_pseudo_labels": False,
        "ai_predictions_are_ground_truth": False,
        "unsupported_ground_truth": "UNKNOWN",
    }

def run_portfolio_experiments(samples: int = 100, seed: int = 8901,
                              noise_scale: float = 1.0,
                              dropout_rate: float = 0.0,
                              max_workers: int = 12) -> dict[str, Any]:
    """Run all 12 topic experiments; each topic receives a deterministic seed."""
    if not isinstance(max_workers, int) or isinstance(max_workers, bool) or max_workers < 1:
        raise ValueError("max_workers must be a positive integer")
    topic_seeds = {
        topic: seed + offset * 1009
        for offset, topic in enumerate(TOPIC_PRODUCTS)
    }
    def _run(item: tuple[str, int]) -> tuple[str, dict[str, Any]]:
        topic, topic_seed = item
        return topic, generate_topic_experiment(
            topic, samples, topic_seed, noise_scale, dropout_rate)
    with ThreadPoolExecutor(max_workers=min(max_workers, len(topic_seeds))) as pool:
        topics = dict(pool.map(_run, topic_seeds.items()))
    products = {}
    for product in dict.fromkeys(TOPIC_PRODUCTS.values()):
        owned = [t for t, owner in TOPIC_PRODUCTS.items() if owner == product]
        products[product] = {
            "topics": owned, "sample_count_per_topic": samples,
            "status": "PROCEDURAL_SYNTHETIC_PROXY_NOT_PHYSICALLY_VALIDATED",
            "candidate_modalities": sorted({m for t in owned for m in TOPIC_CANDIDATES[t]}),
        }
    return {
        "schema_version": "pui89.section1.six_product_sensor_intake.v1",
        "products": products, "topics": topics,
        "topic_count": len(topics), "product_count": len(products),
        "workstream_count": len(topics),
        "matrix_cell_count": len(topics) * len(products),
        "coverage": {
            "products": len(products), "topics": len(topics),
            "matrix_cells": len(products) * len(topics),
            "canonical_topic_assignments": len(topics),
            "topics_per_product": 2,
            "baseline_only_topics": [t for t in TOPIC_PRODUCTS if not TOPIC_CANDIDATES[t]],
            "deferred_modalities": ["RFID_NFC", "THZ", "GPR"],
        },
        "product_topic_matrix": {
            product: {topic: ("OWNER" if TOPIC_PRODUCTS[topic] == product else "NOT_ASSIGNED")
                      for topic in TOPIC_PRODUCTS}
            for product in products
        },
        "decision": "NO_SENSOR_ADOPTION_AUTHORIZED",
        "evidence_boundary": "Idealized procedural proxies only; no physical propagation, calibration, training, or product validation.",
    }

def audit_experiment_portfolio(result: dict[str, Any]) -> dict[str, Any]:
    errors = []
    topics = result.get("topics", {})
    products = result.get("products", {})
    if set(topics) != set(TOPIC_PRODUCTS):
        errors.append("canonical_topic_set_mismatch")
    expected_products = set(TOPIC_PRODUCTS.values())
    if set(products) != expected_products:
        errors.append("six_product_set_mismatch")
    if len(topics) != 12:
        errors.append("twelve_topic_coverage_mismatch")
    if result.get("matrix_cell_count") != 72:
        errors.append("six_by_twelve_matrix_cell_count_mismatch")
    if result.get("workstream_count") != 12:
        errors.append("canonical_topic_assignment_count_mismatch")
    coverage = result.get("coverage", {})
    if (coverage.get("products") != 6 or coverage.get("topics") != 12
            or coverage.get("matrix_cells") != 72
            or coverage.get("canonical_topic_assignments") != 12
            or coverage.get("topics_per_product") != 2):
        errors.append("coverage_metadata_mismatch")
    if coverage.get("baseline_only_topics") != ["C01", "N02", "M02"]:
        errors.append("baseline_only_topic_scope_mismatch")
    for product in expected_products:
        owned = [t for t, owner in TOPIC_PRODUCTS.items() if owner == product]
        if len(owned) != 2 or products.get(product, {}).get("topics") != owned:
            errors.append(f"{product}:topic_ownership_coverage_mismatch")
        expected_candidates = sorted({m for t in owned for m in TOPIC_CANDIDATES[t]})
        if products.get(product, {}).get("candidate_modalities") != expected_candidates:
            errors.append(f"{product}:candidate_summary_mismatch")
    matrix = result.get("product_topic_matrix", {})
    if set(matrix) != expected_products or any(set(row) != set(TOPIC_PRODUCTS) for row in matrix.values()):
        errors.append("product_topic_matrix_shape_mismatch")
    else:
        for product in expected_products:
            for topic, owner in TOPIC_PRODUCTS.items():
                expected_cell = "OWNER" if owner == product else "NOT_ASSIGNED"
                if matrix[product].get(topic) != expected_cell:
                    errors.append(f"{product}:{topic}:matrix_owner_cell_mismatch")
    for topic, exp in topics.items():
        if topic not in TOPIC_PRODUCTS:
            errors.append(f"{topic}:unknown_topic")
            continue
        if exp.get("product") != TOPIC_PRODUCTS.get(topic):
            errors.append(f"{topic}:product_owner_mismatch")
        if exp.get("training_authorized") is not False:
            errors.append(f"{topic}:training_must_remain_unauthorized")
        if (exp.get("ai_pseudo_labels") is not False or exp.get("human_annotation") is not False
                or exp.get("manual_label_correction") is not False
                or exp.get("ai_predictions_are_ground_truth") is not False):
            errors.append(f"{topic}:label_policy_violation")
        if exp.get("candidate_modalities") != list(TOPIC_CANDIDATES[topic]):
            errors.append(f"{topic}:candidate_manifest_mismatch")
        if exp.get("channel_units") != {m: UNITS[m] for m in TOPIC_CANDIDATES[topic]}:
            errors.append(f"{topic}:candidate_unit_manifest_mismatch")
        if exp.get("evidence_status") != "PROCEDURAL_SYNTHETIC_PROXY_NOT_PHYSICALLY_VALIDATED":
            errors.append(f"{topic}:evidence_overclaim")
        if len(exp.get("records", [])) != exp.get("sample_count"):
            errors.append(f"{topic}:sample_count_mismatch")
        payload = json.dumps(exp.get("records", []), sort_keys=True, separators=(",", ":"), allow_nan=False)
        if hashlib.sha256(payload.encode("utf-8")).hexdigest() != exp.get("sha256"):
            errors.append(f"{topic}:sha256_integrity_mismatch")
        for row in exp.get("records", []):
            if not isinstance(row, dict):
                errors.append(f"{topic}:record_not_object")
                continue
            scenario = row.get("scenario_state")
            if not isinstance(scenario, dict):
                errors.append(f"{topic}:scenario_state_missing_or_invalid")
                scenario = {}
            if row.get("topic_code") != topic or row.get("product") != TOPIC_PRODUCTS[topic]:
                errors.append(f"{topic}:record_topic_or_product_mismatch")
            if row.get("record_id") != scenario.get("scenario_id"):
                errors.append(f"{topic}:record_id_scenario_id_mismatch")
            gt = row.get("ground_truth", {})
            if not isinstance(gt, dict):
                errors.append(f"{topic}:ground_truth_not_object")
                gt = {}
            gt_value = gt.get("value")
            if gt.get("source") != "independent_deterministic_scenario_state":
                errors.append(f"{topic}:ground_truth_not_independent")
            if gt.get("status") != "KNOWN" or not isinstance(gt_value, dict) or set(gt_value) != set(GROUND_TRUTH_FIELDS[topic]):
                errors.append(f"{topic}:ground_truth_fields_or_status_mismatch")
            else:
                for field in GROUND_TRUTH_FIELDS[topic]:
                    if field not in scenario or gt_value[field] != scenario[field]:
                        errors.append(f"{topic}:ground_truth_scenario_state_mismatch:{field}")
            baseline = row.get("baseline_signals", {})
            if not isinstance(baseline, dict) or set(baseline) != set(SENSOR_CHANNELS[topic]):
                errors.append(f"{topic}:baseline_channel_coverage_mismatch")
                baseline = baseline if isinstance(baseline, dict) else {}
            if not isinstance(row.get("baseline_valid"), bool):
                errors.append(f"{topic}:baseline_valid_flag_missing")
            for channel, unit in SENSOR_CHANNELS[topic].items():
                value = baseline.get(channel)
                if unit == "boolean" and not isinstance(value, bool):
                    errors.append(f"{topic}:{channel}:expected_boolean")
                elif unit != "boolean" and (not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value)):
                    errors.append(f"{topic}:{channel}:expected_finite_numeric")
            signals = row.get("signals", {})
            if not isinstance(signals, dict) or set(signals) != set(TOPIC_CANDIDATES[topic]):
                errors.append(f"{topic}:candidate_signal_set_mismatch")
                signals = signals if isinstance(signals, dict) else {}
            for modality, channels in signals.items():
                if modality not in UNITS or not isinstance(channels, dict):
                    errors.append(f"{topic}:{modality}:invalid_modality_record")
                    continue
                if set(channels) != set(UNITS[modality]):
                    errors.append(f"{topic}:{modality}:channel_schema_mismatch")
                if not isinstance(channels.get("valid"), bool):
                    errors.append(f"{topic}:{modality}:valid_flag_missing")
                for channel, unit in UNITS[modality].items():
                    if channel == "valid":
                        continue
                    value = channels.get(channel)
                    if unit == "boolean" and not isinstance(value, bool):
                        errors.append(f"{topic}:{modality}:{channel}:expected_boolean")
                    elif unit != "boolean" and (not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value)):
                        errors.append(f"{topic}:{modality}:{channel}:expected_finite_numeric")
    return {"status": "PASS" if not errors else "FAIL",
            "products_checked": len(products), "topics_checked": len(topics),
            "matrix_cells_checked": sum(len(row) for row in matrix.values()),
            "canonical_topic_assignments_checked": len(topics),
            "records_checked": sum(len(x.get("records", [])) for x in topics.values()),
            "errors": errors,
            "scope": "Schema, deterministic GT provenance, candidate coverage and policy checks only."}


def analyze_experiment_portfolio(result: dict[str, Any]) -> dict[str, Any]:
    """Apply transparent fixed rules and report proxy-level metrics only.

    This is not a trained classifier or sensor benchmark. Rules are deliberately
    simple and must not be interpreted as calibrated detection thresholds.
    """
    analyses = {}
    for topic, exp in result.get("topics", {}).items():
        modality_rows = {}
        for modality in TOPIC_CANDIDATES.get(topic, ()):
            rows = [r for r in exp.get("records", [])
                    if r.get("signals", {}).get(modality, {}).get("valid") is True]
            if not rows:
                modality_rows[modality] = {
                    "valid_count": 0, "coverage": 0.0,
                    "status": "NO_VALID_SENSOR_SAMPLES",
                }
                continue
            pairs = []
            absolute_errors = []
            for row in rows:
                gt = row.get("ground_truth", {}).get("value") or {}
                signal = row.get("signals", {}).get(modality, {})
                actual = predicted = None
                if topic == "H01" and modality == "WIFI_CSI":
                    actual = bool(gt.get("occupancy_present"))
                    predicted = signal.get("amplitude_var", 0) >= 0.45
                elif topic == "H02" and modality == "CAPACITIVE":
                    actual = bool(gt.get("water_present"))
                    predicted = signal.get("delta_pf", 0) >= 9.0
                elif topic == "H02" and modality == "MICROWAVE_DIELECTRIC":
                    actual = bool(gt.get("water_present"))
                    predicted = signal.get("permittivity_proxy", 0) >= 4.0
                elif topic == "S02" and modality == "INDUCTIVE_EDDY_CURRENT":
                    actual = bool(gt.get("component_fault"))
                    predicted = signal.get("impedance_delta", 0) >= 0.25
                elif topic in ("C02", "S01", "V01", "V02", "M01", "H01", "N01") and modality in ("FMCW_MMWAVE_RADAR", "UWB", "BLE_CHANNEL_SOUNDING"):
                    field = {
                        "C02": "target_range_m", "S01": "obstacle_range_m",
                        "V01": "obstacle_range_m", "V02": "hazard_range_m",
                        "M01": "water_surface_range_m", "H01": "anchor_range_m",
                        "N01": "luggage_anchor_range_m",
                    }[topic]
                    actual = gt.get(field)
                    predicted = signal.get("range_m")
                if isinstance(actual, bool) and isinstance(predicted, bool):
                    pairs.append((actual, predicted))
                elif isinstance(actual, (int, float)) and isinstance(predicted, (int, float)):
                    absolute_errors.append(abs(float(actual) - float(predicted)))
            item = {
                "valid_count": len(rows),
                "coverage": len(rows) / max(1, exp.get("sample_count", 0)),
                "status": "PROXY_RULE_EVALUATED" if pairs or absolute_errors else "AVAILABILITY_ONLY",
                "method": "fixed_threshold_rule" if pairs else ("absolute_error" if absolute_errors else "none"),
                "interpretation": "Synthetic proxy diagnostic only; thresholds are not calibrated.",
            }
            if pairs:
                tp = sum(a and p for a, p in pairs)
                tn = sum((not a) and (not p) for a, p in pairs)
                fp = sum((not a) and p for a, p in pairs)
                fn = sum(a and (not p) for a, p in pairs)
                precision = tp / (tp + fp) if tp + fp else 0.0
                recall = tp / (tp + fn) if tp + fn else 0.0
                specificity = tn / (tn + fp) if tn + fp else 0.0
                f1 = (2 * precision * recall / (precision + recall)
                      if precision + recall else 0.0)
                item.update({
                    "evaluated_count": len(pairs),
                    "positive_support": tp + fn,
                    "negative_support": tn + fp,
                    "true_positive_count": tp,
                    "true_negative_count": tn,
                    "accuracy": (tp + tn) / len(pairs),
                    "balanced_accuracy": (recall + specificity) / 2,
                    "precision": precision,
                    "recall": recall,
                    "specificity": specificity,
                    "f1_score": f1,
                    "false_negative_rate": fn / (fn + tp) if fn + tp else 0.0,
                    "false_positive_rate": fp / (fp + tn) if fp + tn else 0.0,
                    "false_positive_count": fp, "false_negative_count": fn,
                    "confusion_matrix": {"tp": tp, "tn": tn, "fp": fp, "fn": fn},
                })
            if absolute_errors:
                item.update({
                    "evaluated_count": len(absolute_errors),
                    "mae": sum(absolute_errors) / len(absolute_errors),
                    "max_absolute_error": max(absolute_errors),
                    "error_unit": "metre",
                })
            modality_rows[modality] = item
        analyses[topic] = {
            "product": TOPIC_PRODUCTS.get(topic),
            "candidate_modalities": modality_rows,
            "baseline_signal_coverage": {
                "channels": list(SENSOR_CHANNELS[topic]),
                "valid_records": sum(1 for r in exp.get("records", []) if r.get("baseline_valid")),
                "total_records": exp.get("sample_count", 0),
            },
            "status": "BASELINE_AND_CANDIDATE_SYNTHETIC_PROXY_ANALYSIS_ONLY",
        }
    return {
        "schema_version": "pui89.section1.sensor_proxy_analysis.v1",
        "topic_count": len(analyses),
        "product_count": len(result.get("products", {})),
        "coverage": result.get("coverage", {}),
        "analysis": analyses,
        "decision": "NO_SENSOR_ADOPTION_AUTHORIZED",
        "limitations": [
            "Fixed rules are not trained models; they are not calibrated and do not establish calibrated detection thresholds.",
            "Idealized signals are not physical propagation or transducer models.",
            "Metrics do not establish real-world accuracy, safety, range or product readiness.",
            "Ablation, OOD, interference, multipath and hardware validation remain pending.",
        ],
    }
