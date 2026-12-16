# PUI89 Master Research Completeness Matrix

**Version:** 1.0  
**Date:** 17 December 2026  
**Portfolio:** 6 products × 12 topics × 15 requirements × 8 gates  
**Branch:** `feat/master-gap-execution-control-20261216`  
**Status:** FRAMEWORK IMPLEMENTED / TOPIC READINESS NOT YET ASSESSED

## Purpose

This matrix is the portfolio-level control document beyond novelty. It checks whether each topic has a defensible scientific design, lawful data, valid automatic ground truth, fair experiments, reproducible evidence and a credible product translation path.

**Important:** This commit creates the assessment structure and topic-specific acceptance prompts. It does not claim that any topic has completed the requirements. Every initial status is `NOT_ASSESSED` until a linked artifact or experiment log supports a status change.

## Status vocabulary

| Status | Meaning |
|---|---|
| NOT_ASSESSED | No assessment/evidence recorded yet. |
| PROPOSED | A plan exists, not implemented. |
| DISCOVERED | Candidate source/model/method found; not screened. |
| SCREENED | Technical/license/provenance checks documented; approval may still be pending. |
| CONDITIONAL_HOLD | A blocker or unresolved condition remains. |
| APPROVED | Explicit approval supported by evidence. |
| IMPLEMENTED | Code/artifact exists; this does not imply it ran. |
| TESTED | A reproducible test was executed and its logs/results retained. |
| VALIDATED | Independent or predeclared validation criteria passed. |
| REJECTED | Evidence supports exclusion; record rationale. |
| NOT_APPLICABLE | Only with topic-specific justification and reviewer rationale. |

Never skip a state merely because a document exists. Separate DOCUMENTED, IMPLEMENTED, TESTED and VALIDATED claims.

## A. Fifteen common research requirements

| ID | Requirement | Minimum evidence to mark complete |
|---|---|---|
| R01 | **Problem definition** | Operational problem, user/product context, scope, exclusions and measurable target |
| R02 | **Literature review** | Search strategy, dated sources, inclusion/exclusion rules and evidence-backed gap |
| R03 | **Novelty & contribution** | Distinct claim, prior-art comparison, falsifiable contribution and collision resolution |
| R04 | **Research questions & hypotheses** | RQ, hypotheses, independent/dependent variables, controls and falsification criteria |
| R05 | **Methodology** | Reproducible pipeline, assumptions, experimental design and analysis plan |
| R06 | **Automatic ground truth** | Permitted GT source, deterministic rule/formula, units, frames, UNKNOWN semantics and validity limits |
| R07 | **Dataset & rights** | Provenance, commercial-use and AI-training rights, privacy, license evidence, SHA-256 and source diversity |
| R08 | **Model & architecture** | Model candidates, architecture rationale, license/origin screening, local compute feasibility |
| R09 | **PIRB metrics** | P1–P7 metric definitions, formulas, units, topic priorities and predeclared thresholds |
| R10 | **Baselines** | Relevant classical/physics/standard ML baselines, fair compute/data protocol and locked comparison |
| R11 | **Ablation & counterfactuals** | Component ablations, controlled interventions, paired cases and justified expected response |
| R12 | **Robustness & generalization** | OOD, domain shift, worst-condition, held-out entities/scenes and uncertainty-aware abstention |
| R13 | **Uncertainty & failure analysis** | Calibration, UNKNOWN/abstention, failure taxonomy, false-safe/missed-event analysis where relevant |
| R14 | **Statistics & reproducibility** | Independent splits, leakage checks, repeated seeds, confidence intervals, configs, logs and hashes |
| R15 | **Product translation & safety** | Product requirements, safety/privacy boundaries, simulation-to-physical plan and deployment limitations |

## B. Eight portfolio gates

