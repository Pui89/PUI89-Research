"""Simulator-neutral scenario contract for PUI89 robotics research.

This module does not import or run a physics simulator. It creates explicit,
deterministic synthetic scenario metadata and transparent rule labels only.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

CONTRACT_VERSION = "0.1"
ALLOWED_LABEL_SOURCES = {
    "synthetic_physics_parameters",
    "simulator_state",
    "direct_sensor_measurement",
    "deterministic_rule",
    "traceable_metadata",
}


def validate_scenario(scenario: dict[str, Any]) -> list[str]:
    """Return validation errors; an empty list means the record is structurally valid."""
    errors: list[str] = []
    required = ("scenario_id", "robot_profile", "terrain_family", "seed",
                "slope_deg", "friction_coefficient", "roughness", "obstacle_coverage",
                "sensor_dropout_fraction")
    for key in required:
        if key not in scenario:
            errors.append(f"missing:{key}")
    if errors:
        return errors
    if not isinstance(scenario["scenario_id"], str) or not scenario["scenario_id"].strip():
        errors.append("invalid:scenario_id")
    if not isinstance(scenario["seed"], int) or scenario["seed"] < 0:
        errors.append("invalid:seed")
    bounds = {
        "slope_deg": (0.0, 90.0),
        "friction_coefficient": (0.0, 3.0),
        "roughness": (0.0, 1.0),
        "obstacle_coverage": (0.0, 1.0),
        "sensor_dropout_fraction": (0.0, 1.0),
    }
    for key, (low, high) in bounds.items():
        value = scenario[key]
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not low <= value <= high:
            errors.append(f"out_of_range:{key}")
    if scenario.get("label_source") not in (None, *ALLOWED_LABEL_SOURCES):
        errors.append("invalid:label_source")
    if "label" in scenario and scenario.get("label_source") not in ALLOWED_LABEL_SOURCES:
        errors.append("label_requires_permitted_provenance")
    return errors


def derive_synthetic_rule_label(scenario: dict[str, Any]) -> str:
    """Derive a synthetic rule label, not a physical safety or traversability claim."""
    errors = validate_scenario(scenario)
    if errors:
        raise ValueError("invalid scenario: " + ",".join(errors))
    if scenario["sensor_dropout_fraction"] >= 0.75:
        return "unknown"
    slope = float(scenario["slope_deg"])
    friction = float(scenario["friction_coefficient"])
    roughness = float(scenario["roughness"])
    obstacles = float(scenario["obstacle_coverage"])
    if slope > 35.0 or friction < 0.25 or obstacles > 0.65 or roughness > 0.9:
        return "synthetic_high_risk"
    if slope > 20.0 or friction < 0.45 or obstacles > 0.30 or roughness > 0.65:
        return "synthetic_conditional"
    return "synthetic_lower_risk"


def build_default_scenarios() -> list[dict[str, Any]]:
    """Small deterministic scenario set for contract tests and pipeline bring-up."""
    raw = [
        ("flat_dry", 3.0, 0.9, 0.1, 0.0, 0.0),
        ("rocky_slope", 28.0, 0.42, 0.72, 0.22, 0.0),
        ("steep_low_grip", 42.0, 0.18, 0.8, 0.4, 0.0),
        ("sensor_degraded", 12.0, 0.65, 0.35, 0.1, 0.85),
    ]
    records = []
    for seed, (name, slope, friction, roughness, obstacles, dropout) in enumerate(raw, start=8901):
        record = {
            "contract_version": CONTRACT_VERSION,
            "scenario_id": f"sentinel-{name}",
            "robot_profile": "quadruped_placeholder",
            "terrain_family": name,
            "seed": seed,
            "slope_deg": slope,
            "friction_coefficient": friction,
            "roughness": roughness,
            "obstacle_coverage": obstacles,
            "sensor_dropout_fraction": dropout,
            "label_source": "synthetic_physics_parameters",
        }
        record["label"] = derive_synthetic_rule_label(record)
        records.append(record)
    return records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="JSONL output path")
    args = parser.parse_args()
    records = build_default_scenarios()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, sort_keys=True) + "\n")
    print(f"wrote {len(records)} synthetic scenario records to {args.output}")
    print("NOTICE: no simulator was run; labels are deterministic synthetic rules.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
