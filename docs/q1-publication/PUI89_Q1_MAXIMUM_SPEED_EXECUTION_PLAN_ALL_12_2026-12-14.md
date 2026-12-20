# PUI89 Q1 Maximum-Speed Execution Plan — All 12 proposed topics

**Decision:** Founder-approved Strategy A — MAXIMUM Q1 SPEED  
**Approval date:** 2026-12-14  
**Implementation status:** IMPLEMENTED (this execution-plan document on a non-main branch)  
**Research status:** Topic-specific literature screening, rights clearance, experiments and manuscript readiness remain separate and must not be inferred from this document.

## 1. Founder directive

Execute all 12 canonical research topics in parallel. Preserve the approved research questions, product boundaries, evidence requirements and publication-integrity rules in the canonical [12-topic framework](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md).

Strategy A changes the **work scheduling policy**, not the scientific scope or evidence standard:

- Run independent literature, method-design, data-rights, baseline-engineering and manuscript-structure tasks concurrently across all 12 proposed topics.
- Do not wait for all 12 studies to finish before submitting a paper.
- Advance and submit each paper independently as soon as that paper passes every applicable publication gate.
- Reuse Shared AI Core infrastructure without pooling product-specific evidence or erasing topic-specific validation.
- Keep blocked data, models and hardware isolated; continue unaffected work.
- No claim of novelty, training, test results, validation, Q1 quartile or acceptance without its own evidence.

**No guarantee:** Q1 acceptance cannot be guaranteed. Editorial fit, novelty, evidence quality, reviewer assessment and the journal's current category all affect the outcome.

## 2. Canonical 12-topic execution matrix

The IDs and approved study boundaries below follow the canonical topic framework. Proposed method upgrades are hypotheses to screen against current literature; they are not claims of novelty or adopted model choices.

| ID | Product / approved study | Method upgrade to investigate | Critical independent evidence |
|---|---|---|---|
| C01 | Coconut — Automatic Coconut Appearance-Group Classification under Visual Variations | Four observable exterior-appearance groups; measurable appearance rules; visual nuisance robustness and UNKNOWN | Rights-cleared media; generator/appearance parameters; traceable colour/texture references where available |
| C02 | Coconut — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | Multi-view geometry; explicit occlusion; uncertainty propagation from calibration and projection to 3D localization | Calibrated camera geometry; known 3D reference; independent pose/range measurements |
| S01 | Sentinel — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | Terrain geometry and physical factors conditioned on declared quadruped configuration/gait; calibrated abstention | Terrain mesh/heightfield, contact/support state, declared robot configuration and independent controlled outcomes |
| S02 | Sentinel — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | Physics-guided vibration-source attribution; independent terrain/contact and robot-fault interventions | Synchronized IMU/dynamics, simulator component signals, injected fault states and independent reference |
| H01 | AI HOME — Privacy-Preserving Identity-Free Occupancy Estimation | Identity-free occupancy representation; privacy threat model and leakage/utility evaluation | Anonymous occupancy scenes, sensor-state records and explicit privacy leakage test protocol |
| H02 | AI HOME — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | Hazard-specific multimodal evidence fusion, sensor-fault detection and UNKNOWN/abstention | Hazard/event simulator states, sensor response/fault models, timestamps and contradictory-evidence cases |
| N01 | AI NOMAD — Luggage Handling-Event Reconstruction from Multimodal Sensor Data | Rigid-body event sequences; synchronized inertial/contact telemetry; event-boundary uncertainty | Simulator event/contact/impulse states, synchronized IMU/contact streams, payload/orientation records |
| N02 | AI NOMAD — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | Transient healthy thermal reference, residual diagnosis, workload/ambient conditioning and energy-aware fan/load control | Thermal RC assumptions, workload/ambient/fan telemetry, injected cooling/sensor faults and energy/temperature traces |
| V01 | AI Global SUV — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | Road/water geometry estimation and hazard perception under weather/visibility degradation | Road/water geometry, camera calibration, sensor-quality metadata and independently measured depth where claimed |
| V02 | AI Global SUV — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | Event-time fusion; observation-age/fault-aware risk estimation and justified abstention | Timestamped modality records, injected jitter/dropout/calibration faults and latent vehicle/hazard state |
| M01 | Step-Through Scooter — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | Rider-view road-reference geometry and metric water-depth uncertainty | Safe rider-view scenes, camera pose, road/water geometry and independent measured depth reference |
| M02 | Step-Through Scooter — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | Two-wheel dynamics envelope; physics-guided instability/fault attribution and UNKNOWN under missing sensors | Declared vehicle/rider state, road disturbance, IMU/wheel sensor faults and simulator state reference |

### Topic-specific boundaries that must not change