| Gate | Name | Exit criteria |
|---|---|---|
| G1 | Research Definition | R01–R04 have evidence; gap and novelty claims are literature-supported and falsifiable. |
| G2 | Scientific Design | R05, R06 and R09 defined; GT source, methodology, metrics and UNKNOWN policy are explicit. |
| G3 | Data Readiness | R07 rights, provenance, privacy, integrity and split design pass; no unapproved data enters training. |
| G4 | Experiment Readiness | R08, R10, R11 and R14 protocol/configuration are ready; baselines and test protocol are fixed. |
| G5 | Experimental Evidence | Reproducible runs, PIRB metrics, ablations, counterfactual/OOD tests and failure analysis exist. |
| G6 | Independent Verification | Independent reproduction/audit, leakage checks and acceptance criteria are satisfied. |
| G7 | Publication Readiness | Every paper claim is traceable to evidence; limitations, statistics, related work and artifacts are complete. |
| G8 | Product Readiness | Product requirements, safety/privacy boundary and simulation-to-physical validation plan exist; physical validation is separately evidenced. |

Gates are sequential controls, not an average score. A topic may be publication-ready for a bounded synthetic/simulation claim while remaining physically unvalidated; the paper must state that boundary.

## C. Topic-specific acceptance focus

| Topic | Product | Primary target | GT anchor | Required stress/intervention axes | Key exclusion / claim boundary |
|---|---|---|---|---|---|
| C01 | Coconut Harvest AI | Appearance classification | Synthetic appearance parameters and deterministic group rules; ambiguous boundary=UNKNOWN | Lighting, angle, shadow, blur, occlusion, viewpoint | External appearance groups only; no biological maturity/harvest-readiness claims |
| C02 | Coconut Harvest AI | Multi-view 3D localization | Meshes/transforms, camera calibration, depth buffer, visibility and projection geometry | Occlusion, camera pose/calibration, view count, range | 3D object localization; not reachability or harvesting safety |
| S01 | PUI89 Sentinel | Terrain traversability | Terrain geometry, support/contact state, friction/compliance and declared robot configuration | Slope, roughness, step, gap, friction, compliance, gait | Robot- and gait-conditioned traversability |
| S02 | PUI89 Sentinel | Vibration/motion anomaly | Simulator body/joint/contact state, actuator parameters and injected deterministic faults | Terrain, payload, gait, actuator fault, sensor dropout | Separate environmental excitation from robot-system anomaly |
| H01 | AI HOME | Privacy-preserving occupancy | Simulator occupancy geometry, agent positions, visibility and environmental sensor state | Occupant count, occlusion, room layout, privacy transformations | Identity-free occupancy; no persistent identity/re-identification objective |
| H02 | AI HOME | Home hazard monitoring | Simulator hazard/event state, physical source parameters and injected sensor faults | Hazard state, sensor delay/dropout/stuck/drift, contradictory modalities | Hazard evidence vs sensor fault vs insufficient evidence |
| N01 | AI NOMAD | Luggage handling anomaly | Rigid-body state, impact/contact impulse, payload and deterministic handling rules | Impact magnitude/direction, orientation, payload, handling sequence | Impact exposure is not proof of physical damage |
| N02 | AI NOMAD | Privacy-aware travel perception | Scene geometry, obstacle position/velocity, free-space and camera pose | Crowd density, motion, occlusion, lighting, context shift | Free-space and dynamic obstacles without persistent identity inference |
| V01 | PUI89 AI Global SUV | Road/water hazard perception | Road elevation/profile, water surface, vehicle state, calibration and weather state | Water level, rainfall, visibility, road profile, submerged visibility | Four-wheel road/water context; not vehicle wading certification |
| V02 | PUI89 AI Global SUV | Multimodal risk state | World/vehicle state, timestamps, calibration and injected sensor faults | Latency, timestamp offset, dropout, drift, modality conflict | Asynchronous sensor evidence, contradiction and propagated risk uncertainty |
| M01 | AI Step-Through Scooter | Flooded-road depth/hazard | Road elevation/profile, water surface, rider-view camera pose and geometry | Water level, camber, curb, turbidity, reflection, camera pose | Rider-view water depth relative to road profile and two-wheel hazard envelope |
| M02 | AI Step-Through Scooter | Two-wheel stability/anomaly | Simulator pose/velocity/acceleration, contact state, rider inputs and vehicle parameters | Steering, braking, speed, friction, payload, sensor faults | Action-conditioned two-wheel dynamics; no control or riding-safety certification |

