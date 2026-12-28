# PUI89 — 12-Topic Parallel Implementation Sprint

**Date:** 29 December 2026  
**Branch:** `q1-12-topic-implementation-sprint-2026-12-29`  
**Base:** `main`  
**Status:** IMPLEMENTATION CONTROL / NOT EXPERIMENTAL EVIDENCE  
**Authority:** [Canonical 12-Topic Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md), [Naming and Scope Lock Policy](PUI89_TOPIC_NAMING_AND_SCOPE_LOCK_POLICY_20261219.md), [Zero-Omission Control Register](PUI89_ZERO_OMISSION_CONTROL_REGISTER_20261228.md).

## 1. Purpose and execution boundary

This sprint establishes a safe, parallel path from the existing 12 research dossiers and three long-form manuscript drafts toward evidence-bearing papers. It does not replace the canonical registry, approve scope changes, claim novelty, execute experiments, validate physical systems, or certify Q1 submission readiness.

Execution is local-first and free-only. Do not consume GitHub Actions minutes, invoke paid APIs/cloud/GPU, download restricted data, or introduce new paid dependencies. GitHub is used for versioned source review and documentation only. The current sprint branch is isolated from `main`; no merge or default-branch change is authorized by this record.

**Evidence vocabulary:** DOCUMENTED ≠ IMPLEMENTED ≠ TRAINED ≠ TESTED ≠ VALIDATED. A planned experiment, source file, test definition, synthetic record, or manuscript draft is not a completed result.

## 2. Portfolio-wide hard gates

1. Exact topic ID, product, title, scope, automatic ground truth and boundary must match the canonical registry.
2. All 12 topics remain G1 novelty HOLD until claim-level paper, dataset, standard and patent review supports a documented decision.
3. No human annotation, manual label correction, pseudo-label, clustering-derived label, or model prediction may be used as ground truth.
4. Synthetic truth must be deterministic and separated from model inputs. Unobservable, contradictory, uncalibrated or out-of-envelope cases must be UNKNOWN/abstained.
5. Dataset admission requires file-level source, provenance, commercial-use and AI-training rights, privacy review, origin/control review and SHA-256 evidence. Unknown rights block use.
6. Split by independent object, scene, episode, route or site—not adjacent frames/windows. Freeze held-out test data before model selection.
7. Initial synthetic evaluation requires at least 10 independent seeds under the shared protocol; report mean, SD, 95% CI, per-condition results, effect sizes, calibration, failure cases and resource use.
8. Results sections may be populated only from retained run manifests, raw outputs, hashes, logs and independently reproducible metric calculations.
9. Q1 status, journal scope, article type, indexing year/category and every author charge must be checked against current authoritative evidence before journal selection.
10. A structural governance PASS does not establish scientific validity, novelty, legal clearance, physical validation or safety.

## 3. Parallel topic lanes and blocking work

