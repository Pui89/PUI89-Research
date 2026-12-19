#!/usr/bin/env python3
"""Deterministic, assumption-driven AI NOMAD energy budget simulator.

All outputs are SIMULATED estimates, not measured battery/runtime claims.
Uses only the Python standard library.
"""
from __future__ import annotations
import argparse
import csv
import json
from pathlib import Path
from typing import Any

DEFAULT_CONFIG: dict[str, Any] = {
    "simulation_label": "SIMULATED_ASSUMPTIONS_NOT_MEASUREMENTS",
    "battery": {"nominal_capacity_wh": 60.0, "usable_fraction": 0.80,
                "conversion_efficiency": 0.90, "design_margin": 1.20,
                "target_autonomy_days": 2.0},
    "loads_w": {"controller": 0.03, "indicator": 0.01,
                "sensor_standby": 0.002, "sensor_monitor": 0.025,
                "sensor_event": 0.05, "ai_standby": 0.0,
                "ai_monitor": 0.0, "ai_event": 0.80, "fan": 2.50},
    "daily_schedule": [
        {"name": "storage_or_idle", "duration_h": 8.0, "mode": "standby",
         "events": 0, "event_duration_min": 0, "fan_minutes": 0},
        {"name": "normal_travel", "duration_h": 12.0, "mode": "monitor",
         "events": 0, "event_duration_min": 0, "fan_minutes": 0},
        {"name": "handling_events", "duration_h": 3.0, "mode": "monitor",
         "events": 6, "event_duration_min": 2.0, "fan_minutes": 0},
        {"name": "thermal_response", "duration_h": 1.0, "mode": "monitor",
         "events": 0, "event_duration_min": 0, "fan_minutes": 10},
    ],
}


def _nonnegative(value: float, name: str, allow_zero: bool = False) -> float:
    value = float(value)
    if value < 0 or (value == 0 and not allow_zero):
        qualifier = "non-negative" if allow_zero else "positive"
        raise ValueError(f"{name} must be {qualifier}")
    return value


def validate_config(cfg: dict[str, Any]) -> None:
    battery, loads, schedule = cfg["battery"], cfg["loads_w"], cfg["daily_schedule"]
    for key in ("nominal_capacity_wh", "usable_fraction", "conversion_efficiency",
                "design_margin", "target_autonomy_days"):
        _nonnegative(battery[key], f"battery.{key}")
    if battery["usable_fraction"] > 1 or battery["conversion_efficiency"] > 1:
        raise ValueError("usable_fraction and conversion_efficiency must be <= 1")
    required_loads = ("controller", "indicator", "sensor_standby", "sensor_monitor",
                      "sensor_event", "ai_standby", "ai_monitor", "ai_event", "fan")
    for key in required_loads:
        _nonnegative(loads[key], f"loads_w.{key}", allow_zero=True)
    if not schedule:
        raise ValueError("daily_schedule must contain at least one segment")
    for seg in schedule:
        duration = _nonnegative(seg["duration_h"], f"{seg['name']}.duration_h")
        events = _nonnegative(seg.get("events", 0), f"{seg['name']}.events", True)
        event_min = _nonnegative(seg.get("event_duration_min", 0), f"{seg['name']}.event_duration_min", True)
        fan_min = _nonnegative(seg.get("fan_minutes", 0), f"{seg['name']}.fan_minutes", True)
        if events * event_min > duration * 60 + 1e-9:
            raise ValueError(f"event time exceeds segment duration in {seg['name']}")
        if fan_min > duration * 60 + 1e-9:
            raise ValueError(f"fan time exceeds segment duration in {seg['name']}")
        if seg["mode"] not in ("standby", "monitor"):
            raise ValueError(f"unsupported mode in {seg['name']}: {seg['mode']}")


