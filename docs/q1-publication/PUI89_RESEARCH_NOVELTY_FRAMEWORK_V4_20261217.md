# PUI89 Research Novelty Framework V4
**Date:** 17 December 2026  
**Portfolio:** 6 products × 2 topics = 12 research topics  
**Status:** DOCUMENTED / PROPOSED — not evidence of implementation, training, testing or validation.

## 1. Purpose and novelty standard

V4 assigns every topic an independent research identity. Reusing an existing AI model on another dataset is not, by itself, a novelty claim. Novelty must be demonstrated through a distinct problem formulation, operational target, ground-truth mechanism, method, evaluation protocol or experimentally supported finding.

Each topic specifies a research question, topic-specific novelty, falsifiable hypothesis, contribution, automatic ground truth and mapping to all seven PIRB dimensions.

## 2. PIRB: seven evaluation dimensions

| ID | Dimension | Candidate metrics |
|---|---|---|
| P1 | Predictive / Task Performance | Accuracy, Macro-F1, Precision, Recall, AP, IoU/mIoU, MAE, RMSE, PR-AUC |
| P2 | Physics / Geometric Consistency | Physics-constraint violation rate, geometric error, projection/reprojection error, dynamics residual |
| P3 | Counterfactual / Causal Sensitivity | Counterfactual error, intervention sensitivity, physically justified monotonicity violation, paired-scene consistency |
| P4 | Uncertainty / Calibration | ECE, Brier score, NLL, prediction-interval coverage, risk-coverage, AURC, UNKNOWN/abstention rate |
| P5 | Robustness / Generalization | Worst-environment score, OOD AUROC/AUPR, FPR@95TPR, corruption/shift degradation, sim-to-real gap reported separately |
| P6 | Safety / Reliability / Failure Handling | False-safe/missed-hazard rate, unsupported-alert rate, fault-detection recall, simulated recovery/stop success, failure rate |
| P7 | Reproducibility / Ground-Truth Integrity | Label coverage, UNKNOWN rate, GT validator pass rate, independent-reference agreement, split-leakage checks, seed repeatability, hash completeness |

PIRB reporting rules:
- Report P1–P7 separately; never hide safety or reliability failures in a single aggregate score.
- Define formulas, units, thresholds, splits and acceptance criteria before locked-test evaluation.
- Report coverage and abstention with accuracy.
- P6 false-safe and missed-event metrics are primary gates for safety-relevant topics.
- UNKNOWN is not negative. Do not silently convert insufficient evidence into a negative label.
- Mark N/A only with a topic-specific justification.
- P7 evaluates auditability and reproducibility; it does not itself establish scientific validity.

## 3. Shared research constraints

**Ground truth allowed:** procedural geometry and known transforms; simulator states; physics equations; deterministic event rules; calibrated synthetic sensor models; independently defined sensor measurements with retained calibration and provenance.

**Not allowed:** human annotation, manual label correction, pseudo-labels, model predictions as ground truth, or unsupported inference. Keep synthetic GT separate from physical measured GT. Preserve scene/episode ID, seed, generator/rule version, timestamps, coordinate frames, units, known/unknown state, configuration and SHA-256.

**Experimental design:** split by independent object/tree, scene, terrain layout, route, environment seed or simulator episode; use classical/physics baselines; run controlled counterfactuals, ablations and OOD tests; report per-condition and worst-condition results; lock test sets and pre-register thresholds.

**Resource constraints:** zero paid APIs, paid cloud/GPU, paid services, purchases and Kaggle. No GitHub Actions required for this framework. Model candidates require current license, commercial-use/adaptation rights, provenance, origin/control and local-compute screening.

**Evidence states:** PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED. Advance only with reproducible commands, logs, hashes and artifacts.

---

# 4. Twelve topic-specific research identities

## Product 1 — Coconut Harvest AI

### C01 — Automatic Coconut Appearance-Group Classification under Visual Variations
**Research question:** Can four explicitly operational external-appearance groups be classified consistently across lighting, camera angle, surface appearance and viewpoint, while recognizing ambiguous and out-of-distribution cases?

