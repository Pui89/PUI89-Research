#!/usr/bin/env python3
"""One-at-a-time sensitivity analysis for the AI NOMAD energy simulator.

All scenarios are assumption perturbations, not measured uncertainty bounds.
Uses only the Python standard library and the existing energy_budget_simulator.
"""
from __future__ import annotations
import argparse
import copy
import csv
import json
from pathlib import Path
from typing import Any

from energy_budget_simulator import DEFAULT_CONFIG, simulate_policy, validate_config

MULTIPLIERS = (0.5, 1.0, 2.0)


def run_sensitivity(cfg: dict[str, Any]) -> dict[str, Any]:
    validate_config(cfg)
    cases = {
        "ai_event_power_w": lambda c, m: c["loads_w"].__setitem__("ai_event", c["loads_w"]["ai_event"] * m),
        "fan_power_w": lambda c, m: c["loads_w"].__setitem__("fan", c["loads_w"]["fan"] * m),
        "sensor_monitor_power_w": lambda c, m: c["loads_w"].__setitem__("sensor_monitor", c["loads_w"]["sensor_monitor"] * m),
        "handling_event_count": lambda c, m: [s.__setitem__("events", round(s.get("events", 0) * m)) for s in c["daily_schedule"]],
        "fan_operating_minutes": lambda c, m: [s.__setitem__("fan_minutes", s.get("fan_minutes", 0) * m) for s in c["daily_schedule"]],
    }
    rows = []
    for parameter, apply in cases.items():
        for multiplier in MULTIPLIERS:
            scenario = copy.deepcopy(cfg)
            apply(scenario, multiplier)
            validate_config(scenario)
            result = simulate_policy(scenario, "adaptive_event_driven")
            rows.append({
                "parameter": parameter,
                "multiplier": multiplier,
                "daily_energy_wh": result["total_energy_wh_per_day"],
                "estimated_autonomy_days": result["estimated_autonomy_days"],
                "estimated_required_nominal_pack_wh": result["estimated_required_nominal_pack_wh"],
                "evidence_status": "SIMULATED_ASSUMPTION_SENSITIVITY_NOT_MEASUREMENT",
            })
    return {
        "notice": "SIMULATED ONLY. These are one-at-a-time assumption perturbations, not confidence intervals, measured uncertainty bounds, or product runtime predictions.",
        "method": "one_at_a_time_sensitivity_sweep",
        "multipliers": list(MULTIPLIERS),
        "baseline_profile_is_1x_for_each_parameter": True,
        "rows": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, help="Optional JSON config; defaults to simulator assumptions")
    parser.add_argument("--output", type=Path, default=Path("energy_budget_sensitivity.json"))
    args = parser.parse_args()
    cfg = json.loads(args.config.read_text(encoding="utf-8")) if args.config else copy.deepcopy(DEFAULT_CONFIG)
    result = run_sensitivity(cfg)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    csv_path = args.output.with_suffix(".csv")
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(result["rows"][0]))
        writer.writeheader()
        writer.writerows(result["rows"])
    print(json.dumps({"json_output": str(args.output), "csv_output": str(csv_path),
                      "scenario_count": len(result["rows"]), "status": "SIMULATED_ONLY_NOT_MEASURED"}, indent=2))


if __name__ == "__main__":
    main()