| ID | Canonical focus | Existing artifact baseline | Next implementation work | Hard blocker / release condition |
|---|---|---|---|---|
| C01 | External coconut appearance-group classification under visual variation | Topic dossier and long-form draft exist | Audit four-group target rule, material/lighting generator, object-disjoint grouped shifts, HSV/texture baselines, UNKNOWN boundary and calibration | Do not infer maturity, cultivar, internal quality or harvest readiness. G1 HOLD; generator and tests not yet independently run. |
| C02 | Occlusion-aware 3D coconut localization and geometric reconstruction | Topic dossier and long-form draft exist | Audit camera intrinsics/extrinsics, multi-view identity, depth/mesh GT, occlusion strata, triangulation/RGB-D baselines and 3D uncertainty | Localization must not be described as reachability or safe manipulation. Calibrated multi-view vertical slice and run evidence not verified. |
| S01 | Robot-conditioned terrain traversability with uncertainty | Topic dossier and long-form draft exist | Freeze quadruped geometry/gait/payload envelope; add terrain/contact/clearance invariants; compare geometry and support baselines | No universal terrain-safe label. Declared robot envelope, contact physics and uncertainty validity not verified. |
| S02 | Physics-guided separation of terrain vibration and robot anomalies | Topic dossier exists | Reconcile generator's vibration-source attribution with canonical synchronized-dynamics/anomaly task; define synchronized signals, injected fault taxonomy and attribution GT before experiments | Scope mismatch is a HOLD. No model/experiment expansion until registry-aligned protocol is approved. |
| H01 | Privacy-preserving identity-free occupancy estimation | Topic dossier exists | Define occupancy state and observability; threat model for identity leakage; sensor-only features; grouped room/layout splits; privacy leakage tests | No face, identity, demographic or persistent cross-session identity inference. Privacy threat model and occupancy validity not verified. |
| H02 | Sensor-fault-aware multimodal home hazard detection and evidence assessment | Topic dossier exists | Reconcile hazard evidence task against unrelated human-aware navigation material; define hazard/no-hazard/insufficient-evidence states, contradiction matrix and fault injection | Scope mismatch is a HOLD. Must not claim certified detector or emergency response. |
| N01 | Luggage handling-event reconstruction from multimodal sensor data | Topic dossier exists | Reconcile canonical luggage handling events against wheel/terrain interaction content; define contact-event timing, coordinate transforms, sensor synchronization and impact exposure | Scope mismatch is a HOLD. Impact is not physical damage diagnosis. |
| N02 | Thermal-model residual cooling-degradation detection and energy-aware control in mobile edge-AI luggage | Topic dossier exists; simplified thermal-RC source noted in repository | Freeze thermal network, heat-load/ambient/fan assumptions, fault injection, residual baselines, energy/temperature trade-off and sensitivity tests | PROPOSED/DOCUMENTED; novelty HOLD. No claim-level prior-art clearance or physical thermal calibration. |
| V01 | Vehicle-centric road and water-hazard perception under adverse conditions | Topic dossier exists | Extend scenario-level signals to canonical road/water geometry, camera calibration, scale, visibility/weather and held-out trajectory/factor tests | Current generator is not evidence of calibrated image perception. No wading or safe-crossing claim. |
| V02 | Asynchronous multimodal vehicle risk estimation with fault-aware abstention | Topic dossier exists | Reconcile risk evidence and asynchronous timestamp semantics; reproduce warning-rate concern; test stale/missing/contradictory sensors, calibration and selective risk | Scope/implementation alignment and warning-rate issue must be resolved before performance claims. No vehicle control authority. |
| M01 | Rider-view floodwater depth estimation and two-wheel mobility hazard assessment | Topic dossier exists | Add calibrated rider-view camera/road/water geometry, depth uncertainty, current/visibility conditions and two-wheel hazard envelope | Scalar proxy is not image-based depth estimation. Calibration and uncertainty validation not verified; thresholds are not riding advice. |
| M02 | Physics-guided two-wheel stability anomaly detection under sensor faults | Topic dossier exists | Reconcile yaw-residual proxy with canonical incipient instability vs road-disturbance/sensor-fault discrimination; define declared dynamics envelope and fault-specific GT | Scope mismatch is a HOLD. Simplified yaw equation is not validated vehicle dynamics; no safety-control claim. |

## 4. Manuscript production order (parallel lanes, shared gate)

All 12 canonical topics now have a full-paper draft file in `docs/q1-publication/manuscripts/`. C01, C02 and S01 have earlier extended drafts of approximately 4.1–5.4k words; the other nine topic drafts are approximately 2.2k words and remain protocol-led with results pending and claim-level bibliographies not frozen. The 12 shorter working frameworks in `papers/q1_12_topic_parallel/` are supplementary, not substitutes for the full-paper drafts. This is a repository inventory statement, not a judgement that any draft is complete or submission-ready.

For every topic, the manuscript lane must complete these independently auditable sections:

- Title page and structured abstract with no unsupported performance claims.
- Introduction and precise research question/hypotheses.
- Claim-level related work with verified primary sources and explicit closest-prior-art comparison.
- Problem definition, assumptions, operating envelope, coordinate frames, units and mathematical model.
- Synthetic scene/sensor generator and deterministic ground-truth specification; oracle/input separation.
- Data rights, provenance, privacy, origin/control, hashes and split construction.
- Baselines, ablations, negative controls, OOD/fault tests, uncertainty and statistical plan.
- Results only after verified execution; otherwise label the section NOT YET RUN and do not insert illustrative numbers as findings.
- Discussion, limitations, validity threats, reproducibility package and claim-to-evidence ledger.
- Verified references, journal-fit/fee check and author approval.

No paper should be promoted to a results-bearing manuscript solely to make all twelve files look symmetrical. The nine missing long-form manuscripts should be authored only after their dossiers and topic-scope reconciliation are audited.

## 5. Shared compute and execution policy