**Novelty:** (1) Counterfactual disentanglement of illumination, angle, shadow, blur and occlusion from appearance state; (2) multi-view/temporal appearance consistency; (3) open-set boundary recognition; (4) calibrated abstention; (5) a synthetic-to-real gap protocol with physical observations reported separately.

**Hypothesis:** Counterfactual nuisance-factor training plus calibrated abstention reduces cross-condition class inconsistency and selective risk versus a frame-only baseline at matched coverage.

**Contribution:** An uncertainty-aware benchmark for observable coconut appearance grouping. No claim about biological maturity, internal quality, cultivar or harvest readiness.

**Automatic GT:** Generator appearance/material parameters and versioned deterministic class mapping; ambiguous boundaries are UNKNOWN.

**PIRB:** P1 Macro-F1/per-class precision-recall; P2 appearance-parameter and multi-view consistency; P3 paired nuisance-factor counterfactual error; P4 ECE/Brier/risk-coverage/UNKNOWN; P5 worst-condition score across lighting, angle, blur and occlusion; P6 forced-class error on ambiguous/OOD cases; P7 label-rule validation, object-disjoint splits, seed repeatability and hashes.

### C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction
**Research question:** Can geometry-supervised multi-view perception localize visible coconut targets in 3D with calibrated position/range uncertainty under partial occlusion and camera-pose perturbation?

**Novelty:** (1) Occlusion-conditioned 3D localization with explicit visibility states; (2) multi-view geometric reconciliation; (3) uncertainty propagation from detection, depth and calibration; (4) counterfactual occlusion/calibration benchmark; (5) geometry-derived automatic GT.

**Hypothesis:** Multi-view geometric fusion reduces 3D localization error and improves uncertainty coverage over single-view localization, especially under partial occlusion, without concealing fully occluded targets.

**Contribution:** A geometry-grounded localization benchmark. Localization is not proof of reachability, safe harvesting or a harvest action.

**Automatic GT:** Known object meshes/transforms, camera intrinsics/extrinsics, depth buffer, projected masks/boxes, exact range and coordinate transforms. Fully occluded targets follow explicit visibility rules or UNKNOWN.

**PIRB:** P1 AP/IoU/3D-centre error/range MAE; P2 reprojection and 3D geometric residual; P3 controlled occlusion/view-count/calibration interventions; P4 3D interval coverage and confidence calibration; P5 worst-range/occlusion/lighting score; P6 unsupported target acceptance under full occlusion; P7 projection validator, calibration provenance, scene-disjoint splits and hashes.

## Product 2 — PUI89 Sentinel

### S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation
**Research question:** Can terrain perception estimate robot-configuration-specific traversability using geometry and physical constraints while identifying terrain outside the validated operating envelope?

**Novelty:** (1) Robot/gait-conditioned traversability rather than universal safe/unsafe labels; (2) counterfactual terrain generation varying slope, roughness, step, gap, friction and compliance independently; (3) terrain-to-motion consistency; (4) open-set terrain/UNKNOWN handling; (5) fault-aware multimodal perception.

**Hypothesis:** Robot-conditioned geometry/physics features with calibrated abstention reduce false-safe predictions on held-out terrain configurations versus visual classification alone.

**Contribution:** A robot-specific terrain benchmark connecting perception, physical traversability and uncertainty. Labels remain conditional on simulator assumptions.

**Automatic GT:** Terrain mesh/height map, slope, roughness, obstacle clearance, support/contact state and declared robot/gait configuration.

**PIRB:** P1 terrain Macro-F1/traversability AUROC-AUPRC; P2 slope/roughness/clearance error and physics violations; P3 controlled terrain/configuration interventions; P4 ECE/Brier/risk-coverage/UNKNOWN; P5 worst-terrain and held-out-layout performance; P6 false-safe and missed-unsafe rates; P7 geometry/physics GT validation and episode-level reproducibility.

### S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies
**Research question:** Can a physics-guided temporal model distinguish terrain-induced vibration from robot-system anomalies and estimate event severity/recovery state under sensor faults?