## D. 12-topic × 15-requirement assessment grid

All cells start at `NOT_ASSESSED`. Update only with a dated evidence reference (path/commit/run ID) and assessor rationale. The machine-readable companion CSV contains the same 180 cells.

| Topic | R01 | R02 | R03 | R04 | R05 | R06 | R07 | R08 | R09 | R10 | R11 | R12 | R13 | R14 | R15 |
|---| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C01 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| C02 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| S01 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| S02 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| H01 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| H02 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| N01 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| N02 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| V01 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| V02 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| M01 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| M02 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |

## E. Topic × gate status

| Topic | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
|---|---|---|---|---|---|---|---|---|
| C01 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| C02 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| S01 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| S02 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| H01 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| H02 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| N01 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| N02 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| V01 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| V02 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| M01 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |
| M02 | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED | NOT_ASSESSED |

## F. Cross-topic dependency and collision controls

| Relationship | Risk | Required control / evidence |
|---|---|---|
| Shared GT, manifest and PIRB tooling → all topics | A common tool can create false confidence if its schema passes but scientific labels are wrong. | Keep per-topic GT formula validation, simulator assumptions, independent checks and topic-specific metric contracts. |
| C01 ↔ C02 | Appearance grouping may be confused with 3D localization. | Separate target labels, output space, metrics and hypotheses; C01 classifies appearance, C02 estimates 3D geometry. |
| S01 ↔ S02 | Terrain risk and robot anomaly may be conflated. | S01 predicts terrain/robot-conditioned traversability; S02 detects temporal system anomaly relative to expected terrain excitation. |
| H01 ↔ H02 | Occupancy and hazard state may be conflated. | H01 estimates identity-free occupancy/environment state; H02 reasons over hazard evidence and sensor integrity. |
| H01 ↔ N02 | Both involve privacy-preserving perception. | H01 is static/room occupancy and privacy–utility; N02 is mobile travel free-space and dynamic obstacle perception. |
| H02 ↔ V02 | Both use fault-aware sensor fusion. | H02 focuses on home hazard evidence and abstention; V02 focuses on asynchronous vehicle sensor alignment and risk propagation. |
| N01 ↔ N02 | Luggage condition and travel scene perception may overlap in a suitcase assistant. | N01 uses handling/impact telemetry and condition-risk outputs; N02 uses scene geometry, free-space and moving obstacles. |
| V01 ↔ M01 | HIGH design-level collision risk. | V01: vehicle road/water scene perception in four-wheel context. M01: rider-view local water depth relative to road profile and two-wheel hazard envelope. Keep viewpoint, GT sampling, intervention and primary outcome distinct. |
| M01 ↔ M02 | Flood hazard and stability may be merged incorrectly. | M01 estimates external water/road hazard; M02 estimates vehicle dynamic stability under actions/disturbances. |
| V02 ↔ S02 | Both address sensor faults and dynamics. | V02 estimates vehicle environmental risk with asynchronous modalities; S02 separates robot terrain excitation from mechanical anomaly. |

### Shared infrastructure dependencies

1. **Research Registry** → topic identity, RQs, hypotheses, versions and status evidence.
2. **Rights/Provenance Registry** → dataset source, license, commercial and AI-training rights, privacy, SHA-256 and approval state.
3. **Automatic GT Engine** → geometry/physics/simulator/sensor-derived labels, UNKNOWN semantics and rule versions.
4. **Experiment Runner** → baseline, ablation, counterfactual, OOD and repeated-seed execution.
5. **PIRB Evaluator** → P1–P7 metrics with topic-specific formulas and thresholds.
6. **Failure/Uncertainty Registry** → calibration, OOD, abstention, false-safe and failure cases.
7. **Reproducibility Registry** → code/config/data/checkpoint hashes, logs and deterministic replay.
8. **Product Translation Layer** → product requirements, safety boundary and physical validation plan.

A dependency is not a claim that the dependent capability is implemented. Track its status and evidence separately.

