# PUI89 Twelve-Topic Q1 Research Portfolio & Academic Collaboration Framework

## 1. Purpose and boundary

This framework maps 11 active research topics across PUI89's six products; topic allocation is product-specific. Shared AI Core remains common infrastructure, not a seventh product. Every paper needs its own research question, literature review, rights-cleared dataset, protocol, experiment records, statistical analysis and claim-to-evidence matrix.

These are research candidates, not completed experiments. Review literature and data feasibility across all topics in parallel, then advance a lead study when its evidence is ready. PUI89 may discover and lawfully intake genuine media from any country, including China, subject to privacy, provenance and explicit commercial AI-training rights. This media-origin neutrality does not change the separate exclusion on China-origin/China-controlled models, weights, software, tools, cloud, hardware, suppliers or technology partners. No paid services/purchases, Kaggle, or training on unclear/unapproved material. Follow the [PUI89 Q1 Research Quality and Publication Standard](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/research/PUI89_Q1_RESEARCH_QUALITY_AND_PUBLICATION_STANDARD_V1.0.md); Q1 acceptance is never guaranteed.

## 2. Twelve candidate topics

### Product 1 — Coconut Harvest AI

**C01 — Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features**
- **Question:** Can observable image features and temporal visual changes consistently group coconuts into four appearance stages—young green, mature green, yellow and brown—across trees, orchards, capture sessions and lighting, while assigning `UNKNOWN` when evidence is insufficient?
- **Candidate contribution:** A reproducible, zero-human-annotation and zero-pseudo-label pipeline deriving appearance-stage outputs from directly measured visual features, deterministic colour/texture rules and temporal measurements, with uncertainty-aware abstention. This is appearance-stage classification only; it does not establish biological maturity, internal quality or harvest readiness.
- **Evidence:** Rights-cleared orchard images/video; tree/orchard/session metadata; calibrated colour references or other traceable measurements where available; deterministic feature/rule records; borderline-case and UNKNOWN protocol; distance and lighting coverage. Without an independent reference, report repeatability and consistency—not classification accuracy or biological validity.
- **Evaluation:** Compare transparent deterministic rule sets and measured-feature baselines; report cross-tree/orchard/session consistency, temporal stability, abstention/coverage, calibration where independently measurable and local inference cost. Do not use clustering outputs or model predictions as labels or ground truth.
- **Validation:** Hold out complete trees/orchards/sessions; test shade, glare, occlusion and distance. Report uncertainty and failure cases. Image classification alone does not prove biological maturity or harvesting performance.

**C02 — Uncertainty-Aware Coconut Detection, Range Estimation and Robotic Harvest-Target Localization**
- **Question:** Can perception estimate the position and uncertainty of a selected coconut/cluster relative to the proposed non-climbing, crane-like harvesting arm?
- **Candidate contribution:** Joint detection, geometric/range estimation and uncertainty propagation to target pose, with reject/recapture behaviour when evidence is insufficient.
- **Evidence:** Rights-cleared synchronized RGB/depth or calibrated multi-view data; camera/arm calibration; independently measured range/pose references; orchard geometry and occlusion records.
- **Evaluation:** Detection-plus-geometry baseline versus learned/hybrid localization; detection AP, range MAE/RMSE, 3D target error, calibration and safe-rejection rate.
- **Validation:** Independent orchards and sensor setups. Software estimates do not prove arm accuracy or safe physical harvesting.

### Product 2 — PUI89 Sentinel (four-legged inspection robot)

