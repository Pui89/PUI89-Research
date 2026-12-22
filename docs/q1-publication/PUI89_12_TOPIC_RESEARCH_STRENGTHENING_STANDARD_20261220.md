# PUI89 — 12-Topic Research Strengthening Standard

**Date:** 20 December 2026  
**Status:** DOCUMENTED / PROPOSED — research-design standard only  
**Scope:** All 12 active topics in `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`  
**Purpose:** Strengthen scientific validity, reliability, robustness, reproducibility and practical relevance without silently changing any canonical research question.

## 1. Decision and evidence boundary

Adopt the principles in this document as a common design and manuscript-quality standard for the 12 research topics. Apply each principle only where scientifically relevant; do not add a technique merely to make a paper appear more complex.

This standard is not evidence that any method has been implemented, any dataset has been rights-approved, any model has been trained, any experiment has been run, or any topic has passed novelty review. All topic titles and scientific scope remain governed by the canonical registry. All 12 remain research candidates; existing Novelty/G1 HOLD decisions are unchanged.

A Q1 journal does not require a separate external “Novelty PASS certificate”. However, a manuscript must make a defensible contribution, engage fairly with closest prior work, and provide evidence adequate for peer review. Journal quartile is a journal-level metric, not proof of an individual paper's quality.

## 2. Eight strengthening dimensions

| Dimension | Research-strengthening requirement | Example evidence / metrics |
|---|---|---|
| Trustworthy and uncertainty-aware AI | Calibrate confidence; represent insufficient, contradictory or invalid evidence explicitly as UNKNOWN; permit abstention where appropriate. | ECE, Brier score, reliability diagrams, risk–coverage, selective risk, UNKNOWN detection performance. |
| Robustness and generalization | Test declared distribution shifts and unseen conditions, not only random in-distribution splits. | Grouped OOD test sets, worst-group performance, generalization gap, corruption/fault stress curves. |
| Sensor-fault awareness | Inject or model dropout, bias, drift, delay, stale timestamps, saturation and cross-modal disagreement where relevant. | Fault detection precision/recall, false alarm rate, detection delay, graceful-degradation performance. |
| Evidence-based explanation | Link outputs to observable input evidence and test whether explanations remain faithful and stable. | Evidence localization/consistency, perturbation faithfulness, explanation stability; avoid unsupported causal claims. |
| Counterfactual and causal testing | Change one controlled causal factor at a time, with matched counterfactual conditions and explicit confounder controls. | Attribution accuracy, counterfactual consistency, intervention sensitivity, falsification tests. |
| Edge efficiency and resource awareness | Evaluate computational feasibility under a declared target budget; do not claim real-time or low-power without measurement. | Latency distribution, peak RAM, model size, throughput, energy per inference where measurable. |
| Reproducible synthetic-to-physical pathway | Generate deterministic ground truth from geometry, simulator state, physics, sensor measurements and deterministic rules; separate evidence domains. | Seeds/configuration manifests, SHA-256, code/parameter disclosure, independent splits, synthetic-to-physical gap when physical data later exists. |
| Privacy, safety and fail-safe behavior | Minimize sensitive data, define system boundaries, expose uncertainty and specify safe abstention/fallback behavior. | Privacy leakage tests where applicable, false-safe rate, abstention correctness, failure-mode coverage. |

### 2.1 Common rules

1. No human annotation, manual label correction or pseudo-labels. Use only approved deterministic ground-truth sources: synthetic geometry, simulator state, physics, sensor measurements, deterministic rules and metadata.
2. AI predictions are not ground truth. Unsupported states remain UNKNOWN.
3. Keep synthetic, simulated, bench and physical results in separate tables and claims. Synthetic success is not physical validation.
4. Use independent, grouped splits that prevent leakage across scenes, objects, sessions, subjects, environments, configurations or time sequences as applicable.
5. Compare against strong, task-appropriate baselines under matched data, compute and sensor budgets. Include simple baselines as well as established competitive methods.
6. Use ablations to isolate the contribution of each proposed mechanism. Do not attribute gains to a component unless the ablation supports that conclusion.
7. Predefine primary metrics, acceptance criteria and failure/rejection conditions before examining final test results.
8. Report negative results, confidence intervals or variability, failure cases, computational cost and limitations.
9. A metric is selected only if it measures the research claim. Do not maximize metric count.
10. Do not claim causality, safety, real-time performance, privacy compliance, generalization or physical readiness beyond the evidence.

