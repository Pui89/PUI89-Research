> **N02 SCOPE SUPERSESSION — 19 December 2026:** This document preserves earlier 12-topic planning content. Any previous N02 mapping, title, method, baseline or product assignment in this file is historical and is superseded. The proposed current AI NOMAD N02 is **Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage**, defined in [the N02 research charter](PUI89_NOMAD_N02_THERMAL_MODEL_RESIDUAL_RESEARCH_CHARTER_20261219.md) and [the proposed 12-topic registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md). N02 remains G1 NOVELTY HOLD / NOT ESTABLISHED; no Novelty PASS is claimed.
>
> **Authority:** use the 19 December 2026 proposed registry and N02 charter for the replacement scope. This notice does not convert historical methods or results into evidence for the new N02.

---

# PUI89 Q1 Maximum-Speed Execution Plan — All 11 active topics

**Decision:** Founder-approved Strategy A — MAXIMUM Q1 SPEED  
**Approval date:** 2026-12-14  
**Implementation status:** IMPLEMENTED (this execution-plan document on a non-main branch)  
**Research status:** Topic-specific literature screening, rights clearance, experiments and manuscript readiness remain separate and must not be inferred from this document.

## 1. Founder directive

Execute all 11 canonical research topics in parallel. Preserve the approved research questions, product boundaries, evidence requirements and publication-integrity rules in the canonical [11-topic framework](PUI89_12_TOPIC_Q1_RESEARCH_AND_COLLABORATION_FRAMEWORK_2026-12-05.md).

Strategy A changes the **work scheduling policy**, not the scientific scope or evidence standard:

- Run independent literature, method-design, data-rights, baseline-engineering and manuscript-structure tasks concurrently across all 11 active topics.
- Do not wait for all 11 studies to finish before submitting a paper.
- Advance and submit each paper independently as soon as that paper passes every applicable publication gate.
- Reuse Shared AI Core infrastructure without pooling product-specific evidence or erasing topic-specific validation.
- Keep blocked data, models and hardware isolated; continue unaffected work.
- No claim of novelty, training, test results, validation, Q1 quartile or acceptance without its own evidence.

**No guarantee:** Q1 acceptance cannot be guaranteed. Editorial fit, novelty, evidence quality, reviewer assessment and the journal's current category all affect the outcome.

## 2. Canonical 11-topic execution matrix

The IDs and approved study boundaries below follow the canonical topic framework. Proposed method upgrades are hypotheses to screen against current literature; they are not claims of novelty or adopted model choices.

| ID | Product / approved study | Method upgrade to investigate | Critical independent evidence |
|---|---|---|---|
| C01 | Coconut — automatic four-stage appearance classification | Measured colour/texture features; temporal consistency; calibrated abstention; compare transparent rules with eligible visual encoders only if rights-cleared | Rights-cleared orchard media; traceable colour references where available; tree/orchard/session metadata; independent reference if accuracy is claimed |
| C02 | Coconut — uncertainty-aware detection, range and harvest-target localization | Detection/segmentation plus calibrated depth or multi-view geometry; uncertainty propagation to target pose | Calibrated RGB-depth or multi-view data; camera/arm calibration; independent range/pose measurements |
| S01 | Sentinel — terrain perception and traversability | Geometric terrain representation; multimodal sensor fusion; uncertainty-calibrated traversability; fail-safe UNKNOWN | Calibrated depth/LiDAR/IMU/joint/foot data; measured geometry; controlled outcomes or clearly separated simulation references |
| S02 | Sentinel — balance-loss prediction and recovery-state assessment | Temporal state estimation; event forecasting; sensor-derived state transitions; false-recovery control | Synchronized IMU/joint/foot/body-pose records; pre-registered perturbations; independent instrumented event references; approved safe trials |
| H01 | AI HOME — privacy-preserving identity-free common-area perception | Identity-minimised representations; task-specific occupancy/obstacle perception; privacy leakage testing | Lawful, privacy-reviewed common-area evidence; documented legal basis/consent, minimisation, retention and access controls |
| H02 | AI HOME — uncertainty-aware human-aware indoor navigation and safe-hold | Dynamic occupancy/free-space estimation; uncertainty-aware risk policy; safe-hold under ambiguity | Repeatable simulation and separately reported controlled physical trials; layout and sensor-dropout records; clearance and intervention evidence |
| N01 | AI NOMAD — adaptive wheel–terrain interaction | Physics-informed slip/traction estimation; wheel–IMU–visual fusion; payload-conditioned models | Synchronized wheel speed/current, IMU, visual/depth, payload and surface measurements; calibration |
| V01 | AI Global SUV — multimodal temporal road-hazard world modelling | Temporal sensor fusion; evidence provenance; short-horizon hazard forecasting; uncertainty calibration | Rights-cleared route/drive-separated data; sensor metadata; independently recorded hazard events and measured water depth where claimed |
| V02 | AI Global SUV — ECHO-Safe evidence-conditioned hazard warnings | Evidence consistency challenges; sensor-conflict detection; OOD detection; calibrated abstention | Predefined challenge cases, hard negatives, sensor dropouts and route-separated hazard evidence |
| M01 | Step-Through Scooter — multimodal flood-hazard perception and water-depth estimation | Rider-view geometry; calibrated depth estimation only when observable; uncertainty-aware UNKNOWN | Safe rider-view evidence; independent measured depth references; road/weather metadata; no dangerous flood riding |
| M02 | Step-Through Scooter — action-conditioned hybrid mobility world models | Physics-informed temporal prediction; rider-input-conditioned state forecasts; operating-domain and uncertainty checks | Synchronized rider input, speed, inertial, wheel/vehicle-state and road-context records; calibrated sensors; controlled closed-course evidence |

### Topic-specific boundaries that must not change

- **C01:** Appearance-stage classification only (young green, mature green, yellow, brown). Do not claim biological maturity, internal quality or harvest readiness without independent biological references.
- **C02:** Non-climbing crane-like harvest-target localization; no physical harvesting-performance claim from offline perception alone.
- **S01/S02:** General all-terrain inspection and quadruped stability only. No narcotics, X-ray or forensic-spectral scope.
- **H01/H02:** Shared residential common areas; no face identification, resident profiling, enforcement or private-room surveillance.
- **N01:** Compact four-wheel mobile assistant; preserve the four-wheel architecture and distinguish it from AI HOME.
- **V01/V02:** Driver-assistance/advisory research only; no autonomous steering, throttle or braking claims.
- **M01/M02:** Petrol-primary, non-plug-in mild-hybrid scooter and advisory AI only; no autonomous steering, throttle or braking claims. The proposed 20 cm flood target is not validated evidence.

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

These rules apply to all 11 active topics and supersede any generic workflow that would rely on manual annotation or pseudo-labels:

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

- All 11 active topics enter WP1–WP5 concurrently.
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