- Use available GPT-side repository inspection, literature synthesis, code review and documentation drafting in parallel.
- Use repository connector operations for branch-scoped source changes; do not invoke Actions workflows.
- Actual Python execution of repository scripts requires a checked-out source tree in an execution environment. GitHub connector read/write access is not a Python runtime.
- If the source archive is not mounted and outbound Git access is unavailable, mark local execution BLOCKED rather than claiming scripts ran.
- Prefer deterministic, dependency-free CPU baselines first. Reserve the laptop GPU for optional workloads only after RAM/VRAM and dependency feasibility are measured.
- Do not start all high-cost image/video/physics simulation workloads simultaneously on a 16-GB RAM / 4-GB VRAM workstation. Parallelize independent design, literature, static review and lightweight CPU tasks; schedule resource-heavy jobs by measured peak memory.

## 6. Current evidence status and release decision

| Gate | Portfolio status at sprint start | Required evidence to advance |
|---|---|---|
| G0 identity/governance | Registry and scope-lock documents exist | Run governance guard against an actual checked-out tree and retain output |
| G1 novelty/prior art | HOLD for all 12 | Systematic topic-specific paper/patent search, full-text assessment, claim-level matrix and documented decision |
| G2 research design | Protocols/dossiers documented | Topic-specific scope reconciliation, frozen hypotheses/endpoints/statistics and approval |
| G3 data rights | No blanket clearance | Asset-level rights/provenance/privacy/origin manifest and hash audit |
| G4 generator/GT | Structured generator branches are documented as present; execution not verified | Deterministic replay, invariants, oracle-leakage tests, schema and fidelity audit |
| G5 experiments | Test definitions and runner are documented; run outputs not verified | At least 10-seed reproducible runs, raw outputs, metrics, confidence intervals, ablations and OOD/fault evidence |
| G6 manuscript | Three long-form drafts indexed; all remain drafts; nine more require full-manuscript development | Claim-evidence ledger, verified references, reproducible tables/figures and scope audit |
| G7 journal/submission | Not assessed | Current Q1/indexing/scope/fees evidence, submission files, declarations and author approval |

**Release decision:** HOLD. This sprint control file is ready for review, but no topic is declared novel, experimentally complete, physically validated, Q1-cleared or submission-ready.

## 7. Next executable sequence

1. Run the repository governance guard and config validator from a real checkout; capture stdout, exit codes, commit SHA and environment.
2. Execute a small deterministic smoke run for all 12 topics; audit schema, UNKNOWN behavior, target/input leakage and hashes.
3. Resolve the six explicitly identified scope/implementation reconciliation issues (S02, H02, N01, V02, M02, plus any additional registry conflicts discovered) before expanding their models.
4. Run the full low-cost synthetic CPU suite with frozen independent seeds and grouped splits; preserve raw outputs and run manifests.
5. In parallel, complete topic-specific literature/patent matrices and manuscript sections for the nine topics without long-form drafts.
6. Independently recompute all manuscript tables/figures from retained raw outputs; update each claim-to-evidence ledger.
7. Only then evaluate journal fit, current Q1 status, APC/other fees and final submission readiness.

## 8. Change log

- 2026-12-29: Created branch-scoped implementation control document from the canonical registry, naming/scope policy, topic protocols, cross-paper experimental protocol and portfolio completeness register.
- No source code, dataset, model, experiment output, registry scope or manuscript results were changed by this document.
- 2026-12-29: Aligned the local portfolio orchestrator, multiseed runner, dossier validator and shared statistics configuration to require at least 10 unique seeds; enabled classical synthetic-only baselines by default with an explicit opt-out. These branch changes are not yet executed or tested in a Python runtime. No Actions, paid APIs, cloud compute or downloads were used.


## 7. 29 December source-level audit and orchestration correction

See [PUI89 Q1 12-Topic Manuscript and Execution Readiness Audit](PUI89_Q1_12_TOPIC_MANUSCRIPT_AND_EXECUTION_READINESS_AUDIT_20261229.md) for the complete inventory and blockers. During code review, the portfolio runner was found to schedule the ten-seed stage but search for a legacy five-seed stage name. The collector now uses a unique, fail-closed stage lookup for `TEN_SEED_12_TOPIC_SYNTHETIC_EXECUTION`; duplicate stage names are rejected, the report key is `ten_seed_execution_pass`, and regression tests cover both cases. M01/M02 experiment YAML declarations were aligned with the shared contract. Text-equivalent checks of all 12 experiment configs and all 12 dossier JSON records returned zero errors. These checks were performed against retrieved source text and do not represent execution of the repository validators or full test suite.

**Execution status remains:** full repository tests NOT RUN; 72-workstream plan/screen NOT RUN; ten-seed synthetic generation NOT RUN; model training NOT PERFORMED; physical validation NOT PERFORMED; novelty HOLD for all 12. The available execution container cannot resolve github.com for a checkout, and GitHub Actions were not invoked.
