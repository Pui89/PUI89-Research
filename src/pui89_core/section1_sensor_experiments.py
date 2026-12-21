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

from .multimodal_synthetic import TOPIC_PRODUCTS

VERSION = "0.1.0"
TOPIC_CANDIDATES = {
    "C01": (),
    "C02": ("FMCW_MMWAVE_RADAR", "UWB"),
    "S01": ("FMCW_MMWAVE_RADAR",),
    "S02": ("INDUCTIVE_EDDY_CURRENT",),
    "H01": ("WIFI_CSI", "UWB", "BLE_CHANNEL_SOUNDING", "FMCW_MMWAVE_RADAR"),
    "H02": ("CAPACITIVE", "MICROWAVE_DIELECTRIC"),
    "N01": ("UWB", "RFID_NFC"),
    "N02": (),
    "V01": ("FMCW_MMWAVE_RADAR",),
    "V02": ("FMCW_MMWAVE_RADAR", "UWB"),
    "M01": ("FMCW_MMWAVE_RADAR",),
    "M02": ("INDUCTIVE_EDDY_CURRENT",),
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
    "C02": ("target_range_m", "target_visible"),
    "S01": ("obstacle_range_m", "obstacle_present"),
    "S02": ("component_fault", "fault_severity"),
    "H01": ("occupancy_present", "room_zone", "anchor_range_m"),
    "H02": ("water_present", "leak_location"),
    "N01": ("tagged_item_present", "tagged_item_zone", "tagged_item_range_m"),
    "V01": ("obstacle_range_m", "obstacle_present"),
    "V02": ("hazard_present", "hazard_time_s", "hazard_range_m"),
    "M01": ("water_surface_range_m", "road_plane_range_m", "water_depth_mm"),
    "M02": ("component_fault", "fault_severity"),
}
RISK_TOPICS = {"S01", "V01", "V02", "M01"}

def _clip(x: float, lo: float, hi: float) -> float:
    return min(hi, max(lo, x))

def _scenario(topic: str, index: int, rng: random.Random) -> dict[str, Any]:
    # Independent latent state; values are deliberately generic and synthetic.
    present = bool(index % 3 != 0)
    range_m = 1.0 + (index % 9) * 0.65
    fault = bool(index % 4 == 0)
    water_mm = (index % 6) * 35 if topic == "M01" else 0
    state = {
        "target_range_m": range_m, "target_visible": present,
        "obstacle_range_m": range_m, "obstacle_present": present,
        "component_fault": fault, "fault_severity": 0.8 if fault else 0.05,
        "occupancy_present": present, "room_zone": f"zone_{index % 3}",
        "water_present": present, "leak_location": f"sector_{index % 2}",
        "tagged_item_present": present, "tagged_item_zone": f"zone_{index % 3}",
        "hazard_present": present, "hazard_time_s": index * 0.1,\n        "hazard_range_m": 1.5 + (index % 7) * 0.55,
        "anchor_range_m": 1.0 + (index % 5) * 0.4,\n        "tagged_item_range_m": 0.5 + (index % 6) * 0.3,
        "water_surface_range_m": 1.2 + water_mm / 1000.0,
        "road_plane_range_m": 1.2, "water_depth_mm": water_mm,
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
            target = state["tagged_item_range_m"]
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

def generate_topic_experiment(topic: str, samples: int = 100, seed: int = 8901,
                              noise_scale: float = 1.0, dropout_rate: float = 0.0) -> dict[str, Any]:
    if topic not in TOPIC_PRODUCTS:
        raise ValueError(f"unknown topic: {topic}")
    if (samples < 1 or not math.isfinite(noise_scale) or noise_scale < 0\n            or not math.isfinite(dropout_rate) or not 0 <= dropout_rate <= 1):
        raise ValueError("samples >= 1, noise_scale >= 0 and dropout_rate in [0,1] required")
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
    }

