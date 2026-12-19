# S02 Synthetic Vibration Source Attribution Pilot v0.1.0

**Canonical topic:** Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies  
**Status:** IMPLEMENTED IN SOURCE; TEST EXECUTION NOT YET VERIFIED  
**Module:** `src/pui89_core/s02_vibration.py`

## Purpose

Provide a small, deterministic, counterfactual signal pilot for checking whether three components can be separated under declared synthetic assumptions:
1. nominal gait-periodic vibration;
2. terrain/contact-induced damped excitation;
3. robot-originated anomaly components.

This is a feasibility instrument, not a scientifically validated robot simulator.

## Signal construction

- Sample rate: default 100 Hz.
- Episode length: default 256 samples.
- Gait component: phase-conditioned fundamental and second harmonic.
- Terrain component: known damped contact responses for flat, rough and step-like synthetic terrain.
- Robot component: injected actuator-imbalance or joint-friction-increase signal, or nominal state.
- Noise: deterministic Gaussian noise from the episode seed.
- Sensor faults: bias, drift, dropout and saturation.
- Inputs: measured base vertical acceleration, gait phase, foot-contact indicator and a coarse sensor-quality indicator.
- Audit-only ground truth: separate latent source arrays, terrain-event indices, robot-fault type, terrain type and injected sensor-fault type.

The source-component arrays are deliberately kept outside the model-input dictionary to prevent target leakage.

## Counterfactual design

The generator supports fixed-seed comparisons where only terrain type changes, or only the robot-fault state changes. This allows tests of whether the latent source components change as intended while unaffected components remain identical.

The dataset helper assigns all episodes sharing an episode-family ID to the same deterministic train/validation/test split. The helper emits a SHA-256 digest over canonical JSONL serialization. The manifest marks training unauthorized.

## UNKNOWN policy

If sensor bias, drift, dropout or saturation is injected, source attribution is UNKNOWN and the supervised target value is null. The simulator retains the injected fault and latent source components in the audit-only ground truth so the reason for abstention can be inspected. Do not convert UNKNOWN to a negative or normal label.

## Required next tests

- Verify deterministic regeneration and source reconstruction.
- Verify counterfactual causality: terrain changes only terrain source; robot fault changes only robot source.
- Verify sensor corruption always produces UNKNOWN.
- Verify latent source arrays never appear in model inputs.
- Verify family-level split consistency and stable hashes.
- Execute the tests against the exact commit and archive command, environment and output.

## Scientific limitations

- The current equations are schematic signal synthesis, not a coupled rigid-body / multibody quadruped dynamics model.
- The contact response is an analytic damped impulse, not measured ground reaction force.
- The sensor fault models are simple injected corruptions.
- There is no calibrated hardware, real robot, ROS bag, independent physical ground truth, model training or field validation.
- The source classes may be separable by construction; this is a pilot check, not proof of real-world identifiability.

## Evidence status

Source: IMPLEMENTED. Tests: WRITTEN / NOT YET EXECUTED. Dataset generation: NOT YET RUN. Training: NOT AUTHORIZED. Physical validation: NOT PERFORMED. Novelty: HOLD. Q1 readiness: NOT READY.
