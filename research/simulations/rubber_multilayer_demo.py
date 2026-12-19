#!/usr/bin/env python3
"""Synthetic multilayer viscoelastic interface demonstrator.

No parameter is a measured property of Thai natural rubber. The defaults are
illustrative placeholders for numerical demonstration only. The model is a
lumped mass / Kelvin-Voigt chain under sinusoidal base acceleration.
"""
from __future__ import annotations

import argparse
import csv
import math
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Layer:
    name: str
    density_kg_m3: float
    thickness_m: float
    youngs_modulus_pa: float
    damping_ratio: float


@dataclass(frozen=True)
class Scenario:
    name: str
    layers: tuple[Layer, ...]
    payload_mass_kg: float = 0.5
    area_m2: float = 0.01
    mount_stiffness_n_m: float = 50000.0
    mount_damping_ratio: float = 0.20


def _validate(s: Scenario) -> None:
    if s.payload_mass_kg <= 0 or s.area_m2 <= 0:
        raise ValueError("Payload mass and area must be positive.")
    if s.mount_stiffness_n_m <= 0 or s.mount_damping_ratio < 0:
        raise ValueError("Mount stiffness must be positive and damping non-negative.")
    for layer in s.layers:
        if min(layer.density_kg_m3, layer.thickness_m, layer.youngs_modulus_pa) <= 0:
            raise ValueError("Layer density, thickness and modulus must be positive.")
        if layer.damping_ratio < 0:
            raise ValueError("Layer damping ratio cannot be negative.")


def _properties(s: Scenario) -> tuple[list[float], list[float], list[float]]:
    """Return node masses, interface stiffnesses and viscous dampers.

    Nodes are each rubber layer plus the payload. Interface i joins the base
    (i=0) or previous node to node i. The final interface joins the last layer
    to the payload. Kelvin-Voigt c = 2*zeta*sqrt(k*m_reduced).
    """
    masses = [x.density_kg_m3 * s.area_m2 * x.thickness_m for x in s.layers]
    masses.append(s.payload_mass_kg)
    stiffness = [x.youngs_modulus_pa * s.area_m2 / x.thickness_m for x in s.layers]
    stiffness.append(s.mount_stiffness_n_m)
    damping = []
    for i, (k, zeta) in enumerate(zip(stiffness, [x.damping_ratio for x in s.layers] + [s.mount_damping_ratio])):
        reduced_mass = masses[i] if i == 0 else masses[i - 1] * masses[i] / (masses[i - 1] + masses[i])
        damping.append(2.0 * zeta * math.sqrt(k * reduced_mass))
    return masses, stiffness, damping


def _base_motion(t: float, amplitude: float, frequency: float) -> tuple[float, float, float]:
    omega = 2.0 * math.pi * frequency
    # Exact integral of a(t)=A*sin(omega*t), with zero initial displacement.
    return (-amplitude * math.sin(omega*t) / omega**2,
            amplitude * math.cos(omega*t) / omega,
            amplitude * math.sin(omega*t))


def _derivative(t: float, state: list[float], s: Scenario,
                amplitude: float, frequency: float) -> list[float]:
    masses, stiffness, damping = _properties(s)
    n = len(masses)
    y, ydot, _ = _base_motion(t, amplitude, frequency)
    q, v = state[:n], state[n:]
    acc = [0.0] * n
    for i in range(n):
        left_q = y if i == 0 else q[i - 1]
        left_v = ydot if i == 0 else v[i - 1]
        force_left = stiffness[i] * (left_q - q[i]) + damping[i] * (left_v - v[i])
        force_right = 0.0
        if i < n - 1:
            force_right = stiffness[i + 1] * (q[i + 1] - q[i]) + damping[i + 1] * (v[i + 1] - v[i])
        acc[i] = (force_left + force_right) / masses[i]
    return v + acc


