"""Conservative rule-based fan/load control baseline for N02.

Not a safety-rated controller. Values are normalized research commands only.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ControlDecision:
    fan_command: float
    workload_limit: float
    estimated_energy_cost: float
    reason: str
    evidence_status: str = "UNVALIDATED_HEURISTIC"


def energy_aware_control(
    *,
    predicted_compute_c: float,
    target_compute_c: float = 65.0,
    critical_compute_c: float = 80.0,
    fan_energy_weight: float = 0.35,
    previous_fan_command: float = 0.3,
) -> ControlDecision:
    """Choose fan effort and workload cap from predicted thermal margin.

    fan_command and workload_limit are normalized to [0, 1]. The heuristic
    prioritizes temperature margin, then penalizes unnecessary fan effort.
    """
    if critical_compute_c <= target_compute_c:
        raise ValueError("critical_compute_c must exceed target_compute_c")
    if not 0 <= fan_energy_weight <= 1:
        raise ValueError("fan_energy_weight must be in [0, 1]")
    if not 0 <= previous_fan_command <= 1:
        raise ValueError("previous_fan_command must be in [0, 1]")

    margin = critical_compute_c - predicted_compute_c
    span = critical_compute_c - target_compute_c
    if margin <= 0:
        fan, workload, reason = 1.0, 0.25, "critical_temperature_margin"
    elif predicted_compute_c >= target_compute_c:
        severity = min(1.0, (predicted_compute_c - target_compute_c) / span)
        fan = min(1.0, max(previous_fan_command, 0.55 + 0.45 * severity))
        workload = max(0.35, 1.0 - 0.65 * severity)
        reason = "above_target_temperature"
    else:
        headroom = min(1.0, (target_compute_c - predicted_compute_c) / span)
        fan = max(0.15, min(previous_fan_command, 0.45 - 0.25 * headroom))
        workload = min(1.0, 0.75 + 0.25 * headroom)
        reason = "thermal_headroom_available"

    # A simple transparent objective proxy, not measured electrical energy.
    energy_cost = fan_energy_weight * fan * fan + (1.0 - fan_energy_weight) * (1.0 - workload)
    return ControlDecision(
        fan_command=round(fan, 6),
        workload_limit=round(workload, 6),
        estimated_energy_cost=round(energy_cost, 6),
        reason=reason,
    )
