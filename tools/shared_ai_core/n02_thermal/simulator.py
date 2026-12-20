"""Deterministic lumped-parameter thermal simulator for AI NOMAD N02.

Synthetic research data only. This is not a validated thermal design or safety controller.
Ground truth is derived exclusively from simulator state and explicit fault injections.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Dict, List, Optional


FAULTS = ("NONE", "FAN_DEGRADATION", "AIRFLOW_BLOCKAGE", "THERMAL_CONTACT_DEGRADATION")
SENSOR_FAULTS = ("NONE", "BIAS", "DROPOUT", "STUCK")


@dataclass(frozen=True)
class ThermalParameters:
    compute_capacity_j_per_k: float = 120.0
    sink_capacity_j_per_k: float = 260.0
    enclosure_capacity_j_per_k: float = 900.0
    compute_sink_conductance_w_per_k: float = 2.4
    sink_enclosure_conductance_w_per_k: float = 1.1
    sink_ambient_conductance_w_per_k: float = 1.8
    enclosure_ambient_conductance_w_per_k: float = 0.7
    fan_degradation_factor: float = 0.45
    airflow_blockage_factor: float = 0.35
    contact_degradation_factor: float = 0.4


def workload_power(step: int, episode_steps: int) -> float:
    """Deterministic repeating workload profile in watts."""
    phase = (step % max(episode_steps, 1)) / max(episode_steps, 1)
    if phase < 0.25:
        return 5.0
    if phase < 0.70:
        return 18.0
    return 10.0


def simulate_episode(
    *,
    episode_id: str = "N02-SYN-0001",
    steps: int = 600,
    dt_seconds: float = 1.0,
    ambient_c: float = 25.0,
    fault: str = "NONE",
    fault_start_step: Optional[int] = None,
    sensor_fault: str = "NONE",
    sensor_fault_start_step: Optional[int] = None,
    sensor_bias_c: float = 8.0,
    params: ThermalParameters = ThermalParameters(),
) -> Dict[str, object]:
    """Simulate compute/sink/enclosure temperatures and deterministic labels."""
    if steps < 2 or dt_seconds <= 0:
        raise ValueError("steps must be >= 2 and dt_seconds must be > 0")
    if fault not in FAULTS or sensor_fault not in SENSOR_FAULTS:
        raise ValueError("unknown cooling or sensor fault")
    if fault != "NONE" and fault_start_step is None:
        raise ValueError("fault_start_step is required for an injected cooling fault")
    if sensor_fault != "NONE" and sensor_fault_start_step is None:
        raise ValueError("sensor_fault_start_step is required for an injected sensor fault")
    for value in asdict(params).values():
        if value <= 0:
            raise ValueError("thermal parameters must be positive")
    for start in (fault_start_step, sensor_fault_start_step):
        if start is not None and not 0 <= start < steps:
            raise ValueError("fault start step must be within the episode")

    tc = ts = te = ambient_c
    rows: List[Dict[str, object]] = []
    for step in range(steps):
        active_fault = fault != "NONE" and step >= int(fault_start_step)
        active_sensor_fault = sensor_fault != "NONE" and step >= int(sensor_fault_start_step)
        g_cs = params.compute_sink_conductance_w_per_k
        g_sa = params.sink_ambient_conductance_w_per_k
        if active_fault and fault == "THERMAL_CONTACT_DEGRADATION":
            g_cs *= params.contact_degradation_factor
        if active_fault and fault == "FAN_DEGRADATION":
            g_sa *= params.fan_degradation_factor
        elif active_fault and fault == "AIRFLOW_BLOCKAGE":
            g_sa *= params.airflow_blockage_factor

        power = workload_power(step, steps)
        d_tc = (power - g_cs * (tc - ts)) / params.compute_capacity_j_per_k
        d_ts = (
            g_cs * (tc - ts)
            - g_sa * (ts - ambient_c)
            - params.sink_enclosure_conductance_w_per_k * (ts - te)
        ) / params.sink_capacity_j_per_k
        d_te = (
            params.sink_enclosure_conductance_w_per_k * (ts - te)
            - params.enclosure_ambient_conductance_w_per_k * (te - ambient_c)
        ) / params.enclosure_capacity_j_per_k

        # Forward Euler integration; state values are the simulator ground truth.
        tc += dt_seconds * d_tc
        ts += dt_seconds * d_ts
        te += dt_seconds * d_te
        observed_tc: Optional[float] = tc
        if active_sensor_fault and sensor_fault == "BIAS":
            observed_tc = tc + sensor_bias_c
        elif active_sensor_fault and sensor_fault == "DROPOUT":
            observed_tc = None
        elif active_sensor_fault and sensor_fault == "STUCK":
            observed_tc = (
                rows[int(sensor_fault_start_step)]["observed_compute_c"]
                if step > int(sensor_fault_start_step) else tc
            )

        rows.append({
            "step": step,
            "time_seconds": step * dt_seconds,
            "ambient_c": ambient_c,
            "workload_power_w": power,
            "compute_temperature_gt_c": tc,
            "sink_temperature_gt_c": ts,
            "enclosure_temperature_gt_c": te,
            "observed_compute_c": observed_tc,
            "cooling_fault_gt": fault if active_fault else "NONE",
            "sensor_fault_gt": sensor_fault if active_sensor_fault else "NONE",
            "thermal_state_gt": "KNOWN",
        })

    return {
        "schema_version": 1,
        "episode_id": episode_id,
        "synthetic": True,
        "ground_truth_source": "deterministic_thermal_network_and_injected_fault_state",
        "parameters": asdict(params),
        "conditions": {
            "steps": steps, "dt_seconds": dt_seconds, "ambient_c": ambient_c,
            "cooling_fault": fault, "fault_start_step": fault_start_step,
            "sensor_fault": sensor_fault, "sensor_fault_start_step": sensor_fault_start_step,
        },
        "records": rows,
        "evidence_status": "SYNTHETIC_SIMULATION_NOT_PHYSICALLY_VALIDATED",
    }
