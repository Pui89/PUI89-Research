#!/usr/bin/env python3
"""Synthetic SDOF rubber-interface demonstrator.

This is a teaching/research scaffold, not a fitted natural-rubber model.
All default parameters are illustrative placeholders, not measured Thai
natural-rubber properties. Outputs are synthetic and must never be treated
as physical ground truth.
"""
from __future__ import annotations

import argparse
import csv
import math
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Interface:
    name: str
    mass_kg: float
    stiffness_n_m: float
    damping_n_s_m: float


def acceleration_input(amplitude_m_s2: float, frequency_hz: float, t_s: float) -> float:
    return amplitude_m_s2 * math.sin(2.0 * math.pi * frequency_hz * t_s)


def derivatives(
    t_s: float,
    displacement_m: float,
    velocity_m_s: float,
    interface: Interface,
    amplitude_m_s2: float,
    frequency_hz: float,
) -> tuple[float, float]:
    base_acc = acceleration_input(amplitude_m_s2, frequency_hz, t_s)
    relative_acc = (
        -interface.damping_n_s_m * velocity_m_s
        -interface.stiffness_n_m * displacement_m
    ) / interface.mass_kg - base_acc
    return velocity_m_s, relative_acc


def simulate(
    interface: Interface,
    amplitude_m_s2: float = 1.0,
    frequency_hz: float = 8.0,
    duration_s: float = 5.0,
    sample_rate_hz: float = 500.0,
) -> list[dict[str, float]]:
    """Integrate relative motion using fixed-step fourth-order Runge-Kutta."""
    if interface.mass_kg <= 0 or interface.stiffness_n_m <= 0 or interface.damping_n_s_m < 0:
        raise ValueError("Mass and stiffness must be positive; damping cannot be negative.")
    if frequency_hz <= 0 or duration_s <= 0 or sample_rate_hz <= 0:
        raise ValueError("Frequency, duration, and sample rate must be positive.")

    dt = 1.0 / sample_rate_hz
    steps = int(duration_s * sample_rate_hz)
    x = 0.0
    v = 0.0
    rows: list[dict[str, float]] = []

    for i in range(steps + 1):
        t = i * dt
        base_acc = acceleration_input(amplitude_m_s2, frequency_hz, t)
        _, rel_acc = derivatives(t, x, v, interface, amplitude_m_s2, frequency_hz)
        rows.append({
            "time_s": t,
            "base_acceleration_m_s2": base_acc,
            "relative_displacement_m": x,
            "relative_velocity_m_s": v,
            "relative_acceleration_m_s2": rel_acc,
            "payload_absolute_acceleration_m_s2": rel_acc + base_acc,
        })
        if i == steps:
            break

        k1x, k1v = derivatives(t, x, v, interface, amplitude_m_s2, frequency_hz)
        k2x, k2v = derivatives(t + dt / 2, x + dt * k1x / 2, v + dt * k1v / 2,
                               interface, amplitude_m_s2, frequency_hz)
        k3x, k3v = derivatives(t + dt / 2, x + dt * k2x / 2, v + dt * k2v / 2,
                               interface, amplitude_m_s2, frequency_hz)
        k4x, k4v = derivatives(t + dt, x + dt * k3x, v + dt * k3v,
                               interface, amplitude_m_s2, frequency_hz)
        x += dt * (k1x + 2 * k2x + 2 * k3x + k4x) / 6
        v += dt * (k1v + 2 * k2v + 2 * k3v + k4v) / 6

    return rows


def rms(values: list[float]) -> float:
    if not values:
        raise ValueError("RMS requires at least one value.")
    return math.sqrt(sum(value * value for value in values) / len(values))


def summarize(rows: list[dict[str, float]], interface: Interface) -> dict[str, float | str]:
    # Exclude the initial transient from the last 60% of the simulation.
    steady = rows[int(len(rows) * 0.4):]
    base_rms = rms([r["base_acceleration_m_s2"] for r in steady])
    payload_rms = rms([r["payload_absolute_acceleration_m_s2"] for r in steady])
    ratio = payload_rms / base_rms if base_rms else float("nan")
    return {
        "interface": interface.name,
        "mass_kg": interface.mass_kg,
        "stiffness_n_m": interface.stiffness_n_m,
        "damping_n_s_m": interface.damping_n_s_m,
        "base_acceleration_rms_m_s2": base_rms,
        "payload_acceleration_rms_m_s2": payload_rms,
        "rms_transmissibility_ratio": ratio,
        "evidence_type": "SYNTHETIC_ONLY",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frequency", type=float, default=8.0, help="Base excitation frequency in Hz.")
    parser.add_argument("--amplitude", type=float, default=1.0, help="Base acceleration amplitude in m/s^2.")
    parser.add_argument("--duration", type=float, default=5.0, help="Simulation duration in seconds.")
    parser.add_argument("--sample-rate", type=float, default=500.0, help="Output sample rate in Hz.")
    parser.add_argument("--output", type=Path, default=Path("rubber_interface_synthetic.csv"))
    args = parser.parse_args()

    # Illustrative placeholders only. Replace only with traceable measured parameters.
    candidates = [
        Interface("illustrative_rigid_reference", 0.5, 100000.0, 30.0),
        Interface("illustrative_compliant_interface", 0.5, 20000.0, 80.0),
    ]
    summaries = []
    for interface in candidates:
        rows = simulate(interface, args.amplitude, args.frequency, args.duration, args.sample_rate)
        summaries.append(summarize(rows, interface))

    fields = list(summaries[0].keys())
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(summaries)

    for result in summaries:
        print(
            f"{result['interface']}: RMS transmissibility="
            f"{result['rms_transmissibility_ratio']:.4f} "
            f"[{result['evidence_type']}]"
        )
    print(f"Wrote synthetic comparison to {args.output}")


if __name__ == "__main__":
    main()
