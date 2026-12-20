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


## N02 — Thermal-Model-Residual Cooling-Degradation Research (PROPOSED)

**Canonical topic:** N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage.  
**Status:** PROPOSED / DOCUMENTED; Novelty HOLD. This section is a research plan, not evidence of implementation, training, testing, product thermal safety or physical validation.

### Research question

Can a transient healthy thermal reference distinguish cooling degradation from normal ambient-temperature and workload variation, and can energy-aware fan/load control maintain a declared thermal envelope under those conditions?

### Synthetic-first method

1. Define and version a lumped/RC thermal network for the luggage compute load, enclosure, heat sink, fan/airflow assumptions and ambient boundary conditions.
2. Generate healthy transient reference trajectories from known workload, power and fan-command inputs.
3. Independently inject fan degradation/stall, blocked airflow, workload changes, ambient changes and temperature-sensor faults.
4. Derive automatic ground truth only from simulator state, declared physics and injected fault state; AI predictions are never ground truth.
5. Compare calibrated thermal-model, residual-threshold and observer baselines before any learned temporal residual model.
6. Evaluate residual error, fault precision/recall, diagnosis delay, false alarms, UNKNOWN coverage, thermal constraint violations and energy use.
7. Evaluate energy-aware fan/load control in simulation only, with explicit assumptions and no product-safety claim.

### Evidence and limitations

No human annotation, manual label correction or pseudo-labels. Synthetic thermal traces are not calibrated physical measurements. Physical validation requires an independently instrumented thermal setup and a separately approved protocol. All model/software dependencies and data sources require rights/origin screening. No training or physical validation is claimed by this plan.