**S01 — Automatic Terrain Perception and Uncertainty-Aware Traversability Assessment for Quadruped Inspection Robots**
- **Question:** How reliably can multimodal perception identify terrain properties and estimate whether a quadruped inspection robot can traverse a candidate surface or route segment, while expressing uncertainty and abstaining when evidence is insufficient?
- **Candidate contribution:** Automatic terrain perception and uncertainty-calibrated traversability assessment using visual, depth/LiDAR and available inertial/joint/foot signals, with an explicit UNKNOWN/ABSTAIN state and safe-hold recommendation.
- **Automatic label generation:** Generate labels only from directly measured sensor signals, calibrated geometry, pre-registered deterministic rules, physical constraints and traceable metadata. Terrain descriptors may include measured slope, roughness, step height and obstacle geometry. Traversability outcome labels require independently recorded controlled-trial outcomes or a clearly bounded physics/simulation reference; keep simulation labels separate from hardware outcomes. No clustering-derived, model-generated or other pseudo-labels.
- **Evidence:** Rights-cleared or owner-generated synchronized quadruped sequences; sensor calibration/time-sync metadata; terrain geometry and robot configuration, payload, speed, route and trial metadata. Third-party robot datasets are reference/transfer evidence only until task, sensor and hardware equivalence are demonstrated.
- **Evaluation:** RGB-only, geometric/depth-only, conventional traversability and multimodal-fusion baselines; terrain macro-F1, traversability AUROC/AUPRC and F1 where independent outcome labels exist, false-safe rate, calibration (ECE/Brier), abstention coverage, cross-surface generalization and inference latency. Physical traversal claims require controlled hardware trials; simulation and offline datasets must be reported separately.
- **Validation:** Separate robot/site/mission sessions; wet, loose, uneven and low-friction surfaces. Report simulation separately from physical trials.

**S02 — Balance-Loss Prediction and Recovery-State Assessment for Safe Quadruped Inspection**
- **Question:** Can a robot detect precursors and stages of balance loss and assess recovery readiness before resuming inspection?
- **Candidate contribution:** A measurable state taxonomy: stable, degraded balance, recovery attempt, recovered, and safe-stop/failed recovery; uncertainty-aware state transitions.
- **Evidence:** Approved controlled trials or validated simulation; synchronized IMU, joint, foot-contact and body-pose signals; predefined perturbation protocol; independent instrumented event references derived from synchronized sensor thresholds/physical criteria or external measurement; safety review.
- **Evaluation:** Threshold/state-machine and temporal-classifier baselines; event F1, warning lead time, false recovery declarations, recovery success and safe-stop rate.
- **Validation:** No unsafe uncontrolled falls. Simulation and physical results remain separate; do not claim autonomous recovery before hardware demonstration.

### Product 3 — AI HOME Safety Robot

**H01 — Privacy-Preserving, Identity-Free Perception for Shared Residential Common Areas**
- **Question:** Can occupancy, obstacle and activity-context cues be estimated in lobbies and corridors without identifying residents?
- **Candidate contribution:** Task-specific perception that suppresses identity-bearing information while retaining evidence needed for occupancy and obstacle awareness.
- **Evidence:** Lawfully collected, privacy-reviewed common-area RGB/depth/thermal or approved sensor data; documented consent/legal basis, minimisation, retention and access controls. No face recognition or resident profiling.
- **Evaluation:** Conventional task detector versus privacy-transformed/identity-suppressed pipeline; occupancy and obstacle metrics, task utility and privacy-leakage audit.
- **Validation:** Independent building/layout holdout and privacy review. A privacy claim needs a threat model and tests.

**H02 — Uncertainty-Aware Human-Aware Indoor Navigation and Safe-Hold Decisions**
- **Question:** Does uncertainty-aware perception and planning improve navigation reliability around people, doorways and dynamic obstacles versus fixed-threshold navigation?
- **Candidate contribution:** A measurable safe-hold or human-review policy when perception, free-space estimates or human motion are uncertain.
- **Evidence:** Repeatable simulation and, when available, controlled physical trials across corridors, lobbies, doorways, lighting, moving people and sensor-dropout conditions.
- **Evaluation:** Geometric-navigation and fixed-threshold baselines; task completion, intervention, minimum clearance, near-miss/contact events, false safe-go decisions and recovery.
- **Validation:** Separate simulation from physical results; independent layouts; human-factors/safety review. No enforcement or identity-recognition claims.

### Product 4 — AI NOMAD (compact four-wheel mobile assistant)

