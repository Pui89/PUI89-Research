> **N02 SCOPE SUPERSESSION — 19 December 2026:** This document preserves earlier 12-topic planning content. Any previous N02 mapping, title, method, baseline or product assignment in this file is historical and is superseded. The proposed current AI NOMAD N02 is **Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage**, defined in [the N02 research charter](PUI89_NOMAD_N02_THERMAL_MODEL_RESIDUAL_RESEARCH_CHARTER_20261219.md) and [the proposed 12-topic registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md). N02 remains G1 NOVELTY HOLD / NOT ESTABLISHED; no Novelty PASS is claimed.
>
> **Authority:** use the 19 December 2026 proposed registry and N02 charter for the replacement scope. This notice does not convert historical methods or results into evidence for the new N02.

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
| C01 | Visual nuisance robustness, temporal consistency and abstention | Macro-F1 and selective risk |
| C02 | Propagated detection/depth/calibration uncertainty for 3D localization | 3D centre error |
| S01 | Robot/gait-conditioned traversability and false-safe control | False-safe rate |
| S02 | Balance-loss forecasting separated from recovery-state estimation | Event recall at fixed false-alarm budget |
| H01 | Identity-free perception and privacy-utility trade-off | Task utility under privacy-leakage ceiling |
| H02 | Evidence-gated safe-hold separated from path planning | False-safe-go rate |
| N01 | Physics-defined wheel slip under terrain/payload shift | Slip MAE/RMSE |
| N02 | Route-segment mobility-failure prediction beyond slip estimation | Failure recall and lead time |
| V01 | Multimodal temporal road-hazard world-state prediction | Hazard recall and warning lead time |
| V02 | Evidence sufficiency and counterfactual challenge for warnings | Unsupported-alert rate at fixed recall floor |
| M01 | Local road-referenced flood-depth estimation | Depth MAE/RMSE and false-safe rate |
| M02 | Action-conditioned physics-residual world model with OOD envelope | Multi-horizon state RMSE |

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
- S01 predicts terrain traversability for a robot/gait; S02 forecasts robot balance-loss and recovery state.
- N01 estimates continuous wheel slip; N02 predicts route-segment mobility failure and must show incremental value beyond N01.
- H01 studies identity-free occupancy/privacy; H02 studies dynamic navigation conflict and safe-hold.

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
