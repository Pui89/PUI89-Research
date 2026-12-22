# 04 — AI NOMAD: End-to-End Research Plan

**Canonical topic:** N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data.  
**Status:** Proposed research; no experiment or physical validation is claimed.

## Research question

Can time-aligned inertial and contact sensor signals reconstruct luggage handling events and quantify impact exposure across changes in payload, orientation, transport surface and handling conditions?

## Synthetic-first method

1. Create rigid-body luggage simulations with known mass, centre of gravity, orientation and contact geometry.
2. Generate synchronized IMU, angular-velocity, acceleration and contact/impact streams from simulator state.
3. Derive automatic ground truth directly from rigid-body state, contact events, impulses and deterministic event rules. No human annotation, manual correction or pseudo-labels.
4. Define a limited event taxonomy (lift, tilt, pull/roll, set-down, impact) and retain UNKNOWN where events cannot be distinguished reliably.
5. Compare deterministic threshold/rule baselines with temporal models; split by episode, payload and simulation configuration.
6. Evaluate event Macro-F1, onset/boundary error, impact impulse error, calibration, UNKNOWN coverage and robustness to noise, drift and dropout.
7. Conduct ablations for sensor modalities, temporal context, payload conditioning and fault handling.

## Evidence and limitations

Synthetic ground truth is not physical luggage validation. Impact exposure is not proof of damage. Real sensor calibration and independent physical reference measurements would be required before physical claims. Model and dataset rights must be verified before use.
