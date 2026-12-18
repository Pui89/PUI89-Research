"""Deterministic synthetic H02 scenario generator (simulation only).

Ground truth is generated from explicit scenario parameters, never AI predictions
or human annotations. These records are not physical sensor measurements.
"""
from __future__ import annotations

import hashlib
import json
import random
from typing import Any

SCENARIOS = {
    "nominal_no_hazard": {
        "hazard": False, "smoke": 0.02, "temperature_c": 22.0,
        "audio_alarm": 0.0, "camera_visibility": 1.0, "common_cause": None,
    },
    "fire_supported": {
        "hazard": True, "smoke": 0.92, "temperature_c": 68.0,
        "audio_alarm": 0.88, "camera_visibility": 1.0, "common_cause": None,
    },
    "smoke_sensor_failed": {
        "hazard": True, "smoke": None, "temperature_c": 64.0,
        "audio_alarm": 0.82, "camera_visibility": 1.0, "common_cause": None,
    },
    "shared_power_failure": {
        "hazard": True, "smoke": None, "temperature_c": None,
        "audio_alarm": None, "camera_visibility": 0.0, "common_cause": "power",
    },
    "camera_occluded": {
        "hazard": True, "smoke": 0.86, "temperature_c": 61.0,
        "audio_alarm": 0.80, "camera_visibility": 0.0, "common_cause": None,
    },
    "stale_sensor_cluster": {
        "hazard": False, "smoke": 0.02, "temperature_c": 22.0,
        "audio_alarm": 0.0, "camera_visibility": 1.0, "common_cause": "clock",
    },
}


def generate_scenarios(*, seed: int = 89, repeats: int = 1) -> list[dict[str, Any]]:
    """Generate reproducible scenario records with explicit synthetic ground truth."""
    if repeats < 1:
        raise ValueError("repeats must be >= 1")
    rng = random.Random(seed)
    records: list[dict[str, Any]] = []
    for scenario_name, template in SCENARIOS.items():
        for repeat in range(repeats):
            timestamp = float(1_000 + repeat * 10)
            sensors: dict[str, dict[str, Any] | None] = {}
            for sensor_id, field in (
                ("smoke", "smoke"), ("temperature", "temperature_c"),
                ("microphone", "audio_alarm"),
            ):
                value = template[field]
                if value is None:
                    sensors[sensor_id] = None
                else:
                    # Small deterministic perturbation, preserving scenario semantics.
                    noise = rng.uniform(-0.005, 0.005)
                    sensors[sensor_id] = {
                        "value": round(float(value) + noise, 5),
                        "timestamp": timestamp,
                    }
            visibility = float(template["camera_visibility"])
            if template["common_cause"] == "clock":
                for sample in sensors.values():
                    if sample is not None:
                        sample["timestamp"] = timestamp - 100.0
            record = {
                "record_id": f"{scenario_name}-{repeat:04d}",
                "scenario": scenario_name,
                "timestamp": timestamp,
                "sensors": sensors,
                "camera": {
                    "visibility": visibility,
                    "timestamp": timestamp,
                    "synthetic": True,
                },
                "common_cause_fault": template["common_cause"],
                "ground_truth": {
                    "hazard_present": bool(template["hazard"]),
                    "source": "simulator_scenario_state",
                    "is_synthetic": True,
                },
                "provenance": {
                    "generator": "pui89_h02_simulator",
                    "seed": seed,
                    "human_annotation": False,
                    "pseudo_label": False,
                },
            }
            canonical = json.dumps(record, sort_keys=True, separators=(",", ":"))
            record["record_sha256"] = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
            records.append(record)
    return records