**N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data**
- **Question:** Can synchronized inertial and contact-sensor signals reconstruct luggage handling events and quantify impact exposure across payload, orientation and handling conditions?
- **Candidate contribution:** A reproducible temporal event-reconstruction method with physics-derived labels and explicit uncertainty/UNKNOWN handling.
- **Evidence:** Synthetic rigid-body simulator state, contact events/impulses, IMU signals, sensor transforms and deterministic event rules. Physical measurements remain separate.
- **Evaluation:** Event Macro-F1, event boundary error, impact impulse error, calibration, UNKNOWN coverage, held-out payload/surface robustness and fault-injection results.
- **Validation:** Episode- and configuration-disjoint tests, independent physical reference only if later collected. Impact exposure is not damage diagnosis.


### Product 5 — PUI89 AI Global SUV (driver-assistance research only)

**V01 — Evidence-Grounded, Uncertainty-Aware Multimodal Temporal World Modeling for Predictive Road-Hazard Intelligence**
- **Question:** Can temporal fusion of road-scene evidence and available vehicle/context signals predict hazards earlier and with better-calibrated uncertainty than frame-based perception?
- **Candidate contribution:** Temporal world-state estimation that preserves evidence provenance, uncertainty and missing/conflicting sensor information for driver warnings.
- **Evidence:** Rights-cleared multimodal road data grouped by route/drive/time, sensor metadata and independently instrumented event records; water-depth reference only where measured and independently documented.
- **Evaluation:** Frame-based detector, temporal baseline and context-aware baseline; event recall at fixed false-alert rate, warning lead time, calibration, false alerts per driving hour and edge latency.
- **Validation:** Hold out complete routes/drives and adverse-weather conditions. Advisory warnings only; no steering, throttle or braking claims. The 700 mm wading figure remains a proposed target, not evidence.

**V02 — ECHO-Safe: Evidence-Conditioned Self-Challenging Intelligence for Reliable Road-Hazard Warnings**
- **Question:** Can a warning model test the consistency and sufficiency of its evidence before issuing a high-confidence hazard warning?
- **Candidate contribution:** Evidence challenge checks, conflict detection, uncertainty calibration and abstention to reduce unsupported warnings without unacceptable missed hazards.
- **Evidence:** Rights-cleared route-separated hazard data with annotated evidence conflicts, sensor dropouts, ambiguous scenes and hard negatives; predeclared challenge cases.
- **Evaluation:** Standard confidence-threshold, calibration-only and evidence-check baselines; unsupported-alert rate, missed-event rate, calibration, abstention coverage and warning delay.
- **Validation:** Predefine challenge cases and test set before tuning; independent route/weather evaluation. Do not present self-challenging as verified until tested.

### Product 6 — PUI89 AI Step-Through Scooter (petrol-primary Mild Hybrid; advisory AI)

**M01 — Uncertainty-Aware Multimodal Flood-Hazard Perception and Water-Depth Estimation for Rider Risk Assessment**
- **Question:** Can rider-view imagery and permitted contextual sensors detect flood hazards and estimate water depth with uncertainty under two-wheel viewpoint variation?
- **Candidate contribution:** Fuse visual water-surface cues, road geometry and independent depth references; distinguish hazard classification from measured depth estimation and abstain when depth is unobservable.
- **Evidence:** Rights-cleared rider-view footage; safe controlled collection; independently measured depth references; road/surface/weather metadata; privacy review and route/session splits.
- **Evaluation:** Visual-classifier and geometry baselines; hazard precision/recall, depth MAE/RMSE only on valid ground truth, warning lead time, calibration and false-alert rate.
- **Validation:** No deliberate riding through dangerous floodwater. Use controlled shallow-water facilities or safe observational data; car footage is not scooter validation. The 20 cm target remains proposed, not validated.

