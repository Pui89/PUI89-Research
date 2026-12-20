# PUI89 Q1 Maximum-Speed Submission Engineering Pack — All 12 Topics

Date: 18 December 2026  
Version: 1.0.0  
Status: Dossiers specified; not submission-ready.

## Objective

Convert the existing twelve research protocols and novelty framework into reviewer-facing, machine-readable dossiers. Each topic has a research question, unit of analysis, novelty hypothesis, ground-truth anchor, baselines, primary endpoint, secondary metrics, ablations, distribution shifts, independent-reference plan and likely reviewer objection.

This is not evidence that novelty is proven, experiments have run, a journal is currently Q1, or a paper has been accepted. Acceptance is decided by editors and peer reviewers.

## Parallel twelve-topic work plan

| Topic | Contribution to test | Primary endpoint |
|---|---|---|
| C01 — Automatic Coconut Appearance-Group Classification under Visual Variations | Four observable exterior-appearance groups; visual nuisance robustness and UNKNOWN boundary | Macro-F1, selective risk and cross-domain group consistency |
| C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | Occlusion-aware 3D target localization and uncertainty propagation | 3D localization error and reprojection residual |
| S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | Robot/gait-conditioned terrain traversability within a declared operating envelope | False-safe risk and uncertainty calibration |
| S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | Attribute terrain/contact excitation versus robot/system anomalies | Attribution macro-F1 and false-alarm rate |
| H01 — Privacy-Preserving Identity-Free Occupancy Estimation | Identity-free occupancy with measurable privacy threat model | Occupancy utility under privacy-leakage ceiling |
| H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | Evidence assessment for supported hazard, supported no-hazard and UNKNOWN under sensor faults | False-safe and false-alarm rates |
| N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data | Reconstruct handling events from synchronized inertial/contact telemetry | Event Macro-F1 and event-boundary error |
| N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | Detect cooling degradation against transient healthy thermal reference; evaluate energy-aware fan/load control | Fault recall/delay, thermal violations and energy use |
| V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | Estimate road/water geometry and hazards under adverse visibility | Hazard recall and geometry/depth error |
| V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | Event-time risk estimation with timestamp/fault-aware evidence abstention | Unsupported-alert rate at fixed recall floor |
| M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | Rider-view metric water-depth estimation against local road geometry | Depth MAE/RMSE and false-safe risk |
| M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | Detect two-wheel instability and separate road disturbance from sensor faults | Detection delay and false-alarm rate |

The machine-readable dossier file is config/q1_topic_submission_dossiers.v1.json.

## Statistical standard

- At least five independent seeds for model comparisons; justify exceptions for deterministic analytic baselines.
- 95% cluster-bootstrap confidence intervals with scene, episode, object, route or session as the independent resampling unit.
- Paired comparisons on matched scenarios; report absolute and relative effect sizes, not p-values alone.
- Pre-register one primary endpoint per paper; use Holm correction for confirmatory secondary comparisons.
- Estimate sample size from pilot variance, target effect and cluster structure before opening the locked test set.
- For rare events, report event counts and exact/binomial or Poisson intervals.
- Report worst-condition results, exclusions, UNKNOWN counts and abstention coverage.
- Keep synthetic, simulator and physical-measurement results in separate tables and claims.

## Topic de-collision

- V01 predicts general road-hazard trajectories; M01 estimates rider-view water depth relative to local road elevation.
- V01 predicts hazard state; V02 tests evidence sufficiency and unsupported-warning suppression using gate-on/off comparisons.
- S01 predicts terrain traversability for a declared robot/gait; S02 attributes terrain-induced vibration versus robot/system anomalies.
- N01 reconstructs luggage handling events; N02 detects thermal cooling degradation using model residuals and evaluates energy-aware control.
- H01 studies identity-free occupancy/privacy; H02 assesses multimodal home-hazard evidence under sensor faults.

The existing collision register is a design-level screen, not a completed systematic literature review. Each boundary must be checked against the closest published work before claiming novelty.

## Zero-human-label independent validation

Permitted sources remain calibrated sensor measurements, known geometry/transforms, deterministic rules, physics and traceable metadata. Human annotation, manual correction and pseudo-labels are prohibited. Model predictions are never ground truth. UNKNOWN remains UNKNOWN.

Avoid circular validation: the reference used to validate a label generator should be independent where feasible, such as a second implementation, analytic reference, independent simulator configuration, calibrated measurement or traceable metadata. Reusing the same formula and code path is not independent validation.

## Q1 manuscript release gate

A topic remains blocked until there is evidence for:
1. Reproducible systematic literature search and inclusion/exclusion log.
2. Closest-work comparison with citations and explicit gap.
3. Pre-registered question, hypotheses and primary endpoint.
4. Dataset/model/code rights, provenance, privacy and origin clearance.
5. Versioned ground-truth validator and independent reference check.
6. Grouped split manifest and leakage audit.
7. Transparent and strongest feasible baselines.
8. Repeated-seed experiments and predeclared statistical analysis.
9. Locked-test evaluation, ablations, counterfactual/OOD/fault tests.
10. Failure analysis, UNKNOWN/abstention reporting and limitations.
11. Reproducibility package with hashes, configs, logs and exact commands.
12. Current journal scope and quartile verified for the submission year/category.

The validator checks structure and policy consistency only. It cannot establish scientific validity, rights clearance, experiment execution, journal quartile or acceptance.

## Submission strategy

Run all twelve tracks concurrently. Submit each paper independently as soon as its own evidence gate passes. Select journals only after matching the completed manuscript to current scope, article type, quartile category, author instructions and legitimate fee requirements. Do not incur APC or submission charges without explicit approval.

## Commands

    python tools/validate_q1_submission_dossiers.py
    python -m unittest tests.test_validate_q1_submission_dossiers -v

A structural PASS means the research plan is complete as a dossier. It does not mean experiments are validated or a manuscript is ready to submit.
