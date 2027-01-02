#!/usr/bin/env python3
"""Deterministic two-node thermal-network simulator for N02 protocol development.

Synthetic engineering model only. It is not fitted to hardware and does not
establish N02 novelty, product safety, or real-world detection performance.
"""
from __future__ import annotations
import argparse, csv, json
from dataclasses import dataclass
from pathlib import Path
import numpy as np

@dataclass(frozen=True)
class Params:
    c_hot_j_k: float = 180.0
    c_air_j_k: float = 420.0
    g_hot_ambient_w_k: float = 0.42
    g_hot_air_w_k: float = 1.15
    airflow_w_k: float = 1.8
    fan_power_w: float = 1.4
    dt_s: float = 1.0
    duration_s: int = 900
    max_temp_c: float = 75.0

@dataclass(frozen=True)
class Scenario:
    group_id: str
    seed: int
    fault: str
    ambient_c: float
    workload_w: float
    battery_heat_w: float
    fault_severity: float
    sensor_bias_c: float
    stale_after_s: int | None


def simulate(s: Scenario, p: Params = Params()) -> dict:
    """Integrate lumped hot-source/enclosure nodes using explicit Euler."""
    n = int(p.duration_s / p.dt_s) + 1
    t_hot = np.empty(n); t_air = np.empty(n)
    t_hot[0] = s.ambient_c; t_air[0] = s.ambient_c
    fan_eff = 1.0
    airflow_factor = 1.0
    if s.fault == "fan_degradation": fan_eff = max(0.15, 1.0 - s.fault_severity)
    elif s.fault == "airflow_blockage": airflow_factor = max(0.1, 1.0 - s.fault_severity)
    elif s.fault not in ("healthy", "sensor_bias", "stale_sensor"):
        raise ValueError(f"unknown fault: {s.fault}")
    rpm = 3200.0 * fan_eff
    fan_power = p.fan_power_w * (0.25 + 0.75 * fan_eff**3)
    for i in range(1, n):
        sec = i * p.dt_s
        phase = (sec % 180.0) / 180.0
        q_ai = s.workload_w * (0.65 + 0.35 * (1.0 if phase < 0.55 else 0.45))
        q_in = q_ai + s.battery_heat_w
        g_fa = p.airflow_w_k * fan_eff * airflow_factor
        flow_hot_air = p.g_hot_air_w_k * (t_hot[i-1] - t_air[i-1])
        flow_air_amb = g_fa * (t_air[i-1] - s.ambient_c)
        d_hot = (q_in - p.g_hot_ambient_w_k*(t_hot[i-1]-s.ambient_c) - flow_hot_air) / p.c_hot_j_k
        d_air = (flow_hot_air - flow_air_amb) / p.c_air_j_k
        t_hot[i] = t_hot[i-1] + p.dt_s*d_hot
        t_air[i] = t_air[i-1] + p.dt_s*d_air
    times = np.arange(n, dtype=float) * p.dt_s
    observed = t_hot + s.sensor_bias_c
    valid = np.ones(n, dtype=bool)
    if s.fault == "stale_sensor" and s.stale_after_s is not None:
        valid[times >= s.stale_after_s] = False
        observed[times >= s.stale_after_s] = observed[max(0, int(s.stale_after_s/p.dt_s)-1)]

    # Predict the healthy reference trajectory from declared exogenous inputs.
    # Crucially, the residual is NOT observed - t_hot: t_hot is hidden plant
    # state / ground truth and would create an oracle residual that is unusable
    # in deployment. This nominal predictor assumes healthy cooling parameters.
    nominal_hot = np.empty(n); nominal_air = np.empty(n)
    nominal_hot[0] = s.ambient_c; nominal_air[0] = s.ambient_c
    for i in range(1, n):
        sec = i * p.dt_s
        phase = (sec % 180.0) / 180.0
        q_ai = s.workload_w * (0.65 + 0.35 * (1.0 if phase < 0.55 else 0.45))
        q_in = q_ai + s.battery_heat_w
        flow_hot_air = p.g_hot_air_w_k * (nominal_hot[i-1] - nominal_air[i-1])
        flow_air_amb = p.airflow_w_k * (nominal_air[i-1] - s.ambient_c)
        d_hot = (q_in - p.g_hot_ambient_w_k*(nominal_hot[i-1]-s.ambient_c) - flow_hot_air) / p.c_hot_j_k
        d_air = (flow_hot_air - flow_air_amb) / p.c_air_j_k
        nominal_hot[i] = nominal_hot[i-1] + p.dt_s*d_hot
        nominal_air[i] = nominal_air[i-1] + p.dt_s*d_air

    residual = observed - nominal_hot
    known = bool(valid.all()) and s.fault != "stale_sensor"
    residual_valid = residual[valid]
    mean_abs_model_residual = float(np.mean(np.abs(residual_valid))) if residual_valid.size else None
    return {
        "group_id": s.group_id, "seed": s.seed, "fault": s.fault,
        "known": known, "ambient_c": s.ambient_c, "workload_w": s.workload_w,
        "battery_heat_w": s.battery_heat_w, "fault_severity": s.fault_severity,
        "mean_hot_temp_c": float(np.mean(t_hot)), "peak_hot_temp_c": float(np.max(t_hot)),
        "final_hot_temp_c": float(t_hot[-1]), "mean_air_temp_c": float(np.mean(t_air)),
        "fan_rpm": rpm, "fan_power_w": fan_power,
        "mean_sensor_valid_fraction": float(np.mean(valid)),
        # Legacy key retained for compatibility; now correctly references the
        # nominal-model residual rather than an oracle comparison to hidden GT.
        "mean_abs_sensor_residual_c": mean_abs_model_residual,
        "mean_abs_nominal_model_residual_c": mean_abs_model_residual,
        "mean_signed_nominal_model_residual_c": float(np.mean(residual_valid)) if residual_valid.size else None,
        "peak_abs_nominal_model_residual_c": float(np.max(np.abs(residual_valid))) if residual_valid.size else None,
        "residual_reference": "nominal_healthy_model_prediction",
        "residual_uses_hidden_ground_truth": False,
        "temperature_limit_exceeded": bool(np.max(t_hot) > p.max_temp_c),
        "synthetic_only": True,
    }