**Novelty:** (1) Separation of expected terrain excitation from anomalous body/joint/contact response; (2) causal intervention matrix for terrain, payload, gait, actuator and sensor faults; (3) temporal onset/warning horizon; (4) sensor-reliability-aware inference; (5) recovery-state assessment independent of anomaly detection.

**Hypothesis:** Physics-informed temporal modeling improves anomaly discrimination on unseen terrain disturbances over signal-only detection while retaining calibrated uncertainty under sensor dropout.

**Contribution:** A controlled benchmark for separating environmental disturbance from robot-system anomaly. It does not certify hardware reliability or autonomous recovery.

**Automatic GT:** Simulator body/joint state, angular velocity, contact forces/states, actuator parameters, injected faults and deterministic event rules.

**PIRB:** P1 event Macro-F1/PR-AUC/onset delay/recovery F1; P2 dynamics/contact residual; P3 terrain/payload/gait/fault interventions; P4 event calibration and risk-coverage; P5 held-out terrain/gait/payload and sensor faults; P6 missed critical anomaly and false alarms per simulated hour; P7 simulator/event-rule audit and episode-disjoint reproducibility.

## Product 3 — AI HOME

### H01 — Privacy-Preserving Identity-Free Occupancy Estimation
**Research question:** Can occupancy and environmental state be estimated without identity recognition, persistent person identifiers or cross-session tracking, while quantifying privacy–utility trade-offs?

**Novelty:** (1) Identity-free occupancy representation; (2) privacy-utility frontier under controlled transformations/sensor minimization; (3) cross-modal consistency without identity inference; (4) session-bounded ephemeral tracking only when required for immediate obstacle handling; (5) privacy leakage and retention audit.

**Hypothesis:** Task-specific occupancy representations retain useful occupancy performance while reducing identity leakage versus unrestricted person representations.

**Contribution:** An auditable identity-free home-state estimation protocol. This is not a claim of legal compliance or zero privacy risk.

**Automatic GT:** Simulator occupancy cells, agent geometry/position, obstacles, visibility and environmental sensor state. Simulator identity is used only to derive episode-local GT, never as a model target.

**PIRB:** P1 occupancy precision/recall/IoU and obstacle recall; P2 occupancy geometry/sensor alignment; P3 privacy, occupant-count and environment interventions; P4 occupancy calibration/abstention; P5 lighting, occlusion and room-layout shifts; P6 identity leakage audit, prohibited-output checks and missed obstacles; P7 session-isolated splits, retention/deletion tests and reproducible privacy audit.

### H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment
**Research question:** Can home monitoring identify supported hazard states and distinguish them from sensor faults or contradictory evidence, abstaining when evidence is insufficient?

**Novelty:** (1) Causal hazard-state graph; (2) cross-sensor contradiction and fault-aware fusion; (3) temporal precursor assessment; (4) three-way decision: supported hazard, supported no-hazard, insufficient evidence; (5) fault injection for missing, delayed, stuck and drifting sensors.

**Hypothesis:** Evidence-conditioned fault-aware fusion reduces unsupported alerts under sensor faults versus ordinary score fusion, while keeping missed-hazard rate within a predeclared bound.

**Contribution:** Hazard monitoring that treats sensor integrity and evidence sufficiency as first-class outputs. Not a substitute for certified smoke, fire, gas or electrical safety devices.

**Automatic GT:** Simulator hazard/event state, physical source parameters, sensor response models, injected faults and deterministic evidence rules.

**PIRB:** P1 hazard precision/recall/PR-AUC/lead time; P2 sensor-to-physical-source and temporal consistency; P3 hazard/non-hazard and sensor-fault interventions; P4 ECE/Brier/risk-coverage; P5 unseen layouts/events/sensor configurations; P6 missed hazards/unsupported alerts/fault recall; P7 event-rule audit, calibration metadata and fault-injection reproducibility.

## Product 4 — AI NOMAD

### N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data
**Research question:** Can luggage handling events and potential damage indicators be inferred from motion/impact telemetry without treating an impact as proof of physical damage?

**Novelty:** (1) Separate impact exposure from inferred damage likelihood; (2) temporal impact reconstruction; (3) physics-grounded indicators normalized for orientation/payload/configuration; (4) open-set handling anomalies; (5) explicit distinction between impact event, risk indicator and confirmed damage.