def simulate_policy(cfg: dict[str, Any], policy: str) -> dict[str, Any]:
    if policy not in ("always_on_baseline", "adaptive_event_driven"):
        raise ValueError(f"unknown policy: {policy}")
    validate_config(cfg)
    loads = cfg["loads_w"]
    totals = {"controller": 0.0, "indicator": 0.0, "sensors": 0.0, "ai": 0.0, "fan": 0.0}
    total_hours = 0.0
    for seg in cfg["daily_schedule"]:
        hours = float(seg["duration_h"])
        total_hours += hours
        event_hours = float(seg.get("events", 0)) * float(seg.get("event_duration_min", 0)) / 60.0
        fan_hours = float(seg.get("fan_minutes", 0)) / 60.0
        totals["controller"] += loads["controller"] * hours
        totals["indicator"] += loads["indicator"] * hours
        if policy == "always_on_baseline":
            totals["sensors"] += loads["sensor_monitor"] * hours
            totals["ai"] += loads["ai_event"] * hours
        else:
            base_sensor = loads[f"sensor_{seg['mode']}"]
            base_ai = loads[f"ai_{seg['mode']}"]
            totals["sensors"] += base_sensor * (hours - event_hours) + loads["sensor_event"] * event_hours
            totals["ai"] += base_ai * (hours - event_hours) + loads["ai_event"] * event_hours
        totals["fan"] += loads["fan"] * fan_hours
    daily_wh = sum(totals.values())
    battery = cfg["battery"]
    usable_wh = battery["nominal_capacity_wh"] * battery["usable_fraction"] * battery["conversion_efficiency"]
    autonomy = usable_wh / daily_wh if daily_wh > 0 else None
    required_wh = (daily_wh * battery["target_autonomy_days"] * battery["design_margin"] /
                   (battery["usable_fraction"] * battery["conversion_efficiency"]))
    return {
        "policy": policy,
        "simulation_label": cfg.get("simulation_label", "SIMULATED"),
        "profile_hours_per_day": round(total_hours, 6),
        "component_energy_wh_per_day": {key: round(value, 6) for key, value in totals.items()},
        "total_energy_wh_per_day": round(daily_wh, 6),
        "assumed_pack_nominal_wh": battery["nominal_capacity_wh"],
        "assumed_usable_energy_wh": round(usable_wh, 6),
        "estimated_autonomy_days": round(autonomy, 6) if autonomy is not None else None,
        "target_autonomy_days": battery["target_autonomy_days"],
        "design_margin": battery["design_margin"],
        "estimated_required_nominal_pack_wh": round(required_wh, 6),
        "not_a_measured_runtime_or_battery_selection": True,
    }


def run_simulation(cfg: dict[str, Any]) -> dict[str, Any]:
    validate_config(cfg)
    baseline = simulate_policy(cfg, "always_on_baseline")
    adaptive = simulate_policy(cfg, "adaptive_event_driven")
    base_wh, adaptive_wh = baseline["total_energy_wh_per_day"], adaptive["total_energy_wh_per_day"]
    saving = (1.0 - adaptive_wh / base_wh) * 100.0 if base_wh else 0.0
    return {
        "notice": "SIMULATED ONLY: load values and schedules are assumptions; no physical measurements or runtime claims.",
        "baseline": baseline, "adaptive": adaptive,
        "estimated_energy_reduction_percent": round(saving, 4),
        "assumptions": cfg,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, help="JSON config; defaults are illustrative assumptions")
    parser.add_argument("--output", type=Path, default=Path("energy_budget_results.json"))
    args = parser.parse_args()
    config = json.loads(args.config.read_text(encoding="utf-8")) if args.config else DEFAULT_CONFIG
    result = run_simulation(config)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    csv_path = args.output.with_suffix(".csv")
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["policy", "component", "energy_wh_per_day", "evidence_status"])
        for key in ("baseline", "adaptive"):
            for component, wh in result[key]["component_energy_wh_per_day"].items():
                writer.writerow([result[key]["policy"], component, wh, "SIMULATED_ASSUMPTION"])
            writer.writerow([result[key]["policy"], "TOTAL", result[key]["total_energy_wh_per_day"], "SIMULATED_ASSUMPTION"])
    print(json.dumps({
        "json_output": str(args.output), "csv_output": str(csv_path),
        "baseline_wh_day": result["baseline"]["total_energy_wh_per_day"],
        "adaptive_wh_day": result["adaptive"]["total_energy_wh_per_day"],
        "estimated_reduction_percent": result["estimated_energy_reduction_percent"],
        "status": "SIMULATED_ONLY_NOT_MEASURED",
    }, indent=2))


if __name__ == "__main__":
    main()
