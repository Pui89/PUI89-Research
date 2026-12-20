# AI NOMAD N02 — Thermal Synthetic Implementation V0.1

**Canonical topic:** Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage

**Status:** IMPLEMENTED IN SOURCE / NOT YET TESTED / NOT PHYSICALLY VALIDATED. N02 remains PROPOSED. Novelty clearance remains HOLD pending claim-level literature and patent review.

## Implemented
- Deterministic three-node lumped thermal network: compute, heat sink and enclosure.
- Explicit heat-capacity and thermal-conductance parameters with ambient boundary conditions.
- Deterministic workload profile.
- Cooling fault injections: fan degradation, airflow blockage and degraded thermal contact.
- Independent temperature sensor fault injections: bias, dropout and stuck-at.
- Automatic ground truth from simulator state and declared fault interventions; no human labels, manual corrections or AI pseudo-labels.
- Reproducible episode metadata and per-step records.

## Ground-truth contract
The simulator records compute/sink/enclosure temperatures as synthetic physical-state ground truth. Cooling-fault labels are emitted only after the declared injection step. Sensor faults are separately labeled and do not alter the underlying simulator state. These labels are synthetic simulator truth, not measured physical truth.

## Not implemented in this increment
- Thermal-model parameter identification against physical measurements.
- Residual-based fault detector or learned model.
- Energy-aware fan/load controller and optimization.
- Uncertainty calibration, ablations, held-out generalization or independent validation.
- Hardware, thermal chamber or luggage prototype tests.

## Run locally (Python standard library only)
From repository root:

    python -m unittest tools.shared_ai_core.n02_thermal.test_simulator -v

No package installation, network access, paid service, dataset download or GPU is required.

## Evidence boundary
Tests are authored but have not been executed in this branch. Numerical stability, physical plausibility and model fidelity remain unverified. The forward-Euler model is a research fixture and must undergo timestep/stability and sensitivity screening before use for scientific claims. Novelty HOLD is not cleared by implementing this simulator.
