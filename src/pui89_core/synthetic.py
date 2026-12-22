"""Deterministic synthetic scenario generation with rule-derived labels."""
from __future__ import annotations
import hashlib, json, random
from datetime import datetime, timezone
from typing import Any
from .topics import get_topic

SCHEMA_VERSION = "1.0"
GENERATOR_VERSION = "0.1.0"

def _label(code: str, x: dict[str, Any]) -> tuple[str, str]:
    if code == "C01":
        score = x["appearance_score"]
        return ("group_1" if score < .25 else "group_2" if score < .5 else "group_3" if score < .75 else "group_4", "synthetic appearance_score thresholds; not biological maturity")
    if code == "C02": return ("valid" if x["reprojection_error_px"] <= 2.0 and x["visible_views"] >= 2 else "invalid", "synthetic camera geometry thresholds")
    if code == "S01": return ("traversable" if x["slope_deg"] <= 25 and x["roughness"] <= .55 and x["clearance_m"] >= .18 else "not_traversable", "synthetic terrain geometry and declared robot limits")
    if code == "S02": return ("anomaly" if x["vibration_rms"] > .8 or x["peak_ratio"] > 4 else "nominal", "synthetic signal thresholds")
    if code == "H01": return ("mask_or_pause" if x["sensitive_region_visible"] else "process_minimally", "synthetic privacy-state rule")
    if code == "H02": return ("elevated" if x["water_leak"] or x["smoke_level"] > .2 or x["temperature_c"] > 55 else "normal", "synthetic sensor threshold rule")
    if code == "N01": return ("unsafe" if x["collision_distance_m"] < .5 or x["tilt_deg"] > 30 else "safe", "synthetic trajectory clearance and tilt rule")
    if code == "N02": return ("review_event" if x["unattended"] and x["restricted_zone"] else "no_flag", "synthetic event-state rule")
    if code == "V01": return ("high_risk" if x["water_depth_mm"] > 500 or x["road_friction"] < .25 else "within_synthetic_limits", "synthetic water-depth and friction thresholds; not vehicle certification")
    if code == "V02": return ("inconsistent" if x["sensor_delta"] > .2 else "consistent", "synthetic normalized sensor disagreement threshold")
    if code == "M01": return ("assist" if x["grade_pct"] > 5 or x["battery_pct"] < 20 else "coast_or_cruise", "synthetic grade and battery policy")
    if code == "M02": return ("high_risk" if x["water_depth_mm"] > 200 or x["surface_mu"] < .3 else "within_synthetic_limits", "synthetic water and surface-friction thresholds; not real-world safety evidence")
    raise ValueError(code)

def _scenario(r: random.Random, code: str) -> dict[str, Any]:
    if code == "C01": return {"appearance_score": round(r.random(), 6)}
    if code == "C02": return {"reprojection_error_px": round(r.uniform(0, 5), 4), "visible_views": r.randint(0, 4)}
    if code == "S01": return {"slope_deg": round(r.uniform(0, 45), 3), "roughness": round(r.random(), 4), "clearance_m": round(r.uniform(0, .4), 3)}
    if code == "S02": return {"vibration_rms": round(r.uniform(0, 1.5), 4), "peak_ratio": round(r.uniform(0, 6), 4)}
    if code == "H01": return {"sensitive_region_visible": bool(r.getrandbits(1))}
    if code == "H02": return {"water_leak": bool(r.getrandbits(1)), "smoke_level": round(r.random() * .5, 4), "temperature_c": round(r.uniform(15, 75), 2)}
    if code == "N01": return {"collision_distance_m": round(r.uniform(.1, 2), 3), "tilt_deg": round(r.uniform(0, 45), 2)}
    if code == "N02": return {"unattended": bool(r.getrandbits(1)), "restricted_zone": bool(r.getrandbits(1))}
    if code == "V01": return {"water_depth_mm": round(r.uniform(0, 800), 1), "road_friction": round(r.uniform(.1, .9), 3)}
    if code == "V02": return {"sensor_delta": round(r.random() * .4, 5)}
    if code == "M01": return {"grade_pct": round(r.uniform(0, 12), 2), "battery_pct": round(r.uniform(0, 100), 1)}
    if code == "M02": return {"water_depth_mm": round(r.uniform(0, 350), 1), "surface_mu": round(r.uniform(.1, .9), 3)}
    raise ValueError(code)

def generate_records(topic_code: str, count: int = 100, seed: int = 89) -> list[dict[str, Any]]:
    if count < 1 or count > 100000: raise ValueError("count must be between 1 and 100000")
    topic = get_topic(topic_code); rng = random.Random(seed); records = []
    for i in range(count):
        inputs = _scenario(rng, topic.code); label, rule = _label(topic.code, inputs)
        records.append({"schema_version": SCHEMA_VERSION, "record_id": f"{topic.code}-{seed}-{i:06d}", "topic_code": topic.code, "product": topic.product, "sample_index": i, "seed": seed, "synthetic_only": True, "inputs": inputs, "ground_truth": {"value": label, "source_type": "deterministic_rule", "rule": rule, "status": "KNOWN"}})
    return records

def manifest(records: list[dict[str, Any]]) -> dict[str, Any]:
    payload = "".join(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n" for row in records)
    return {"manifest_version": "1.0", "generator_version": GENERATOR_VERSION, "topic_code": records[0]["topic_code"] if records else None, "record_count": len(records), "synthetic_only": True, "human_annotation": False, "pseudo_labels": False, "ground_truth_policy": "deterministic synthetic rules only; model predictions are never ground truth", "sha256_jsonl": hashlib.sha256(payload.encode("utf-8")).hexdigest(), "created_at_utc": datetime.now(timezone.utc).isoformat()}