**M02 — Action-Conditioned Hybrid World Models for Predictive Mobility in Two-Wheelers**
- **Question:** Can a hybrid learned/physics-informed temporal model predict short-horizon two-wheel vehicle state under rider inputs and changing road conditions, with useful uncertainty for advisory assistance?
- **Candidate contribution:** Combine vehicle-dynamics constraints with learned temporal prediction, operating-domain checks and uncertainty-aware warnings.
- **Evidence:** Rights-cleared or owner-generated synchronized rider input, speed, inertial, wheel/vehicle state and road context; calibrated sensors; Mild Hybrid configuration where relevant.
- **Evaluation:** Physics/kinematic, temporal-neural and hybrid baselines; state-prediction MAE/RMSE, calibration, horizon-wise error, OOD detection and advisory-warning utility.
- **Validation:** Controlled closed-course testing with safety oversight and held-out riders/routes/conditions. Advisory only; no autonomous steering, throttle or braking.

## 3. Sequencing

| Product | Initial candidate | Follow-on | Main dependency |
|---|---|---|---|
| Coconut | C01 maturity assessment | C02 target localization/range | Independent measured references and calibrated depth/pose ground truth |
| Sentinel | S01 terrain/slip | S02 balance/recovery | Instrumented quadruped trials and safety protocol |
| AI HOME | H01 identity-free perception | H02 human-aware navigation | Privacy-reviewed common-area data and controlled trials |
| SUV | V01 temporal hazard world model | V02 evidence-conditioned self-challenge | Route-separated multimodal data and event labels |
| Scooter | M01 flood hazard/depth | M02 action-conditioned hybrid world model | Safe rider-view data, measured depth and vehicle-state telemetry |

The first topic in each pair is the recommended initial candidate. Do not run all 12 in parallel. Screen literature and feasibility across all candidates, then select one lead study with a genuine gap, lawful data access, measurable ground truth, a cost-free implementation path and feasible validation.

## 4. Academic collaboration and authorship

### Founder / research initiator
The founder may lead product-problem definition, research direction, system requirements, data-source coordination, dataset governance, technical implementation, experiments, interpretation and manuscript drafting, to the extent actually performed and documented.

### Dr. Olarik Surinta — potential academic collaborator
**Status: INVITED / NOT YET CONFIRMED.** No supervisory role, collaboration, authorship, availability or endorsement is assumed.

If he agrees, useful academic contributions could include:
1. Challenge and refine the research question and contribution.
2. Review recent literature and whether the gap is defensible.
3. Critique methodology, baselines, ablations and evaluation protocol.
4. Review statistical design, sample-size rationale, uncertainty and interpretation.
5. Critically review results, limitations and manuscript drafts.
6. Advise on journal scope and submission readiness.

He should not be expected to acquire all data, run all experiments or guarantee Q1 acceptance. Agree scope and time commitment in advance.

### Authorship rules
- Authorship is decided separately for each paper based on actual substantial scholarly contribution and the journal's policy.
- A second-author position is proposed, not reserved. It is appropriate only if the collaborator contributes sufficiently, reviews/approves the final manuscript and accepts accountability for their contribution.
- Sending or receiving a topic/document alone is not an authorship contribution.
- Use a CRediT contribution statement; agree provisional roles before substantial joint work and confirm final order before submission.
- Limited advice may merit acknowledgement rather than authorship, with permission.
- Never list a person or institution as collaborator, supervisor or author without consent.

### First collaboration milestone
Offer one bounded task, not all 12 active topics at once: ask for review of a one-page brief on the strongest candidate, focusing on (a) research gap, (b) novelty against recent work, (c) methodology and (d) publication suitability. If interested, agree the next contribution and authorship expectations in writing.

## 5. Mandatory evidence gates for every topic

1. **Literature:** current reproducible search and claim-to-source matrix; novelty remains unconfirmed until reviewed.
2. **Rights and ethics:** exact asset-level permission for lawful acquisition, commercial AI/ML training and adaptation, provenance, privacy/consent and publication rights. Media country is not a veto; apply the separate non-media technology-origin exclusion to PUI89's models, software, tools, cloud and hardware.
3. **Ground truth:** defensible labels derived from the five approved automatic methods, independent physical/reference measurements where required, uncertainty and an explicit UNKNOWN policy. Human annotation and pseudo-labels are prohibited.
4. **Protocol:** unit of analysis, sample-size/power or precision rationale, primary endpoint, inclusion/exclusion, grouped split, baselines and statistical plan frozen before final test access.
5. **Experiments:** reproducible code/model/data versions, local cost-free execution, baselines, ablations, robustness, failure cases and resource measurements.
6. **Independent review:** reviewer not responsible for implementation checks protocol, rights, statistics, interpretation and claim-to-evidence traceability.
7. **Manuscript:** complete reporting, author consent, ethics/data/funding/COI declarations and current journal scope/indexing/quartile verification.

