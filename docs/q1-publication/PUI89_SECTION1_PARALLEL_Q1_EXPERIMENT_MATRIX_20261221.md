# PUI89 Section 1 — Parallel Q1 Experiment Execution Matrix

**Date:** 21 December 2026  
**Status:** DOCUMENTED / IMPLEMENTATION PLAN — not novelty clearance or publication approval.

## Execution rule
Run all 12 topic workstreams in parallel at the software/research-design level. Keep one canonical topic per dataset and one product mapping per topic. Do not pool topics into a single scientific claim. Shared AI Core is reusable infrastructure, not a thirteenth topic.

Every paper must pass: (G1) systematic closest-prior-art review; (G2) frozen research question and protocol; (G3) rights/provenance/privacy gate; (G4) reproducible synthetic/authorized data pipeline; (G5) leakage-resistant baselines and ablations; (G6) uncertainty and robustness analysis; (G7) independent validation; (G8) zero-cost journal route verification. Synthetic-only results must be explicitly described as synthetic and cannot establish physical product performance.

## Twelve parallel experiment lanes
| ID | Experimental unit | Core comparisons | Ablations / stress tests | Primary metrics (only with valid GT) |
|---|---|---|---|---|
| C01 | Rendered appearance instance | deterministic rule; compact image baseline; illumination-robust baseline | illumination, viewpoint, texture, occlusion, ambiguous boundaries | macro-F1, balanced accuracy, per-group recall, calibration, abstention |
| C02 | Multi-view object scene | calibrated triangulation; multi-view reconstruction | visible views, occlusion, pixel noise, calibration perturbation | 3D centre error, range MAE, reprojection error, coverage |
| S01 | Terrain patch × robot configuration | declared-envelope rule; geometry-only baseline | slope, roughness, step, clearance, friction, robot configuration | balanced accuracy, false-safe rate, calibration, risk-coverage |
| S02 | Continuous vibration episode | physics-informed component; time/frequency features | terrain excitation, robot fault, sensor faults, synchronization | source-attribution macro-F1, event recall, false alarm, abstention |
| H01 | Identity-free room-time window | motion-only, thermal-only, late fusion | layout, occlusion, dropout, sensitive-zone masking | occupancy macro-F1, balanced accuracy, calibration, privacy audit |
| H02 | Hazard episode × sensor state | single modality; majority evidence; fault-aware fusion | modality faults, stale data, missing evidence, conflicting measurements | hazard recall, false alarm, macro-F1, UNKNOWN rate |
| N01 | Handling-event trajectory | threshold IMU; event-window features; multimodal fusion | payload, orientation, overlap, impulse, timestamp skew | event macro-F1, onset/offset error, impact-exposure MAE |
| N02 | Thermal operating trajectory | healthy RC residual; alternative RC; energy-aware control | ambient/workload, resistance, fan efficiency, airflow, sensor faults | degradation macro-F1, residual MAE, detection delay, fan Wh |
| V01 | Road/water scene sequence | camera/geometry; radar proxy; fused hazard rule | visibility, depth, friction, range, quality and noise | hazard macro-F1, depth MAE, TTC error, false-safe rate |
| V02 | Asynchronous risk window | latest-sample; timestamp-gated fusion; fault-aware abstention | timestamp skew, dropout, disagreement, quality threshold | risk macro-F1, calibration, risk error, abstention |
| M01 | Rider-view water/road scene | geometric depth; visibility-aware depth | visibility, surface reference, current, edge clearance, depth noise | depth MAE, hazard recall, false-safe rate, abstention |
| M02 | Two-wheel dynamics episode | declared yaw residual; fault-aware residual | IMU bias, wheel dropout, friction mismatch, speed/steering | anomaly macro-F1, residual MAE, detection delay, UNKNOWN rate |

## Shared protocol requirements
1. Split by complete sequence/scene group before fitting or selecting any model, scaler, threshold, calibration map or feature transform. Never split frames from one trajectory across train and test.
2. Preserve UNKNOWN labels; report coverage and abstention separately. Never convert UNKNOWN to negative.
3. Freeze train/validation/test group IDs, seeds, generator versions, configuration, source revision and SHA-256 manifests before experiments.
4. Report multiple independent seeds where computationally feasible; disclose deviations and failed runs.
5. Compare simple baselines before complex models. Include confidence intervals and per-condition/per-class results.
6. Include counterfactual pairs where one causal factor changes and other simulator controls remain fixed. Verify deterministic GT consistency and split leakage.
7. Idealized radar/UWB/IMU proxies are not calibrated sensor simulations. Synthetic-only results cannot establish physical generalization.
8. No human annotation, manual label correction or AI pseudo-labels. GT must come from deterministic geometry, simulator state, physics, sensor measurement or metadata; otherwise UNKNOWN.
9. Keep training authorization false until data rights, provenance, privacy, resource and reproducibility gates are approved.
10. Do not claim Q1 readiness until novelty, method, valid experiments, independent validation and journal eligibility are established.

## Current portfolio decision
All 12 lanes remain active research candidates. G1 novelty is HOLD for all topics. This matrix is a parallel execution scaffold, not evidence that the listed baselines, models, datasets or experiments have been implemented or run.