- **C01:** Four operational groups of observable external appearance only. Do not claim biological maturity, internal quality, cultivar or harvest readiness.
- **C02:** Non-climbing crane-like harvest-target localization; no physical harvesting-performance claim from offline perception alone.
- **S01:** Robot-conditioned terrain traversability. **S02:** terrain-induced vibration versus robot/system anomaly attribution. No narcotics, X-ray or forensic-spectral scope.
- **H01/H02:** Identity-free occupancy and sensor-fault-aware home-hazard evidence assessment; no face identification, resident profiling, enforcement or private-room surveillance.
- **N01:** Luggage handling-event reconstruction. **N02:** thermal-model-residual cooling-degradation detection and energy-aware control. Keep these distinct from wheel–terrain mobility topics.
- **V01/V02:** Road/water-hazard perception and asynchronous multimodal risk estimation with fault-aware abstention; advisory research only, no autonomous steering, throttle or braking claims.
- **M01:** Rider-view floodwater depth and two-wheel hazard assessment. **M02:** physics-guided two-wheel stability anomaly detection under sensor faults. Advisory research only; no autonomous control or riding-safety certification.

## 3. Parallel work packages

Each topic receives its own work record. The following packages run concurrently wherever dependencies allow.

| Package | Deliverable for each topic | Exit condition |
|---|---|---|
| WP1 — Literature & novelty | Search log; recent-paper matrix; closest-work comparison; claim-to-source map | Gap is defensible and novelty remains explicitly provisional until independent review |
| WP2 — Data & rights | Asset/source register; exact licence and commercial-ML permission; provenance, privacy and origin checks | Only assets cleared for the exact intended use enter an approved dataset manifest |
| WP3 — Ground truth | Label/evidence specification; measurement provenance; UNKNOWN rules | Each target is independently measurable or the claim is narrowed; no pseudo-label ground truth |
| WP4 — Method & baselines | Reproducible method specification; simple and strong baselines; compute profile | Baselines and proposed method can be compared fairly on the same frozen protocol |
| WP5 — Evaluation protocol | Grouped split; primary endpoint; metrics; sample-size/precision rationale; statistical plan | Protocol is versioned/frozen before final test-set access |
| WP6 — Implementation & tests | Local/offline pipeline, version pins, tests and logs | Tests actually executed and recorded; implementation is not confused with model validation |
| WP7 — Experiments | Baseline, proposed method, ablations, robustness, OOD and resource results | Raw outputs, seeds, configs, failures and deviations retained |
| WP8 — Manuscript | Structured manuscript, figures generated from results, limitations and claim-to-evidence matrix | Every empirical claim traces to a retained result |
| WP9 — Journal fit | Scope match, current quartile/category verification, author instructions and checklist | Current authoritative journal evidence and complete submission package |

## 4. Automatic-label and evidence rules

These rules apply to all 12 proposed topics and supersede any generic workflow that would rely on manual annotation or pseudo-labels:

1. **Zero human annotation:** no manual boxes, masks, frame-by-frame classifications or hand-labelled training targets.
2. **Zero pseudo-label ground truth:** model predictions, clustering outputs, teacher outputs and self-training predictions are not ground truth.
3. **Permitted automatic evidence:** deterministic rules, directly measured sensor signals, calibrated geometry, physical constraints, traceable metadata and independently measured references.
4. **Unknown is valid:** when independent evidence is insufficient, emit UNKNOWN/ABSTAIN or narrow the claim; do not force a label.
5. **Synthetic/simulation separation:** synthetic labels may test software or simulation behaviour, but must remain identified as synthetic/simulated and cannot substantiate real-world performance.
6. **No unsupported accuracy:** without independent reference labels, report only defensible properties such as repeatability, consistency, calibration against available references or engineering behaviour—not classification accuracy.
7. **Rights gate:** free access is not a licence. Commercial AI/ML training, adaptation, redistribution, privacy, provenance and publication rights must be checked at asset level.
8. **Technology origin/control:** retain the PUI89 restriction on China-origin or China-controlled non-media technology resources. Real media may originate in any country, including China, under the separate asset-level rights and privacy policy.
9. **Cost and execution:** free/local/offline by default; no paid API, cloud GPU, subscription, purchase, Kaggle or unapproved GitHub Actions.
10. **Physical safety:** no unapproved field capture, public-space robot operation, dangerous flood riding or physical trials.

## 5. Shared AI Core reuse contract

Shared AI Core is common infrastructure, not a seventh product and not a pooled dataset.

Reuse where suitable and version-pin:

- Observation, WorldState, ActionProposal and FailureReport contracts.
- Evidence Passport / claim-to-evidence references.
- Dataset manifest, integrity and leakage checks.
- Experiment record schema and reproducibility metadata.
- CPU-first benchmark harness and resource measurement.
- Uncertainty, calibration, OOD, abstention and failure reporting utilities.
- Offline validators and synthetic conformance fixtures.

Every paper still owns its task definition, dataset manifest, split, ground-truth basis, baselines, metrics, analysis and limitations. Shared infrastructure tests do not establish model performance or physical validation.

## 6. Q1 paper release gate

