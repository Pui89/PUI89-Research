# Multilayer Natural-Rubber Interface Demo — Synthetic Protocol

**Date:** 2026-12-19  
**Status:** IMPLEMENTED; 5/5 LOCAL UNIT TESTS PASS  
**Evidence:** SYNTHETIC ONLY. No Thai natural-rubber specimen has been measured.

## Purpose
Compare a rigid reference, a single compliant layer and a three-layer hybrid concept while varying illustrative layer density. The purpose is to demonstrate why density, stiffness, damping, thickness and payload coupling must be evaluated together—not to claim that a specific rubber formulation is superior.

## Model
A lumped mass chain is driven by sinusoidal base acceleration. Each rubber layer is represented by a Kelvin–Voigt interface:
- layer mass: m_i = rho_i A t_i
- layer stiffness: k_i = E_i A / t_i
- viscous damping: c_i = 2 zeta_i sqrt(k_i m_red,i)
- reduced mass at an interface: m_red = m_left m_right / (m_left + m_right); for the base interface, m_red = m_layer.

The payload is represented as a terminal mass connected to the final layer by a separate mount spring/damper. The equations are integrated with fixed-step fourth-order Runge–Kutta. The reported primary metric is steady-window payload/base acceleration RMS transmissibility.

## Scenarios and numerical results

Default illustrative excitation: 8 Hz sinusoidal base acceleration, 1.0 m/s² amplitude, 5 seconds, 5,000 Hz sample rate. The density scale sweep is 0.75x, 1.00x and 1.25x. The rigid reference has transmissibility 1.0000. Results:

| Scenario | Density scale | RMS transmissibility |
|---|---:|---:|
| Single layer | 0.75x | 2.0408 |
| Single layer | 1.00x | 2.0413 |
| Single layer | 1.25x | 2.0417 |
| Three-layer hybrid | 0.75x | 2.0757 |
| Three-layer hybrid | 1.00x | 2.0777 |
| Three-layer hybrid | 1.25x | 2.0798 |

**Interpretation:** in this particular illustrative parameterization at 8 Hz, both compliant designs transmit more payload acceleration than the rigid reference. The three-layer stack is not automatically better; this is a useful negative demonstration that softness or additional layers do not guarantee vibration isolation. Density changes produce only small differences in this chosen setup. These values are simulation outputs, not measured material performance or a universal conclusion.

## Reproducibility
Run with the Python standard library only:
`python research/simulations/rubber_multilayer_demo.py --output rubber_multilayer_summary.csv`
Tests:
`python -m unittest discover -s research/simulations -p 'test_rubber_multilayer_demo.py' -v`

Local verification on 2026-12-19: **5/5 tests passed**. The simulation produced 9 scenario rows (3 density multipliers × rigid/single/three-layer cases). No GitHub Actions workflow was added or run.

## Interpretation limits
- All layer density, modulus and damping defaults are illustrative placeholders, not measured Thai natural-rubber properties.
- The density sweep holds modulus and damping ratio fixed; because the damping coefficient is derived from the damping ratio and reduced mass, this is a coupled model sensitivity, not a perfectly isolated causal estimate of density.
- A lower transmissibility in this model does not prove impact protection, durability, fire resistance, thermal insulation, water resistance or product safety.
- Sinusoidal steady-state vibration is not a drop/impact test. Impact requires a separate transient excitation and validated contact model.
- No AI model is trained. This is a physics-based simulation scaffold, not an AI result.
- Before physical claims, measure specimen density, thickness, dynamic modulus and loss factor over relevant frequency, temperature, humidity and strain ranges; retain calibration, specimen IDs and raw data.
- Preserve synthetic and physical evidence separately. Unsupported states remain UNKNOWN.

## Decision
**HOLD** on material superiority, novelty, safety and product-performance claims. Advance only as a reproducible synthetic demonstrator until parameter provenance and physical validation exist.