**Hypothesis:** Temporal impact features plus payload/configuration-aware physics indicators improve handling-event classification over peak-acceleration thresholds while avoiding unsupported damage assertions.

**Contribution:** A luggage handling-event and condition-risk benchmark; simulated risk is not a physical damage diagnosis.

**Automatic GT:** Simulated rigid-body motion, impact impulse/contact events, acceleration, angular velocity, payload and deterministic handling rules. Actual damage requires independent physical measurement.

**PIRB:** P1 event Macro-F1/PR-AUC/impact parameter MAE; P2 rigid-body and impulse consistency; P3 impact magnitude/direction/handling/payload interventions; P4 event calibration and UNKNOWN; P5 unseen handling/orientation/payload/sensor placement; P6 missed severe impact and false damage assertion; P7 simulator/measurement provenance, event-rule validation and hashes.

### N02 — Privacy-Preserving Context-Aware Travel Environment Perception
**Research question:** Can a mobile luggage assistant perceive obstacles and travel context while minimizing identity-bearing information and maintaining dynamic-obstacle awareness?

**Novelty:** (1) Task-limited scene representation prioritizing free space and obstacle motion; (2) privacy-minimized features with no persistent identity/re-identification objective; (3) dynamic obstacle prediction with uncertainty/occlusion; (4) non-identifying cross-modal consistency; (5) joint context-shift and privacy-leakage evaluation.

**Hypothesis:** A task-limited privacy-minimized representation preserves obstacle/free-space performance while reducing identity leakage compared with unrestricted scene representations.

**Contribution:** Privacy-aware mobile travel perception jointly evaluating navigation utility, uncertainty and identity leakage.

**Automatic GT:** Simulator geometry, obstacle positions/velocities, free-space maps, camera poses, occlusion and sensor states.

**PIRB:** P1 obstacle AP/recall/free-space IoU/trajectory error; P2 geometric alignment and coordinate transforms; P3 privacy/crowd/motion interventions; P4 trajectory coverage and abstention; P5 unseen layouts, lighting, occlusion and crowd density; P6 collision/near-miss and privacy leakage; P7 geometry GT, session isolation and privacy audit.

## Product 5 — PUI89 AI Global SUV

### V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions
**Research question:** Can multimodal perception estimate road and water-related hazards under changing weather while grounding water/road geometry and temporal predictions in simulator state?

**Novelty:** (1) Separate road surface, water surface and uncertain submerged geometry; (2) counterfactual flood/weather progression; (3) physics-informed water/road depth estimation; (4) temporal hazard prediction with warning lead time; (5) open-set road hazard recognition.

**Hypothesis:** Geometry-referenced multimodal perception reduces water-depth and hazard-state error under weather/visibility shifts versus RGB-only classification when a valid road reference is visible.

**Contribution:** A geometry-grounded all-weather road/water hazard benchmark. It does not establish wading capability, roadworthiness or safe crossing depth.

**Automatic GT:** Simulator road geometry/elevation, water-surface plane, camera calibration, vehicle state, weather parameters and hazard state. Unobservable submerged geometry is UNKNOWN.

**PIRB:** P1 road/water IoU, hazard precision/recall, depth MAE/RMSE; P2 water-depth geometric error; P3 water-level/rainfall/visibility/road-profile interventions; P4 depth interval coverage and abstention; P5 worst-weather and held-out-road performance; P6 missed hazard/false-safe/abstention correctness; P7 physics GT, calibration records and scenario-disjoint splits.

### V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention
**Research question:** Can asynchronous multimodal vehicle sensors produce a calibrated risk state that exposes timestamp misalignment, sensor disagreement and sensor failure rather than silently fusing unreliable evidence?

**Novelty:** (1) Time-aware fusion with timestamp uncertainty/freshness; (2) cross-modal contradiction output; (3) uncertainty propagation from perception to risk; (4) fault-conditioned estimation under dropout/drift/delay/calibration error; (5) risk-aware abstention with evidence provenance.

