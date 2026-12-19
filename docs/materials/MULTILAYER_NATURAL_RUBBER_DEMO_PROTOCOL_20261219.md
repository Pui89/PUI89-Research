# Multilayer Natural-Rubber Interface Demo — Synthetic Protocol

**Date:** 2026-12-19  
**Status:** IMPLEMENTED AS A SIMULATION CANDIDATE; TESTING PENDING  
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

## Scenarios
1. Rigid reference (payload acceleration equals imposed base acceleration).
2. Single-layer compliant interface.
3. Three-layer concept: firmer outer layer, medium middle layer, softer inner layer.
4. Density scale sweep: 0.75x, 1.00x and 1.25x while keeping the other illustrative parameters fixed.

All numerical defaults are placeholders chosen for a reproducible demonstration. They are not measured density, modulus, damping or engineering recommendations for Thai natural rubber. The density sweep also changes the derived damping coefficient through the Kelvin–Voigt damping-ratio relationship; interpret the sweep as a coupled model sensitivity, not an isolated causal estimate of density.

## Reproducibility
Run with the Python standard library only:
`python research/simulations/rubber_multilayer_demo.py --output rubber_multilayer_summary.csv`
Tests:
`python -m unittest discover -s research/simulations -p 'test_rubber_multilayer_demo.py' -v`

## Interpretation limits
- A lower transmissibility in this model does not prove impact protection, durability, fire resistance, thermal insulation, water resistance or product safety.
- Sinusoidal steady-state vibration is not a drop/impact test. Impact requires a separate transient excitation and validated contact model.
- No AI model is trained. This is a physics-based simulation scaffold, not an AI result.
- Before physical claims, measure specimen density, thickness, dynamic modulus and loss factor over relevant frequency, temperature, humidity and strain ranges; retain calibration, specimen IDs and raw data.
- Preserve synthetic and physical evidence separately. Unsupported states remain UNKNOWN.

## Decision
**HOLD** on material superiority, novelty, safety and product-performance claims. Advance only as a reproducible synthetic demonstrator until parameter provenance and physical validation exist.
