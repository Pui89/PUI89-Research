"""Small deterministic 2-D rigid-body box / floor-contact simulator.

Research prototype only: planar x-z translation plus pitch rotation. It is not a
validated 6-DoF engine and does not model wheels, deformable luggage, or 3-D contacts.
Units are SI. Semi-implicit Euler integration is used.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Tuple

@dataclass
class BoxState:
    x_m: float = 0.0
    z_m: float = 0.35
    vx_mps: float = 0.0
    vz_mps: float = 0.0
    pitch_rad: float = 0.0
    pitch_rate_rps: float = 0.0

@dataclass(frozen=True)
class BoxConfig:
    mass_kg: float = 8.0
    width_m: float = 0.32
    height_m: float = 0.48
    restitution: float = 0.12
    friction_coefficient: float = 0.55
    gravity_mps2: float = 9.80665

@dataclass(frozen=True)
class StepResult:
    state: BoxState
    contact: bool
    normal_impulse_ns: float
    tangential_impulse_ns: float
    normal_force_n: float
    ax_mps2: float
    az_mps2: float
    pitch_accel_rps2: float

class PlanarBoxSimulator:
    """Planar rigid rectangle with one ground plane and Coulomb friction."""

    def __init__(self, config: BoxConfig = BoxConfig(), state: BoxState | None = None):
        if config.mass_kg <= 0 or config.width_m <= 0 or config.height_m <= 0:
            raise ValueError("mass and box dimensions must be positive")
        if not 0 <= config.restitution <= 1 or config.friction_coefficient < 0:
            raise ValueError("invalid contact coefficients")
        self.config = config
        self.state = state or BoxState()
        self.inertia = config.mass_kg * (config.width_m**2 + config.height_m**2) / 12.0

    def support_radius(self, pitch: float | None = None) -> float:
        angle = self.state.pitch_rad if pitch is None else pitch
        return (self.config.width_m / 2.0) * abs(math.sin(angle)) + (self.config.height_m / 2.0) * abs(math.cos(angle))

    def step(self, dt_s: float, force_x_n: float = 0.0, force_z_n: float = 0.0,
             torque_y_nm: float = 0.0) -> StepResult:
        if not math.isfinite(dt_s) or dt_s <= 0:
            raise ValueError("dt_s must be finite and positive")
        s, c = self.state, self.config
        old_vx, old_vz, old_omega = s.vx_mps, s.vz_mps, s.pitch_rate_rps
        ax_free = force_x_n / c.mass_kg
        az_free = force_z_n / c.mass_kg - c.gravity_mps2
        alpha_free = torque_y_nm / self.inertia

        # Semi-implicit integration before contact resolution.
        s.vx_mps += ax_free * dt_s
        s.vz_mps += az_free * dt_s
        s.pitch_rate_rps += alpha_free * dt_s
        s.x_m += s.vx_mps * dt_s
        s.z_m += s.vz_mps * dt_s
        s.pitch_rad += s.pitch_rate_rps * dt_s

        radius = self.support_radius()
        penetration = radius - s.z_m
        contact = penetration > 0.0
        normal_impulse = tangential_impulse = normal_force = 0.0
        if contact:
            # Correct geometric penetration; resolve a unilateral normal collision.
            s.z_m = radius
            if s.vz_mps < 0.0:
                normal_impulse = -(1.0 + c.restitution) * c.mass_kg * s.vz_mps
                s.vz_mps = -c.restitution * s.vz_mps
            # Ground friction impulse is bounded by Coulomb friction.
            desired_jt = -c.mass_kg * s.vx_mps
            max_jt = c.friction_coefficient * normal_impulse
            tangential_impulse = max(-max_jt, min(max_jt, desired_jt))
            s.vx_mps += tangential_impulse / c.mass_kg
            normal_force = normal_impulse / dt_s
            # Contact torque is intentionally not applied in this v0.1 model.
        ax = (s.vx_mps - old_vx) / dt_s
        az = (s.vz_mps - old_vz) / dt_s
        pitch_accel = (s.pitch_rate_rps - old_omega) / dt_s
        return StepResult(s, contact, normal_impulse, tangential_impulse,
                          normal_force, ax, az, pitch_accel)

def handling_input(event: str, t_s: float, strength: float = 1.0) -> Tuple[float, float, float]:
    """Deterministic external handling input; labels describe commanded actions."""
    if strength < 0:
        raise ValueError("strength must be non-negative")
    if event == "LIFT":
        return 0.0, 1.8 * strength, 0.0
    if event == "TILT":
        return 0.0, 0.0, 0.45 * strength
    if event == "PULL_OR_ROLL":
        return 0.8 * strength * math.sin(2.0 * math.pi * t_s), 0.0, 0.0
    if event == "SET_DOWN":
        return 0.0, -0.8 * strength, 0.0
    if event == "IMPACT":
        # A short external pulse; resulting contact impulse is computed by the solver.
        pulse = math.exp(-((t_s - 0.5) ** 2) / 0.002)
        return 0.0, -18.0 * strength * pulse, 0.0
    if event in ("IDLE", "UNKNOWN"):
        return 0.0, 0.0, 0.0
    raise ValueError(f"unsupported event: {event}")