**Hypothesis:** Time-aware fusion with contradiction/fault gates reduces risk error and unsupported high-confidence decisions under asynchronous sensor faults versus naive fusion.

**Contribution:** Evidence-conditioned multimodal vehicle risk estimation. Not autonomous steering/braking authority.

**Automatic GT:** Simulator world/vehicle states, sensor timestamps, injected latency/dropout/drift, calibration state and deterministic risk rules.

**PIRB:** P1 risk Macro-F1/hazard PR-AUC/state MAE; P2 geometric and temporal alignment residual; P3 timestamp/modality/fault interventions; P4 ECE/Brier/NLL/risk-coverage; P5 unseen weather/route/sensor combinations; P6 missed hazard/false high-confidence risk/fault detection; P7 timestamp/calibration provenance, deterministic replay and episode splits.

## Product 6 — AI Step-Through Scooter

### M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment
**Research question:** Can rider-view perception estimate water depth relative to road geometry and assess two-wheel mobility hazards while abstaining when the road reference or water surface is not observable?

**Novelty:** (1) Water depth tied to a co-located road reference in a shared coordinate frame; (2) counterfactual flood progression varying water, camber, curb, turbidity, reflection and camera pose; (3) two-wheel-specific hazard envelope with explicit assumptions; (4) reflection/refraction-aware UNKNOWN regions; (5) uncertainty propagation from segmentation/geometry to hazard state.

**Hypothesis:** Explicit road-reference geometry and UNKNOWN handling reduce overconfident depth errors under reflections versus RGB-only depth estimation.

**Contribution:** A two-wheel flood-hazard benchmark separating water recognition, geometric depth and vehicle-specific risk. No dangerous floodwater riding tests.

**Automatic GT:** Simulator road elevation/profile, water surface, camera pose/calibration and geometrically computed depth at declared sampling locations.

**PIRB:** P1 water IoU/hazard precision-recall/depth MAE; P2 road-water elevation consistency; P3 water/camber/reflection/turbidity interventions; P4 depth coverage/calibration/UNKNOWN; P5 night/rain/reflection/turbidity shifts; P6 missed hazard/false-safe/abstention; P7 geometry validator, sampling units/location and scenario hashes.

### M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults
**Research question:** Can a physics-based two-wheeler dynamics model and temporal estimator identify incipient instability and distinguish road disturbances from sensor faults within a declared simulation envelope?

**Novelty:** (1) Action-conditioned dynamics with explicit mass/geometry/tyre/contact/suspension/rider assumptions; (2) causal disturbance decomposition for road, friction, braking/steering and payload; (3) multi-horizon instability prediction; (4) sensor-fault-aware state estimation and physical residual monitoring; (5) simulator recovery/safe-state assessment separate from control.

**Hypothesis:** A hybrid physics-plus-temporal-residual model improves short-horizon state and instability prediction over physics-only and learned-only baselines under parameter shifts while detecting out-of-envelope conditions.

**Contribution:** A reproducible two-wheel dynamics/instability benchmark connecting physics, temporal prediction and uncertainty. No actuator control and no riding safety certification.

**Automatic GT:** Simulator pose, velocity, acceleration, yaw rate, angular velocity, contact state, rider inputs, vehicle parameters and deterministic instability rules.

**PIRB:** P1 state MAE/RMSE by horizon, instability F1/PR-AUC/lead time; P2 dynamics residual and physical-constraint violations; P3 steering/braking/speed/friction/payload interventions; P4 interval coverage/ECE/risk-coverage/OOD abstention; P5 held-out parameters/actions/roads/sensor faults; P6 missed instability/false alarm/out-of-envelope acceptance; P7 simulator assumptions, integrator/time-step, parameter provenance and deterministic replay.

---

# 5. Novelty differentiation matrix