def generate(seed: int, n_per_fault: int = 100, p: Params = Params()) -> list[dict]:
    rng = np.random.default_rng(seed)
    rows=[]
    faults=("healthy", "fan_degradation", "airflow_blockage", "sensor_bias", "stale_sensor")
    for fault in faults:
        for j in range(n_per_fault):
            severity = 0.0 if fault == "healthy" else float(rng.uniform(0.15,0.65))
            stale_after = int(rng.integers(300,750)) if fault == "stale_sensor" else None
            s=Scenario(group_id=f"seed{seed}_{fault}_{j:04d}", seed=seed, fault=fault,
                ambient_c=float(rng.uniform(18,35)), workload_w=float(rng.uniform(5,22)),
                battery_heat_w=float(rng.uniform(1,7)), fault_severity=severity,
                sensor_bias_c=float(rng.uniform(2,6)) if fault=="sensor_bias" else 0.0,
                stale_after_s=stale_after)
            rows.append(simulate(s,p))
    return rows


def main() -> None:
    ap=argparse.ArgumentParser(); ap.add_argument('--seed',type=int,default=20270102)
    ap.add_argument('--n-per-fault',type=int,default=100); ap.add_argument('--out',type=Path,default=Path('n02_synthetic_scenarios.csv'))
    args=ap.parse_args(); rows=generate(args.seed,args.n_per_fault)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with args.out.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    summary={"records":len(rows),"seed":args.seed,"fault_groups":sorted({r['fault'] for r in rows}),
             "known_records":sum(r['known'] for r in rows),"unknown_records":sum(not r['known'] for r in rows),
             "status":"SYNTHETIC MODEL OUTPUT — NOT HARDWARE VALIDATION"}
    print(json.dumps(summary,indent=2))

if __name__=='__main__': main()