## 3. Topic-specific strengthening plan

The following additions strengthen each canonical topic without changing its title or scope.

| ID | Priority strengthening | Required stress / counterfactual conditions | Core evaluation evidence |
|---|---|---|---|
| C01 | Appearance-group consistency and calibrated UNKNOWN under visual shifts. | Independently vary illumination, viewpoint, surface appearance, partial occlusion and rendering conditions; include ambiguous appearances. | Macro-F1, per-group precision/recall, calibration, UNKNOWN performance, worst-condition performance; grouped unseen-scene split. |
| C02 | Propagate geometric uncertainty from calibration and depth to 3D target localization. | Vary occlusion fraction, camera pose/calibration error, range, view count and missing depth. | 3D position error, uncertainty coverage/calibration, localization success by occlusion group, failure/UNKNOWN rate; compare single-view, multi-view and geometry baselines. |
| S01 | Condition traversability on declared robot morphology, gait and operating envelope; calibrate abstention. | Hold out terrain families, slope/roughness/contact conditions, robot configurations and gait limits. | Traversability discrimination, calibration, risk–coverage, false-traversable rate and worst-terrain performance; compare terrain-only and robot-conditioned baselines. |
| S02 | Separate external terrain excitation from internal robot/system anomalies using physics-informed causal interventions. | Independently vary terrain contact/excitation, injected actuator/structural anomalies, speed/load and sensor faults; include matched cases with similar vibration spectra but different causes. | Source-attribution confusion matrix, detection delay, false alarms, attribution confidence/calibration and robustness to unseen terrain/fault combinations. |
| H01 | Measure the privacy–utility trade-off for identity-free occupancy estimation. | Vary occupancy density, occlusion, room layout, sensor sparsity and environmental changes; test whether identity can be inferred from retained representations. | Occupancy precision/recall, calibration, layout-transfer gap and privacy leakage/adversary performance; do not introduce identity recognition as a task. |
| H02 | Explicitly assess three evidence states: supported hazard, supported no-hazard and UNKNOWN. | Independently inject sensor dropout, bias, delay, stale data and contradictory modalities while varying hazard state. | Hazard recall, false-safe rate, false alarms, UNKNOWN detection, risk–coverage and evidence consistency; compare forced-binary fusion. |
| N01 | Reconstruct event boundaries with pose/contact context and quantified temporal uncertainty. | Vary payload, orientation, handling sequence, contact surface, impact profile, sensor alignment and missing samples. | Event detection F1, boundary-time error, event-sequence accuracy, impact-exposure estimation error and calibration; compare inertial-only with contact-/pose-aware methods. |
| N02 | Separate cooling degradation from normal workload and ambient thermal variation using workload-/ambient-conditioned thermal residuals. | Independently vary workload, ambient boundary conditions, cooling-path degradation and temperature-sensor faults. | Fault confusion, detection delay, false alarms, peak-temperature/constraint violations, fan energy/duty and compute-throttling trade-off; compare threshold, rate-of-rise, thermal-observer and residual baselines. |
| V01 | Estimate road/water geometry with calibrated uncertainty under adverse visibility. | Vary water surface, road profile, reflections, weather/visibility, camera pose and partial visual obstruction. | Geometry/depth error, hazard recall, calibration, worst-condition performance and UNKNOWN rate; compare segmentation-only and geometry-aware baselines. |
| V02 | Model event-time evidence age and timestamp uncertainty, with fault-aware abstention. | Inject timestamp jitter, stale observations, asynchronous arrival, dropout, calibration drift and cross-sensor contradiction. | Risk calibration, risk–coverage, false-safe rate, stale-data rejection, detection latency and performance by modality availability; compare arrival-time and event-time fusion. |
| M01 | Propagate rider-view camera-pose and road-reference uncertainty into floodwater-depth estimates. | Vary camera pitch/height, road geometry, water surface/reflection, visibility and vehicle motion. | Depth MAE/RMSE, uncertainty coverage, hazard-envelope classification, worst-condition performance and UNKNOWN rate; compare generic segmentation and monocular-depth baselines. |
| M02 | Attribute two-wheel instability separately from road disturbance and sensor faults within a declared dynamics envelope. | Independently vary road excitation, incipient instability, speed/load/vehicle parameters and IMU bias/drift/dropout. | Anomaly detection and attribution performance, lead time, false alarms, calibration and worst-case robustness; compare generic IMU anomaly detection and physics-free baselines. |