def simulate(s: Scenario, amplitude: float = 1.0, frequency: float = 8.0,
             duration: float = 5.0, sample_rate: float = 500.0) -> list[dict[str, float]]:
    _validate(s)
    if frequency <= 0 or duration <= 0 or sample_rate <= 0:
        raise ValueError("Frequency, duration and sample rate must be positive.")
    n = len(s.layers) + 1
    dt = 1.0 / sample_rate
    steps = int(duration * sample_rate)
    state = [0.0] * (2 * n)
    rows = []
    for step in range(steps + 1):
        t = step * dt
        base_y, _, base_acc = _base_motion(t, amplitude, frequency)
        deriv = _derivative(t, state, s, amplitude, frequency)
        payload_abs_acc = deriv[2*n - 1] + base_acc
        rows.append({
            "time_s": t, "base_displacement_m": base_y,
            "base_acceleration_m_s2": base_acc,
            "payload_relative_displacement_m": state[n - 1],
            "payload_absolute_acceleration_m_s2": payload_abs_acc,
        })
        if step == steps:
            break
        k1 = _derivative(t, state, s, amplitude, frequency)
        s2 = [a + dt*b/2 for a, b in zip(state, k1)]
        k2 = _derivative(t + dt/2, s2, s, amplitude, frequency)
        s3 = [a + dt*b/2 for a, b in zip(state, k2)]
        k3 = _derivative(t + dt/2, s3, s, amplitude, frequency)
        s4 = [a + dt*b for a, b in zip(state, k3)]
        k4 = _derivative(t + dt, s4, s, amplitude, frequency)
        state = [a + dt*(b + 2*c + 2*d + e)/6
                 for a, b, c, d, e in zip(state, k1, k2, k3, k4)]
    return rows


def rms(values: list[float]) -> float:
    if not values:
        raise ValueError("RMS requires at least one value.")
    return math.sqrt(sum(x*x for x in values) / len(values))


def summarize(name: str, rows: list[dict[str, float]], s: Scenario | None) -> dict[str, float | str]:
    steady = rows[int(len(rows) * 0.4):]
    base = rms([r["base_acceleration_m_s2"] for r in steady])
    payload = rms([r["payload_absolute_acceleration_m_s2"] for r in steady])
    return {
        "scenario": name,
        "layer_count": len(s.layers) if s else 0,
        "density_profile_kg_m3": ";".join(f"{x.density_kg_m3:g}" for x in s.layers) if s else "RIGID",
        "base_acceleration_rms_m_s2": base,
        "payload_acceleration_rms_m_s2": payload,
        "rms_transmissibility": payload / base if base else float("nan"),
        "evidence_type": "SYNTHETIC_ONLY",
    }


def default_scenarios(density_scale: float = 1.0) -> list[tuple[str, Scenario | None]]:
    one = (Layer("single", 950*density_scale, 0.010, 2.0e6, 0.25),)
    three = (
        Layer("outer", 1100*density_scale, 0.003, 5.0e6, 0.12),
        Layer("middle", 900*density_scale, 0.006, 2.0e6, 0.22),
        Layer("inner", 650*density_scale, 0.012, 0.5e6, 0.35),
    )
    return [
        ("rigid_reference", None),
        ("single_layer", Scenario("single_layer", one)),
        ("three_layer_hybrid", Scenario("three_layer_hybrid", three)),
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frequency", type=float, default=8.0)
    parser.add_argument("--amplitude", type=float, default=1.0)
    parser.add_argument("--duration", type=float, default=5.0)
    parser.add_argument("--sample-rate", type=float, default=500.0)
    parser.add_argument("--output", type=Path, default=Path("rubber_multilayer_summary.csv"))
    parser.add_argument("--density-scales", default="0.75,1.0,1.25",
                        help="Comma-separated illustrative density multipliers.")
    args = parser.parse_args()
    scales = [float(x) for x in args.density_scales.split(",")]
    summaries = []
    for scale in scales:
        for name, scenario in default_scenarios(scale):
            if scenario is None:
                rows = [{"base_acceleration_m_s2": args.amplitude*math.sin(2*math.pi*args.frequency*i/args.sample_rate),
                         "payload_absolute_acceleration_m_s2": args.amplitude*math.sin(2*math.pi*args.frequency*i/args.sample_rate)}
                        for i in range(int(args.duration*args.sample_rate)+1)]
                label = name
            else:
                rows = simulate(scenario, args.amplitude, args.frequency, args.duration, args.sample_rate)
                label = f"{name}_density_x{scale:g}"
            summaries.append(summarize(label, rows, scenario))
    with args.output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(summaries[0]))
        writer.writeheader()
        writer.writerows(summaries)
    for row in summaries:
        print(f"{row['scenario']}: transmissibility={row['rms_transmissibility']:.4f} [{row['evidence_type']}]")
    print(f"Wrote {len(summaries)} synthetic scenarios to {args.output}")


if __name__ == "__main__":
    main()
