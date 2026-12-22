# PUI89 — All-12 Q1 Submission Readiness Alignment Batch

**Date:** 20 December 2026  
**Status:** IMPLEMENTED AS DOSSIER / GOVERNANCE ALIGNMENT; NOT SUBMISSION-READY  
**Authority:** [Canonical 12-Topic Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md)

## Implemented in this branch

- Reconciles the product and title fields for all 12 machine-readable Q1 dossiers against the canonical registry.
- Adds a fail-closed validator that checks exact canonical product/title alignment, not merely topic-ID coverage.
- Adds a regression test proving that a stale topic title is rejected.
- This batch does **not** certify that every legacy question, novelty statement, baseline, GT description or metric in the dossier is fully scope-aligned. Those fields require a separate protocol-to-dossier review before scientific use.
- Preserves the current Q1 gate as BLOCKED_UNTIL_EVIDENCE_COMPLETE, the no-human-annotation/no-pseudo-label rule, and separation of synthetic, simulator and physical evidence.

## Coverage

| ID | Canonical research scope | Primary evaluation target |
|---|---|---|
| C01 | Observable coconut appearance-group classification under visual variations | Macro-F1 and selective risk |
| C02 | Occlusion-aware 3D coconut localization and geometric reconstruction | 3D localization error |
| S01 | Robot-conditioned terrain traversability with uncertainty | False-safe rate at fixed recall/coverage |
| S02 | Physics-guided separation of terrain vibration and robot anomalies | Source-attribution error and false attribution |
| H01 | Privacy-preserving identity-free occupancy estimation | Occupancy utility under privacy-leakage ceiling |
| H02 | Sensor-fault-aware multimodal home hazard evidence assessment | False-safe rate and risk-coverage |
| N01 | Multimodal luggage handling-event reconstruction | Event F1 and event-time error |
| N02 | Thermal-model-residual cooling-degradation detection and energy-aware control | Detection delay/false alarms under thermal constraints |
| V01 | Vehicle-centric road and water-hazard perception under adverse conditions | Hazard recall/false alerts and warning lead time |
| V02 | Asynchronous multimodal vehicle risk with fault-aware abstention | Calibration and false-safe rate at fixed coverage |
| M01 | Rider-view floodwater depth and two-wheel mobility hazard assessment | Depth error and false-safe rate |
| M02 | Physics-guided two-wheel stability anomaly detection under sensor faults | Instability recall, false alarms and warning lead time |

## Release gates — all remain open

| Gate | Evidence required | Current status |
|---|---|---|
| G1 novelty | Reproducible literature search, closest-work claim matrix, claim-level patent review, independent second pass | HOLD for all 12; N02 particularly high collision risk |
| G2 method | Frozen hypotheses, protocol, primary endpoint, independent GT design and statistical plan | Legacy dossier fields require full protocol alignment review; NOT YET VERIFIED |
| G3 rights/data | Exact-asset commercial-use and AI-training rights, provenance, privacy, origin and SHA-256 | NOT YET VERIFIED |
| G4 implementation | Executable generator/validator, configuration, local run instructions and dependencies | Mixed repository coverage; no full runtime verification in this batch |
| G5 experiments | Repeated seeds, grouped splits, baselines, ablations, OOD/fault/counterfactual tests, locked test, uncertainty and failures | NOT RUN / NOT YET VERIFIED |
| G6 independent validation | Independent implementation/reference separate from label-generation path | NOT YET VERIFIED |
| G7 manuscript | Actual results, claims-to-evidence mapping, reproducibility artifacts, limitations and independent scientific review | NOT READY |
| G8 journal | Current JCR/Scopus category/quartile, scope, peer review, article type, page/word limits and every mandatory charge | NOT VERIFIED; $0 route required |

**Decision:** no topic is declared Q1-submission-ready by this batch. A complete dossier is a plan, not evidence of novelty, lawful data use, executed experiments, validation or manuscript results. Each paper can be released independently only after its own gates pass.

No GitHub Actions, paid service, cloud/GPU, dataset download, merge or deployment was initiated. Tests were updated but not run.