## G. Risk register (initial risks; mitigation proposed, not yet verified)

| Risk ID | Risk | Affected topics | Severity | Mitigation / evidence required |
|---|---|---|---|---|
| RK01 | Novelty claim unsupported by systematic literature review | All | HIGH | Search protocol, dated source matrix, closest-work comparison and claim-to-source traceability. |
| RK02 | Synthetic GT is internally consistent but not physically representative | All | HIGH | Validate generator assumptions, parameter ranges and sensor models; report synthetic scope and sim-to-real gap separately. |
| RK03 | Rights/license or commercial AI-training permission unclear | All | HIGH | Quarantine until file-level rights and provenance are approved; retain source/license evidence and hashes. |
| RK04 | Data leakage across frames, objects, scenes or episodes | All | HIGH | Split by independent entity/scene/route/episode; automated group leakage checks. |
| RK05 | Model predictions or pseudo-labels leak into GT | All | HIGH | Forbid human annotations/pseudo-labels; GT only from deterministic geometry, physics, simulator or sensor measurement sources. |
| RK06 | Free/local compute cannot support intended model or experiment | All | MEDIUM | Profile CPU/RAM/storage first; use small reproducible baselines; no paid cloud/API/GPU dependency. |
| RK07 | Metric/threshold selected after seeing locked test results | All | HIGH | Predeclare formulas, thresholds, splits and acceptance criteria before locked-test evaluation. |
| RK08 | Safety claims exceed simulation evidence | S01,S02,H02,V01,V02,M01,M02 | HIGH | Label simulation-only; no physical safety/certification claims; require controlled physical evidence for physical claims. |
| RK09 | Privacy claims lack adversarial leakage testing | H01,H02,N02 | HIGH | Define threat model, prohibited outputs, retention boundaries and measurable leakage tests. |
| RK10 | V01/M01 novelty collision | V01,M01 | HIGH | Maintain distinct viewpoint, GT, vehicle class, intervention matrix and primary outcomes. |
| RK11 | Sensor timing/calibration errors invalidate fusion claims | C02,S02,H02,N02,V01,V02,M01,M02 | MEDIUM/HIGH | Retain calibration, timestamps, coordinate frames, synchronization error and fault-injection evidence. |
| RK12 | A single dataset/provider dominates conclusions | All | MEDIUM | Provider diversity and independent synthetic scenarios; disclose source-specific limitations. |

## H. Per-topic evidence record template

For each topic, maintain one record with:

- Topic ID, version, owner, date and status.
- R01–R15: status, evidence path/commit/run ID, reviewer, rationale and unresolved blocker.
- G1–G8: status, pass/hold/reject decision, evidence and approver.
- Dataset IDs, rights approval, provenance, SHA-256, privacy review and split grouping.
- GT generator/rule version, formula, units, coordinate frames, UNKNOWN policy and validation report.
- Model/baseline versions, license/origin screen, compute profile and configuration hash.
- Experiment IDs, seeds, logs, checkpoint hashes, PIRB metrics, confidence intervals, ablations and failure cases.
- Claim-to-evidence map, limitations, paper status and product validation boundary.

## I. Resource and evidence policy

- Zero-cost first: local Python, free-tier resources only where available; no paid API, paid cloud/GPU, paid service, purchase or Kaggle.
- Do not use GitHub Actions as a required execution path. Local CLI execution and manually retained logs are acceptable.
- No human annotation, manual label correction or pseudo-labels. AI predictions are not ground truth.
- Synthetic, simulated and physical evidence must be labeled separately. Simulation does not validate physical safety.
- China-origin/China-controlled exclusions remain applicable to hardware, sensors, robotics, compute, models/weights, cloud, infrastructure and platform dependencies under the PUI89 policy; dataset/media use is subject to file-level legal rights screening.
- No claim is complete without an artifact, reproducible command, result/log and hash appropriate to that claim.

## J. Current portfolio status

**Framework:** this matrix, requirement definitions, gate definitions, topic-specific acceptance focus, initial risk register and dependency/collision controls are DOCUMENTED in this commit.