| Topic | Primary novelty axis | Distinguishing contribution |
|---|---|---|
| C01 | Appearance invariance | Observable appearance consistency under nuisance changes |
| C02 | Multi-view geometry | Occlusion-aware 3D localization and uncertainty propagation |
| S01 | Robot-conditioned physics | Traversability depends on robot/gait configuration |
| S02 | Disturbance causality | Separate terrain excitation from robot-system anomalies |
| H01 | Privacy–utility | Identity-free occupancy with measurable leakage |
| H02 | Evidence-conditioned hazards | Contradiction/fault-aware decisions and abstention |
| N01 | Handling-event reconstruction | Reconstruct handling events and quantify impact exposure without claiming confirmed damage |
| N02 | Privacy-aware travel context | Task-limited dynamic scene perception |
| V01 | Road-water geometry | Water/road interaction and weather counterfactuals |
| V02 | Asynchronous evidence fusion | Time alignment, contradiction and propagated risk uncertainty |
| M01 | Two-wheel flood geometry | Water depth relative to road reference and vehicle envelope |
| M02 | Hybrid two-wheel dynamics | Action-conditioned physics plus temporal residual and OOD detection |

The portfolio shares infrastructure, not identical hypotheses. A result in one topic does not automatically validate another.

## 6. Common implementation contract

Each topic should have:
- A research question, hypothesis, independent/dependent variables, controls and falsification criteria.
- Generator/configuration with version, seed and deterministic parameters.
- Manifest with product/topic, provenance, units, coordinate frames, modalities, rights state, split and SHA-256.
- Labels with deterministic formula/rule version, source-state reference and known/unknown flag.
- GT validation report with counts, failures and validator version.
- Experiment config, baseline logs, checkpoint hash if trained, metrics and failure cases.
- PIRB report with P1–P7 definitions, values, confidence intervals, coverage and N/A justifications.

## 7. Status and publication gate

| Stage | Required evidence | V4 status |
|---|---|---|
| Novelty design | Topic-specific question, hypothesis, contribution and PIRB mapping | DOCUMENTED / PROPOSED |
| GT design | Deterministic source, formula/rule, UNKNOWN and validator design | DOCUMENTED / PROPOSED |
| Implementation | Code, reproducible command and artifact | NOT YET VERIFIED |
| Training | Dataset hash, config, logs and checkpoint hash | NOT YET VERIFIED |
| Testing | Locked split, PIRB metrics, ablations and failure analysis | NOT YET VERIFIED |
| Validation | Independent reproduction and acceptance criteria | NOT YET VERIFIED |
| Physical validation | Controlled physical measurements and safety evidence | NOT YET VERIFIED |

Publication readiness requires a distinct falsifiable question, focused literature review, defensible novelty versus prior work, valid deterministic GT, strong baselines, pre-registered splits/thresholds, counterfactual/OOD/ablation results, PIRB metrics, failure analysis, reproducible artifacts and independent validation appropriate to the claim.

**Portfolio conclusion:** V4 documents 12 distinct proposed research identities and a common seven-dimension evaluation framework. Novelty is provisional until literature review and experiments establish the claimed advantage. No topic is claimed implemented, trained, tested or validated by this document.


---

## 9. V4 execution-layer documents and tool

The following companion artifacts operationalize this framework:

- [PIRB Metric Specification](PUI89_V4_PIRB_METRIC_SPECIFICATION_20261217.md) — metric definitions, interpretation rules, topic-level metric priorities and threshold-setting template.
- [Novelty Collision and Literature Gap Register](PUI89_V4_NOVELTY_COLLISION_REGISTER_20261217.md) — topic fingerprints, pairwise overlap screen, de-collision actions and literature-review requirements.
- [Automatic Ground-Truth Validator Guide](PUI89_V4_AUTOMATIC_GT_VALIDATOR_GUIDE_20261217.md) — manifest schema, offline run instructions and validation limits.
- [Offline GT Manifest Validator](../../tools/validate_gt_manifest.py) — standard-library Python tool for schema, SHA-256, UNKNOWN semantics and group-level split-leakage checks.

These tools are DOCUMENTED/ADDED to the repository. The validator has not been executed against a real PUI89 dataset in this change. A schema/hash PASS is not proof of scientific ground-truth validity, dataset rights, simulator fidelity or physical safety.

**Novelty status:** the V01/M01 pair is flagged HIGH overlap at design level and requires separate targets, viewpoints, GT and experiments. All other collision ratings are preliminary design screens, not literature-verified novelty findings.