## 4. Minimum experiment architecture for each manuscript

Each topic-specific protocol should contain:

1. **Claim and hypothesis:** one primary measurable contribution, declared operating envelope and falsifiable rejection condition.
2. **Ground-truth contract:** exact deterministic source, label-generation rules, UNKNOWN conditions and provenance.
3. **Data split contract:** train/validation/test separation by the relevant independent unit; no near-duplicate or temporal leakage.
4. **Baseline ladder:** simple heuristic/statistical baseline, established task baseline and a competitive current method where licensing and compute permit.
5. **Ablations:** remove each claimed mechanism individually; keep data, compute and tuning budgets comparable.
6. **Stress tests:** controlled distribution shifts, sensor faults and boundary cases appropriate to the topic.
7. **Uncertainty/abstention:** calibration and selective prediction when confidence or insufficient evidence is part of the claim.
8. **Efficiency:** measure resource use on a declared hardware/software target; if target hardware is unavailable, report desktop measurements and mark embedded deployment NOT TESTED.
9. **Reproducibility package:** code/version, environment, parameters, seeds, data manifests, SHA-256, split definitions, metric scripts and logs.
10. **Evidence-domain statement:** label every result SYNTHETIC, SIMULATED, BENCH or PHYSICAL and restrict claims accordingly.

## 5. Manuscript and Q1 submission quality controls

- Explain the problem and contribution in task-specific terms; do not use a new model name or sensor combination as the novelty argument.
- State the closest prior work and distinguish the proposed contribution claim by claim.
- Report the strongest fair baselines, ablations, uncertainty, robustness and limitations.
- Avoid unsupported “first”, “state-of-the-art”, “real-time”, “safe”, “privacy-preserving” or “energy-efficient” claims.
- Select journals by scope and current verified JCR category/year, alongside review speed, publication route/APC and article type. Do not select by Impact Factor alone.
- A Q1 target is an objective, not an acceptance forecast or guarantee. A paper may be submitted without a separate novelty certificate, but it must still satisfy the journal's novelty and evidence expectations.

## 6. Implementation status and gates

| Work item | Status |
|---|---|
| Common strengthening standard documented | DOCUMENTED |
| Topic-specific strengthening plan for 12 topics | DOCUMENTED |
| Canonical titles/scopes changed | NO |
| Protocols synchronized with this standard | NOT YET IMPLEMENTED |
| Baselines selected and justified per topic | NOT YET VERIFIED |
| Hypotheses and rejection thresholds preregistered | NOT YET IMPLEMENTED |
| Dataset rights/provenance approved | PENDING / TOPIC-DATASET SPECIFIC |
| Models implemented/trained | NOT ESTABLISHED BY THIS DOCUMENT |
| Experiments executed | NOT ESTABLISHED BY THIS DOCUMENT |
| Independent validation | NOT ESTABLISHED |
| Novelty/G1 | HOLD unless a separate evidence-backed decision changes it |
| Q1 publication | TARGET; not achieved or guaranteed |

## 7. Change control

This is a companion research standard. The canonical registry remains the sole authority for topic IDs, titles, product mapping, scientific scope, ground-truth source and explicit boundaries. Any proposed scientific scope change requires explicit Founder approval and synchronized registry/protocol updates.

**Final status:** DOCUMENTED / PROPOSED. This document improves research planning; it does not establish novelty, implementation, training, testing, validation, product readiness or publication.