**Topic assessments:** all 12 × 15 requirement cells and all 12 × 8 gate cells remain NOT_ASSESSED. No experimental result, training, dataset rights approval, independent validation or physical product validation is implied.

**Next execution sequence:** (1) complete G1 evidence-backed literature review; (2) complete G2 topic-specific GT/metric protocol; (3) screen and approve data rights for G3; (4) implement a small deterministic synthetic fixture and run the local validator; (5) establish baseline and ablation execution under free/local compute.


## K. G1 literature review execution artifacts

- [G1 Literature Review Protocol](PUI89_G1_LITERATURE_REVIEW_PROTOCOL_20261217.md) — search, screening, full-text extraction, citation chaining, collision scoring and PASS/HOLD/REJECT criteria.
- [G1 Preliminary Literature Screen — 12 Topics](PUI89_G1_PRELIMINARY_LITERATURE_SCREEN_12_TOPICS_20261217.md) — initial closest-work findings, candidate differentiation and source links.
- [G1 Topic Status CSV](PUI89_G1_TOPIC_STATUS_20261217.csv) — machine-readable preliminary screen and gate decision for each topic.

**G1 result:** PRELIMINARY SCREEN COMPLETED; G1 remains HOLD for all 12 topics because systematic searching, full-text appraisal and complete closest-work comparisons are not yet finished. The screen identifies substantial existing work in coconut appearance classification, occlusion-aware fruit localization, quadruped traversability/fault diagnosis, privacy-aware occupancy/navigation, flood-depth estimation, sensor fusion and motorcycle state estimation. N01 has insufficient directly relevant academic evidence in the initial search; this is not proof of a literature gap. No novelty claim is cleared.


## L. Fast-track publication execution artifacts

- [Fast-Track 12-Topic Publication Strategy](PUI89_FAST_TRACK_12_TOPIC_PUBLICATION_STRATEGY_20261217.md) — staged portfolio plan, pilot selection, parallel workstreams, zero-cost constraints, venue strategy and stop/go rules.
- [12-Topic Publication Execution Board](PUI89_12_TOPIC_PUBLICATION_EXECUTION_BOARD_20261217.csv) — machine-readable wave and next-action tracker for all topics.
- [Manuscript Fast-Track Readiness Checklist](PUI89_MANUSCRIPT_FAST_TRACK_READINESS_CHECKLIST_20261217.md) — per-paper evidence, reproducibility, ethics and journal due-diligence checklist.

**Important:** Wave 1 is provisional. N01 and H02 are proposed pilots, with S02 as challenger; this is not a novelty clearance or experimental result. All 12 G1 decisions remain HOLD pending full-text systematic review. No publication date or Q1 acceptance is guaranteed.


## M. Canonical 12-topic registry and scope correction

- [Canonical 12-Topic Research Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md) is the source of truth for topic IDs, product ownership, canonical working titles and scope boundaries.
- AI NOMAD N01 is **Luggage Handling-Event Reconstruction from Multimodal Sensor Data**; N02 is **Privacy-Preserving Context-Aware Travel Environment Perception**.
- The former AI NOMAD wheel–terrain scopes (legacy N01 Adaptive Wheel–Terrain Interaction; legacy N02 Traversability and Mobility-Failure Prediction) are deprecated under those IDs and must not be used in active AI NOMAD research planning.
- This taxonomy correction does not change evidence states: all 12 G1 gates remain HOLD and the 180 requirement / 96 gate cells remain NOT_ASSESSED unless separately updated with evidence.


## N. Research-question, hypothesis, GT and metric alignment

- [12-Topic Research Alignment Matrix](PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md) defines the falsifiable RQ, directional hypothesis, independent interventions, automatic GT, primary outcomes and stop/falsification conditions for all 12 topics.
- [Canonical 12-Topic Research Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md) remains the source of truth for IDs, product mapping and scope boundaries.
- [12-Topic Research Protocols](PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md) Version 1.1 is aligned to the registry for all 12 topic headings and methods.
- This is design documentation. The 180 requirement cells and 96 gate cells remain NOT_ASSESSED; no implementation, experiment or validation status is advanced.