A Q1 target is not a guarantee. Never invent results, sample counts, novelty, citations, journal quartiles or author agreement.

## 6. Status snapshot

| Workstream | Status |
|---|---|
| Twelve candidate topics mapped to six products | DOCUMENTED — PROPOSED |
| Literature-gap confirmation for all 12 | NOT YET VERIFIED |
| Asset-level commercial + ML rights clearance | NOT YET VERIFIED |
| Dataset acquisition and automatic label generation | NOT STARTED / NOT EVIDENCED |
| Frozen train/validation/test splits | NOT STARTED |
| Model training and empirical testing | NOT STARTED / NOT EVIDENCED |
| Physical validation | NOT STARTED / NOT EVIDENCED |
| Dr. Olarik collaboration | INVITED / NO RESPONSE RECORDED |
| Author order | NOT AGREED |
| Q1 readiness or acceptance | NOT ESTABLISHED |

**Next sequence:** literature screen all 12 → score feasibility/rights → choose one lead study → prepare one-page academic review brief → clear its data and freeze protocol → run a reproducible pilot only after all gates pass.

## 7. Governance and non-actions

This framework does not download or approve datasets, grant licences, authorise paid services, purchase hardware, run training, claim physical validation, contact academics, send email, appoint co-authors, merge code or publish product claims. Continue to use feature branches and Draft PRs for review. Do not merge or deploy without explicit founder approval.


## 7. PUI89 Automatic Label Generation Standard — all 12 active topics

Mandatory across C01–M02: automatic labels only; no human annotation, manual correction, expert-created labels, model-generated pseudo-labels, clustering-derived pseudo-labels or invented ground truth. Use only (1) direct sensor measurements, (2) calibrated geometry, (3) deterministic rules, (4) physics-based constraints/models, and (5) traceable metadata/reference records. Record provenance, calibration, synchronization, formula/rule version, timestamp, uncertainty and eligibility for every label. Assign UNKNOWN/abstain when evidence is insufficient.

Independent ground truth must come from a separately measured reference, traceable physical outcome or independently governed reference record. If absent, report repeatability/consistency only; do not claim accuracy or physical validity. See [PUI89 Automatic Label Generation Matrix — 12 active topics](PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.md).

## 8. Canonical 12-topic correction — 2026-12-20

The canonical registry dated 2026-12-19 supersedes earlier draft titles and scopes in this historical framework. The exact active portfolio is:

| C01 | Coconut Harvest AI | Automatic Coconut Appearance-Group Classification under Visual Variations |
| C02 | Coconut Harvest AI | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| S01 | PUI89 Sentinel | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| S02 | PUI89 Sentinel | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| H01 | AI HOME | Privacy-Preserving Identity-Free Occupancy Estimation |
| H02 | AI HOME | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| N01 | AI NOMAD | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| N02 | AI NOMAD | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage |
| V01 | PUI89 AI Global SUV | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| V02 | PUI89 AI Global SUV | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| M01 | AI Step-Through Scooter | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| M02 | AI Step-Through Scooter | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

In particular, AI NOMAD N01 is luggage handling-event reconstruction and N02 is thermal-model-residual cooling-degradation detection with energy-aware control. Remove all 12-topic language and do not use earlier N01 wheel-terrain/N02 mobility-failure definitions as current topics. Sentinel S02, AI HOME H02 and SUV V02 also follow the canonical registry above; the former “ECHO-Safe” V02 name is retired. This correction does not imply novelty clearance, implementation or validation.