A paper may move to submission only when all applicable gates below are independently recorded as PASS. A gate may be BLOCKED or NOT ASSESSED; do not average away a critical failure.

| Gate | Required evidence |
|---|---|
| G1 — Scope | Approved topic scope unchanged; research question and unit of analysis explicit |
| G2 — Literature | Search reproducible; closest prior work compared; contribution defensible; independent novelty review recorded |
| G3 — Rights / ethics | Data, model, code, privacy, consent, ethics and publication permissions cleared for intended use |
| G4 — Ground truth | Independent reference or defensible measurement basis; UNKNOWN policy; no pseudo-label ground truth |
| G5 — Protocol | Frozen splits, baselines, endpoints, sample-size/precision rationale and statistical plan |
| G6 — Reproducibility | Pinned code/model/data revisions, hardware/runtime, seeds, logs and experiment records |
| G7 — Results | Baselines, proposed method, ablations, robustness/OOD, uncertainty and failure analysis complete |
| G8 — Statistics | Effect sizes and uncertainty intervals; appropriate grouped/paired analyses; multiple-comparison handling where relevant |
| G9 — Claims | Claim-to-evidence matrix; simulation/real evidence separated; limitations and negative findings disclosed |
| G10 — Independent review | Scientific and methodological review completed; author contributions and conflicts disclosed |
| G11 — Journal fit | Journal scope and author instructions checked; Q1 quartile verified in an authoritative current database for the relevant subject category/year |
| G12 — Submission package | Manuscript, figures, supplements, ethics/data statements, references and journal checklist complete |

Q1 is a target classification, not a promise of acceptance. Quartiles are category- and year-dependent; record the database, category, year and verification date. Recheck immediately before submission.

## 7. Parallel scheduling and submission policy

- All 12 proposed topics enter WP1–WP5 concurrently.
- WP6–WP8 begin as soon as each topic has a lawful, technically feasible path; blocked data must not stop unrelated topics.
- A topic may submit as soon as it passes G1–G12. It does not wait for the other 11.
- Prioritise the next task by expected evidence gain, unblock value and reproducibility—not by ease of producing a positive result.
- Report negative or null findings honestly. Do not suppress a paper's result to protect the Q1 target.
- Do not split one study into minimally publishable fragments merely to increase paper count.

### Initial execution board

All topic-level tasks start as **NOT ASSESSED** until repository evidence is inspected and the work is actually performed. This plan's creation does not mark literature review, rights clearance, implementation, experiments or validation complete.

| Topic | WP1 Literature | WP2 Rights | WP3 Ground truth | WP4 Method | Experiments | Manuscript |
|---|---|---|---|---|---|---|
| C01 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | SPECIFIED | NOT RUN | NOT READY |
| C02 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | SPECIFIED | NOT RUN | NOT READY |
| S01 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | SPECIFIED | NOT RUN | NOT READY |
| S02 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | SPECIFIED | NOT RUN | NOT READY |
| H01 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | SPECIFIED | NOT RUN | NOT READY |
| H02 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | SPECIFIED | NOT RUN | NOT READY |
| N01 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | SPECIFIED | NOT RUN | NOT READY |
| V01 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | SPECIFIED | NOT RUN | NOT READY |
| V02 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | SPECIFIED | NOT RUN | NOT READY |
| M01 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | SPECIFIED | NOT RUN | NOT READY |
| M02 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | SPECIFIED | NOT RUN | NOT READY |

## 8. Required reporting format

Every progress update must state:

- Topic ID and work package.
- Status: PROPOSED, SPECIFIED, IMPLEMENTED, TESTED, VALIDATED or BLOCKED; use NOT RUN/NOT ASSESSED where appropriate.
- Artifact path or evidence reference.
- Exact command/method and environment for any test.
- Result, failure or blocker.
- Next action and dependency.
- Whether the result is synthetic, simulated, estimated or measured.

Never infer completion from a plan, code review, branch, commit or pull request.

## 9. Repository change control

This document is prepared on a dedicated non-main branch. Do not edit the default branch, merge, release, deploy, publish or initiate external commitments. A Draft PR may be opened only under the applicable explicit Founder approval. No GitHub Actions workflow is added or triggered by this plan.

## 10. Next execution sequence

1. Reconcile each topic against the canonical framework and latest topic-specific decisions.
2. Run parallel literature searches and build closest-work matrices for C01–M02.
3. Audit existing data/model candidate registers against current Founder rules; preserve HOLD where evidence is incomplete.
4. Freeze a topic-specific measurement/ground-truth specification and protocol for each feasible study.
5. Implement/execute free local baselines and software tests only with permitted resources.
6. Produce per-topic evidence reports and manuscript skeletons; keep all empirical results empty until experiments produce them.
7. Advance each paper independently through G1–G12.

**North Star:** Twelve distinct, defensible studies; one reusable Shared AI Core; parallel execution; evidence before claims; submit independently when ready.
