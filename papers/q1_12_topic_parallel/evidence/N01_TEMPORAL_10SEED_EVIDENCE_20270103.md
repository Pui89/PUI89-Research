# N01 — Temporal 10-Seed Synthetic Evidence Report

**Recorded:** 2027-01-03  
**Canonical title:** Luggage Handling-Event Reconstruction from Multimodal Sensor Data  
**Evidence class:** SYNTHETIC_ONLY  
**Scientific gate:** HOLD  
**Journal readiness:** NOT ESTABLISHED  
**Physical / real-world validation:** NOT PERFORMED

## 1. Provenance and integrity

The execution produced 10 independent synthetic seeds: `8901, 18901, 28901, 38901, 48901, 58901, 68901, 78901, 88901, 98901`. Each seed contains 600 trajectories with 120 frames per trajectory (50 ms sampling). Total: **6,000 trajectories and 720,000 frames**.

Each seed used trajectory-disjoint partitions of 420 train, 90 validation and 90 test trajectories. All ten split-leakage checks reported PASS. This verifies the recorded partition contract only; it does not prove physical independence or simulator fidelity.

Evidence JSON filename: `PUI89_N01_Temporal_10Seed_Evidence_20270102.json`  
Evidence JSON SHA-256: `8f636708a88c327ee56685ec4c9eacad455de1e9beb6421d65cd9d7f04f420ab`  
Evaluation source: `research_tools/n01_temporal_10seed_eval.py` (archived in this branch).  
Original working-copy evaluator SHA-256: `a549543761c6fa3e34406ab0fd3c7e836d703218fb5718a438e7763b9321591e`.

The ten per-seed dataset SHA-256 values are retained in the JSON evidence artifact; this report does not replace the raw trajectory datasets or their manifests.

## 2. Aggregate results

| Metric | Mean | Sample SD | 95% seed-level t interval |
|---|---:|---:|---:|
| Nearest-centroid accuracy | 0.97667 | 0.01772 | 0.96399–0.98935 |
| Nearest-centroid macro-F1 | 0.97505 | 0.02045 | 0.96042–0.98968 |
| Gaussian Naive Bayes accuracy | 1.00000 | 0.00000 | 1.00000–1.00000 |
| Gaussian Naive Bayes macro-F1 | 1.00000 | 0.00000 | 1.00000–1.00000 |
| Majority accuracy | 0.15889 | 0.03554 | 0.13346–0.18432 |
| Negative-control mean accuracy | 0.16683 | 0.02310 | 0.15031–0.18336 |
| Frame precision | 1.00000 | 0.00000 | 1.00000–1.00000 |
| Frame recall | 0.77733 | 0.01721 | 0.76502–0.78964 |
| Frame F1 | 0.87462 | 0.01098 | 0.86676–0.88247 |
| Event-sequence detection recall | 1.00000 | 0.00000 | 1.00000–1.00000 |
| Onset MAE (s) | 0.04505 | 0.00517 | 0.04136–0.04875 |
| Offset MAE (s) | 0.06548 | 0.00425 | 0.06244–0.06852 |
| Noise stress accuracy, sigma 0.25 | 0.98111 | 0.01576 | 0.96984–0.99238 |
| Noise stress accuracy, sigma 0.50 | 0.95556 | 0.02283 | 0.93922–0.97189 |
| Noise stress accuracy, sigma 1.00 | 0.89667 | 0.03851 | 0.86912–0.92421 |
| Global +1 SD feature shift accuracy | 0.81778 | 0.04294 | 0.78706–0.84849 |

## 3. Per-seed record

| Seed | Nearest-centroid accuracy | Macro-F1 | Frame F1 | Frame recall | Onset MAE (s) | Offset MAE (s) | Negative control |
|---:|---:|---:|---:|---:|---:|---:|---|
| 8901 | 0.9444 | 0.9367 | 0.8655 | 0.7629 | 0.0433 | 0.0607 | PASS |
| 18901 | 1.0000 | 1.0000 | 0.8663 | 0.7641 | 0.0493 | 0.0669 | HOLD |
| 28901 | 0.9667 | 0.9636 | 0.8846 | 0.7932 | 0.0409 | 0.0636 | PASS |
| 38901 | 0.9778 | 0.9777 | 0.8768 | 0.7806 | 0.0456 | 0.0619 | PASS |
| 48901 | 0.9889 | 0.9876 | 0.8864 | 0.7960 | 0.0403 | 0.0653 | PASS |
| 58901 | 0.9556 | 0.9521 | 0.8790 | 0.7841 | 0.0435 | 0.0649 | PASS |
| 68901 | 0.9667 | 0.9624 | 0.8807 | 0.7868 | 0.0437 | 0.0620 | PASS |
| 78901 | 0.9889 | 0.9882 | 0.8712 | 0.7718 | 0.0472 | 0.0674 | PASS |
| 88901 | 0.9889 | 0.9915 | 0.8841 | 0.7923 | 0.0397 | 0.0664 | PASS |
| 98901 | 0.9889 | 0.9907 | 0.8516 | 0.7415 | 0.0569 | 0.0757 | PASS |

## 4. Interpretation and unresolved scientific defects

1. **Negative control:** only 9/10 seeds passed the configured permutation gate. Seed 18901 remains HOLD; the aggregate result cannot be called a PASS.
2. **Synthetic shortcut risk:** Gaussian Naive Bayes achieved 100% accuracy and macro-F1 in every seed. This is a strong warning that the deterministic event-conditioned generator may encode easily separable class templates or shortcuts.
3. **Frame detector:** the 0.25 threshold is a synthetic proxy threshold, not calibrated to physical luggage sensors. Frame precision/recall and onset/offset errors are conditional on this generator.
4. **Generator dependence:** the same deterministic simulator defines event labels and generates observations. No independently implemented reference simulator or measured luggage data is available.
5. **Unmeasured requirements:** event ordering under overlapping events, calibrated clock drift, payload-band generalization, shell/wheel dynamics, physical contact-force calibration, damage labels, false alarms per hour, and calibrated uncertainty remain unverified.
6. **Statistics:** reported intervals summarize variation across ten seeds. They do not replace independent physical replications, paired model comparisons, effect-size analysis, or a frozen confirmatory protocol.

## 5. Required next repairs

- Diagnose the failed negative-control seed and retain the failure record.
- Audit event-feature dependence and remove generator-specific shortcuts.
- Introduce independent variation in payload, orientation, surface, contact dynamics, shell response, event duration, overlap and sensor clock faults.
- Implement an independently coded simulator/reference and compare on frozen trajectory-disjoint and factor-held-out tests.
- Add IMU-only, contact-only, late-fusion, threshold and temporal sequence baselines on identical splits.
- Calibrate thresholds and uncertainty using validation data only; report interval IoU, event-order accuracy, false alarms per hour and risk/coverage.
- Keep physical validation and damage inference out of claims until measured reference data exists.

## 6. Gate decision

**N01 disposition: C — SCIENTIFIC HOLD.** The ten-seed experiment is a meaningful improvement over the prior static-feature-only baseline, but it does not establish Q1 submission readiness, novelty, physical validity or generalization. The manuscript has been updated to reflect the measured synthetic results and the remaining limitations.