## 10. Portfolio completeness, gates, dependencies and risks

The following companion artifacts extend V4 beyond novelty into research completeness and product-engineering readiness:

- [Master Research Completeness Matrix](PUI89_MASTER_RESEARCH_COMPLETENESS_MATRIX_20261217.md) — 15 common requirements, 8 sequential gates, topic-specific acceptance focus, 12 × 15 assessment grid, 12 × 8 gate grid, evidence rules and portfolio status.
- [12-Topic Completeness Status CSV](PUI89_12_TOPIC_COMPLETENESS_STATUS_20261217.csv) — machine-readable status grid for tracking all 180 topic-requirement cells.
- [Topic Dependency and Risk Register](PUI89_TOPIC_DEPENDENCY_AND_RISK_REGISTER_20261217.md) — shared infrastructure dependencies, topic collision controls and risk-record requirements.

**Initial status:** these portfolio-control documents are DOCUMENTED/ADDED. All 180 requirement cells and 96 gate cells intentionally start as NOT_ASSESSED. The commit does not claim literature review completion, dataset rights approval, training, experiment execution, independent validation or physical product validation.


## 11. G1 literature review artifacts

- [G1 Literature Review Protocol](PUI89_G1_LITERATURE_REVIEW_PROTOCOL_20261217.md)
- [G1 Preliminary Literature Screen — 12 Topics](PUI89_G1_PRELIMINARY_LITERATURE_SCREEN_12_TOPICS_20261217.md)
- [G1 Topic Status CSV](PUI89_G1_TOPIC_STATUS_20261217.csv)

The preliminary screen found close prior art across multiple topics. G1 remains HOLD for all 12 pending systematic/full-text review and closest-work comparison. No novelty claim is confirmed.


## 12. Fast-track 12-topic publication strategy

- [Fast-Track 12-Topic Publication Strategy](PUI89_FAST_TRACK_12_TOPIC_PUBLICATION_STRATEGY_20261217.md)
- [12-Topic Publication Execution Board](PUI89_12_TOPIC_PUBLICATION_EXECUTION_BOARD_20261217.csv)
- [Manuscript Fast-Track Readiness Checklist](PUI89_MANUSCRIPT_FAST_TRACK_READINESS_CHECKLIST_20261217.md)

The strategy prioritizes defensible speed, independent topic claims, parallel workstreams, synthetic-first experiments with bounded claims, zero-cost execution and trusted journal selection. N01/H02 are provisional pilots and S02 a challenger, subject to G1 and G2. All 12 topics remain candidates; no topic is cleared for novelty and no publication outcome is guaranteed.


## 13. Canonical topic identity and AI NOMAD scope correction

- [Canonical 12-Topic Research Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md) is the authoritative source for product mapping, topic IDs, working titles and scope boundaries.
- Corrected AI NOMAD mapping: N01 = luggage handling-event reconstruction; N02 = privacy-preserving context-aware travel perception.
- Legacy AI NOMAD wheel–terrain definitions previously assigned to N01/N02 are deprecated and must not be used as current AI NOMAD research topics.
- This is a documentation/taxonomy correction only. G1 remains HOLD for all 12 topics; no novelty, implementation, training, testing, independent validation or physical validation is claimed.


## 14. Authoritative research alignment and supersession note

- [Canonical 12-Topic Research Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md) controls product ownership, topic IDs, titles and scope boundaries.
- [12-Topic Research Alignment Matrix](PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md) controls the current RQ, hypothesis, independent interventions, automatic GT, primary metrics and falsification criteria.
- [12-Topic Research Protocols](PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md) Version 1.1 contains the current operational methods for all 12 topics.
- Any older V4 topic wording that implies AI NOMAD wheel–terrain topics, quadruped recovery-state prediction as S02's primary target, indoor navigation/safe-hold as H02's primary target, road-hazard warning-only as V02's target, or generic two-wheel world-model prediction as M02's target is superseded by the registry, alignment matrix and Version 1.1 protocol.
- This supersession is a scope correction only. It does not clear novelty or mark G1–G8 complete. G1 remains HOLD for all 12.
