# N02 Fast-Track Implementation — Thermal Network Prototype

**Status:** IMPLEMENTED PROTOTYPE / SYNTHETIC-ONLY / NOT EMPIRICAL EVIDENCE  
**Date:** 2027-01-02  
**Canonical scope:** Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage.

## What was implemented

- Two-node lumped thermal network: hot compute/battery node and enclosure-air node.
- Explicit Euler integration with configurable thermal capacitances, conductances, airflow coefficient, time step and duration.
- Independently varied ambient temperature, AI workload heat and battery heat.
- Fault scenarios: healthy, fan degradation, airflow blockage, sensor bias and stale sensor.
- Sensor validity mask and UNKNOWN output for stale telemetry.
- Scenario-group IDs and deterministic seeded generation.
- CSV output with temperature, fan, validity and residual summaries.
- Seven unit tests covering thermal directionality, sensor fault behavior, reproducibility and invalid fault rejection.

## Local execution evidence

Executed in a local Python 3.13.5 environment with NumPy 2.3.5.

- Unit tests: **7/7 PASS**.
- Demonstration generation: seed 20270102, 20 scenarios per fault class, 100 records total.
- Generated records: 80 KNOWN and 20 UNKNOWN (stale sensor scenarios).
- Output explicitly labels all rows as synthetic-only.

This is a code-level verification of the simulator and tests, not independent scientific validation, parameter identification, hardware validation, or evidence of N02 performance.

## Governing equations

Let (T_h) be the hot-source node, (T_f) the enclosure-air node and (T_a) ambient temperature:

[
C_h\dot T_h=Q_{AI}(t)+Q_{bat}(t)-G_{ha}(T_h-T_a)-G_{hf}(T_h-T_f)
]

[
C_f\dot T_f=G_{hf}(T_h-T_f)-G_{fa}(u,\eta_f,b)(T_f-T_a)
]

The current prototype uses (G_{fa}=G_{air}\eta_f(1-b)), with fan efficiency and blockage factors applied by the scenario generator. The current parameter values are illustrative placeholders, not measured PUI89 hardware values.

## Critical limitations and next gates

1. No parameter identification from instrumented step-response data.
2. No manufacturer datasheets or verified thermal limits.
3. No sensor noise, quantization, sampling jitter, thermal contact resistance or spatial gradients.
4. No independent thermal model to avoid inverse-crime evaluation.
5. No trained detector, threshold calibration, detection-delay study, risk/coverage curve or energy-constrained controller.
6. No real device, fan bench, battery/compute heat measurement or physical fault injection.
7. No claim of novelty; battery and HVAC thermal residual diagnosis are established prior art.

**Release rule:** N02 remains PROPOSED / IMPLEMENTATION PROTOTYPE / NOVELTY HOLD. Do not promote to Evidence-Complete or G6 until independent parameter identification, adversarial tests, held-out evaluation and physical validation are completed.