def run_portfolio_experiments(samples: int = 100, seed: int = 8901,
                              noise_scale: float = 1.0,
                              dropout_rate: float = 0.0) -> dict[str, Any]:
    """Run all 12 topic experiments; each topic receives a deterministic seed."""
    topics = {}
    for offset, topic in enumerate(TOPIC_PRODUCTS):
        topics[topic] = generate_topic_experiment(
            topic, samples, seed + offset * 1009, noise_scale, dropout_rate)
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
        "workstream_count": len(topics) * len(products),
        "decision": "NO_SENSOR_ADOPTION_AUTHORIZED",
        "evidence_boundary": "Idealized procedural proxies only; no physical propagation, calibration, training, or product validation.",
    }

def audit_experiment_portfolio(result: dict[str, Any]) -> dict[str, Any]:
    errors = []
    topics = result.get("topics", {})
    products = result.get("products", {})
    if set(topics) != set(TOPIC_PRODUCTS):
        errors.append("canonical_topic_set_mismatch")
    if len(products) != 6:
        errors.append("six_product_set_mismatch")
    for topic, exp in topics.items():
        if exp.get("product") != TOPIC_PRODUCTS.get(topic):
            errors.append(f"{topic}:product_owner_mismatch")
        if exp.get("training_authorized") is not False:
            errors.append(f"{topic}:training_must_remain_unauthorized")
        if exp.get("ai_pseudo_labels") is not False or exp.get("human_annotation") is not False:
            errors.append(f"{topic}:label_policy_violation")
        if exp.get("evidence_status") != "PROCEDURAL_SYNTHETIC_PROXY_NOT_PHYSICALLY_VALIDATED":
            errors.append(f"{topic}:evidence_overclaim")
        if len(exp.get("records", [])) != exp.get("sample_count"):
            errors.append(f"{topic}:sample_count_mismatch")
        for row in exp.get("records", []):
            if row.get("ground_truth", {}).get("source") != "independent_deterministic_scenario_state":
                errors.append(f"{topic}:ground_truth_not_independent")
            if set(row.get("signals", {})) != set(TOPIC_CANDIDATES[topic]):
                errors.append(f"{topic}:candidate_signal_set_mismatch")
            for modality, channels in row.get("signals", {}).items():
                if set(channels) != set(UNITS[modality]):
                    errors.append(f"{topic}:{modality}:channel_schema_mismatch")
    return {"status": "PASS" if not errors else "FAIL",
            "products_checked": len(products), "topics_checked": len(topics),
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
                elif topic == "N01" and modality == "RFID_NFC":
                    actual = bool(gt.get("tagged_item_present"))
                    predicted = bool(signal.get("tag_detected"))
                elif topic in ("S02", "M02") and modality == "INDUCTIVE_EDDY_CURRENT":
                    actual = bool(gt.get("component_fault"))
                    predicted = signal.get("impedance_delta", 0) >= 0.25
                elif topic in ("C02", "S01", "V01", "V02", "M01", "H01", "N01") and modality in ("FMCW_MMWAVE_RADAR", "UWB", "BLE_CHANNEL_SOUNDING"):
                    field = {
                        "C02": "target_range_m", "S01": "obstacle_range_m",
                        "V01": "obstacle_range_m", "V02": "hazard_range_m",\n                        "M01": "water_surface_range_m", "H01": "anchor_range_m",\n                        "N01": "tagged_item_range_m",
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
                item.update({
                    "evaluated_count": len(pairs),
                    "accuracy": (tp + tn) / len(pairs),
                    "precision": tp / (tp + fp) if tp + fp else 0.0,
                    "recall": tp / (tp + fn) if tp + fn else 0.0,
                    "false_negative_rate": fn / (fn + tp) if fn + tp else 0.0,
                    "false_positive_count": fp, "false_negative_count": fn,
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
            "status": "SYNTHETIC_PROXY_ANALYSIS_ONLY",
        }
    return {
        "schema_version": "pui89.section1.sensor_proxy_analysis.v1",
        "topic_count": len(analyses),
        "analysis": analyses,
        "decision": "NO_SENSOR_ADOPTION_AUTHORIZED",
        "limitations": [
            "Fixed rules are not trained models or calibrated detection thresholds.",
            "Idealized signals are not physical propagation or transducer models.",
            "Metrics do not establish real-world accuracy, safety, range or product readiness.",
            "Ablation, OOD, interference, multipath and hardware validation remain pending.",
        ],
    }
