# PUI89 AI NOMAD N01 — Q1 Research Execution Package v0.1

**Canonical topic:** N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data  
**Status:** IMPLEMENTATION ADDITION / EXPERIMENTAL BASELINE ONLY  
**Branch:** feat/nomad-n01-q1-baseline-experiment-20261219  
**Date:** 19 December 2026

## Research objective

Evaluate whether inertial time-series models can reconstruct luggage handling events and boundaries under controlled changes in payload, sensor orientation, timestamp alignment and sensor availability. The existing kinematic generator is a pipeline fixture only; it is not sufficient to substantiate a physics-based or real-world claim.

## Literature collision warning

Temporal misalignment robustness in sensor fusion is already an established topic. The 2024 RTAS paper, “Sync or Sink? The Robustness of Sensor Fusion Against Temporal Misalignment,” defines temporal robustness types and studies partial sensor misalignment. A 2026 ECRTS paper, “Alignment Sets for Sensor Fusion Against Temporal Misalignment,” extends the formal treatment. Therefore, timestamp-misalignment robustness alone is not a defensible novelty claim.

Smart-luggage patents also cover inertial movement/event sensing, unexpected-event notification and luggage-weight inference from inertial data. Claim-level patent landscaping and jurisdiction-specific legal review remain mandatory before any patentability or freedom-to-operate conclusion.

## Candidate contribution — hypothesis, not novelty PASS

Investigate event reconstruction with physically grounded event boundaries and calibrated abstention under coupled nuisance conditions:
1. Payload changes alter rigid-body dynamics through mass/inertia and applied forces, not arbitrary signal scaling.
2. Sensor-frame orientation is transformed with valid rotation matrices and known/unknown calibration states.
3. Sensor clocks exhibit separately parameterized offset, jitter, drift and dropped packets.
4. Missing, saturated or contradictory channels trigger uncertainty-aware abstention rather than forced confident labels.
5. Performance is measured jointly at event-class, boundary, reliability and resource levels.

This is a research hypothesis. Narrow it only after full-text literature review, benchmark comparison and claim-level patent screening.

## Experiment package added

The script scripts/nomad_n01/run_baseline_experiment.py:
- Loads episodes from the existing N01 synthetic generator.
- Uses accelerometer and gyroscope channels only.
- Excludes event labels, episode IDs, timestamps, contact flags and scripted impulse proxies from features.
- Creates 1-second windows with 0.25-second hop; retains only windows with at least 80% dominant label and excludes UNKNOWN.
- Uses episode-level train/validation/test splits from the generator manifest.
- Compares a fixed Random Forest against a most-frequent dummy baseline.
- Reports macro-F1, accuracy, confusion matrix and episode-cluster bootstrap interval.
- Writes JSON results. It requires scikit-learn; it does not install dependencies.

Run:
    python scripts/nomad_n01/generate_synthetic_events.py --output-dir /tmp/nomad_n01_data --episodes 60 --seed 8901
    python scripts/nomad_n01/run_baseline_experiment.py --dataset-dir /tmp/nomad_n01_data --output /tmp/n01_results.json

## Required experiments before manuscript claims

### A. Simulator verification
- Analytical free-fall, static equilibrium, impact/restitution and friction invariants.
- Time-step convergence at multiple integration steps.
- Energy and contact-penetration checks.
- Independent comparison with a trusted simulator or measured physical data.
- Document contact geometry, coordinate frames, units, solver assumptions and parameter provenance.

### B. Nuisance-condition matrix
Cross controlled levels for payload, centre of mass, orientation transform, time offset, jitter, clock drift, missing-channel bursts, bias, white noise, saturation and combinations. Hold out complete parameter combinations and trajectories from training. Never generate labels from model predictions.

### C. Models and baselines
Rule-based baseline; Random Forest on inertial windows; 1D CNN/TCN; GRU; proposed method only after a precise algorithm is specified. All models receive equivalent inputs, splits and tuning budgets.

### D. Metrics
Macro-F1 and per-class precision/recall; event onset/offset error; event IoU; missed/duplicate events; impact impulse MAE/RMSE only where simulator GT is validated; calibration (ECE/Brier); selective risk vs coverage; false-confident rate; CPU latency, peak memory and parameter count.

### E. Statistical design
Multiple independent generator seeds; episode-cluster bootstrap confidence intervals; pre-registered primary endpoint; validation-only tuning; locked test set; ablations for each sensor and proposed component; error analysis by each nuisance condition. Do not treat windows from one episode as independent experimental units.

## Ground-truth and rights policy

No human annotation and no pseudo-labels. Permitted labels are generated from simulator states, contact mechanics, known transforms/timestamps and deterministic event rules. Ambiguous intervals remain UNKNOWN. Synthetic GT and physical GT must be stored separately. Third-party assets require file-level provenance and commercial-use and AI-training rights verification.

## Manuscript structure

1. Introduction and problem definition.
2. Related work: multimodal event detection, temporal misalignment, inertial activity recognition and smart-luggage prior art.
3. Problem formulation and assumptions.
4. Physics/simulation and sensor-observation model.
5. Proposed method and uncertainty/abstention mechanism.
6. Experimental protocol, datasets, splits and baselines.
7. Results (populate only from verified runs).
8. Ablations, robustness and statistical analysis.
9. Limitations, threats to validity and reproducibility.
10. Conclusion.

## Current evidence gate

| Item | Status |
|---|---|
| Existing kinematic generator | Source exists; execution status requires retained logs |
| Planar contact simulator | Source exists; not physically validated |
| New RF baseline runner | Added in this branch; execution still required |
| Baseline results | NOT YET VERIFIED |
| Coupled payload/orientation/timing experiments | NOT IMPLEMENTED |
| Proposed method | NOT DEFINED / NOT IMPLEMENTED |
| Novelty | HOLD — prior-art collision exists |
| Patentability / FTO | NOT ASSESSED |
| Q1 submission readiness | NOT READY |

## Decision rule

Do not draft performance claims, claim novelty PASS, file a patent, or submit to a Q1 journal until simulator validity, independent evaluation, complete baselines, reproducibility, rights checks and claim-level prior-art review are documented. Verify a journal's Q1 status for the relevant subject category and year; acceptance is never guaranteed.
