> **CANONICAL SCOPE NOTICE — 19 December 2026:** This artifact originated under an earlier 12-topic portfolio. The active portfolio is now **11 research topics across six products**. **N02 is RETIRED with no replacement**; AI NOMAD has N01 only. Shared AI Core is infrastructure, not a research topic. Follow [PUI89 Canonical 11-Topic Registry](../q1-publication/PUI89_CANONICAL_11_TOPIC_REGISTRY_20261218.md) for all current IDs, titles, product mappings and scope boundaries. This notice does not establish implementation, testing, novelty clearance or validation.

---

# PUI89 Academic Review Package — 12 Candidate Topics, 6 Recommended Lead Papers

**Prepared:** 2026-12-05  
**Status:** FOR ACADEMIC REVIEW ONLY — all topics are proposed; no novelty, data rights, experimental results, Q1 suitability or collaboration is yet established.

## 1. Executive overview

PUI89 has six active product research areas and twelve candidate paper topics (two per product). This package identifies one recommended first paper per product to make academic discussion manageable. The six lead candidates are **C01, S01, H01, N01, V01 and M01**. The paired topics are follow-on studies, not simultaneous commitments.

The selection is provisional. Each lead paper must pass four initial tests before implementation: (1) a defensible literature gap, (2) lawful commercial and ML-training rights for every data asset, (3) measurable ground truth, and (4) a feasible, cost-free local experiment and validation plan. No dataset is approved by this document.

**Portfolio strategy:** establish measurable perception/state-estimation foundations first; then progress to localization, recovery, navigation or predictive world-model work. Shared AI Core is common infrastructure, not a seventh product.

## 2. Six recommended first papers

### C01 — Coconut Harvest AI
**Grounded and Uncertainty-Aware VLM for Four-Stage Coconut Maturity Assessment**

- **Research question:** Can a grounded vision-language approach distinguish Young Green, Mature Green, Yellow and Brown coconuts across independent trees, orchards, sessions and lighting, while abstaining on ambiguous fruit?
- **Potential contribution:** Four-stage maturity reasoning with visual grounding, calibrated uncertainty and expert adjudication; explicitly avoid colour-only classification.
- **Minimum evidence:** Rights-cleared orchard images/video; tree/orchard/session metadata; expert-reviewed maturity labels; borderline-case adjudication; capture distance and lighting metadata. Appearance-only labels may be insufficient where agronomic maturity requires other evidence.
- **Primary evaluation:** Macro-F1, balanced accuracy, per-class precision/recall, calibration and selective risk/coverage; compare a conventional vision baseline and appropriate VLM baseline.
- **Validation design:** Group-disjoint test sets by tree/orchard/session; report cultivar, season, shade, glare, occlusion and distance. Classification does not establish robotic harvesting performance.
- **Main feasibility risk:** Expert ground truth and genuinely independent orchard data may be difficult to obtain.

### S01 — PUI89 Sentinel
**Multimodal Terrain-State Estimation and Slip-Aware Locomotion for a Quadruped Inspection Robot**

- **Research question:** How reliably can visual, depth/LiDAR, inertial and available joint/foot signals identify terrain, traction loss and locomotion degradation?
- **Potential contribution:** Evidence-fused terrain/contact-state estimation with calibrated uncertainty and a safe-hold recommendation.
- **Minimum evidence:** Rights-cleared or owner-generated synchronized quadruped sequences; terrain and slip labels; robot configuration, speed, payload, foot-contact and trial metadata.
- **Primary evaluation:** Terrain macro-F1, slip precision/recall, detection delay, calibration and cross-surface generalization; compare single-modality, conventional and fusion baselines.
- **Validation design:** Hold out complete robot/site/mission sessions; include controlled wet, loose, uneven and low-friction surfaces. Report simulation and physical results separately.
- **Main feasibility risk:** Third-party robot data may not transfer to Sentinel's hardware; instrumented, safe trials may be needed.

### H01 — AI HOME
**Privacy-Preserving, Identity-Free Perception for Shared Residential Common Areas**

- **Research question:** Can occupancy, obstacle and activity-context cues be estimated in lobbies and corridors without identifying residents?
- **Potential contribution:** Task-specific perception that suppresses identity-bearing information while retaining evidence needed for occupancy and obstacle awareness.
- **Minimum evidence:** Lawfully collected, privacy-reviewed common-area RGB/depth/thermal or approved sensor data; documented consent/legal basis, minimisation, retention and access controls.
- **Primary evaluation:** Occupancy and obstacle metrics, task utility and a defined privacy-leakage audit; compare a conventional task pipeline with an identity-suppressed/privacy-transformed pipeline.
- **Validation design:** Hold out complete buildings/layouts and lighting conditions; independent privacy/threat-model review. No face recognition, resident profiling or enforcement.
- **Main feasibility risk:** Privacy, consent and access permissions may be the limiting factor, not model availability.

### N01 — AI NOMAD
**Learning Adaptive Wheel–Terrain Interaction for a Compact Four-Wheel Mobile Assistant**

- **Research question:** Can wheel-terrain interaction models predict slip, traction loss and mobility degradation across surfaces, slopes and payloads?
- **Potential contribution:** Learn relationships between wheel/IMU/visual observations, terrain state and wheel response for the compact vertical four-wheel platform.
- **Minimum evidence:** Rights-cleared or owner-generated synchronized wheel speed/current, IMU, visual/depth, payload, surface and route records; sensor calibration and ground-truth protocol.
- **Primary evaluation:** Slip MAE/F1, odometry drift, traction-state classification, route completion and energy per distance; compare kinematic/physics and conventional slip-estimator baselines.
- **Validation design:** Hold out routes, surfaces and payloads; repeat controlled trials. Preserve the four-wheel architecture.
- **Main feasibility risk:** Requires trustworthy wheel telemetry and repeated route trials; simulation alone is insufficient for field claims.

### V01 — PUI89 AI Global SUV
**Evidence-Grounded, Uncertainty-Aware Multimodal Temporal World Modeling for Predictive Road-Hazard Intelligence**

- **Research question:** Can temporal fusion of road-scene evidence and available vehicle/context signals predict hazards earlier and with better-calibrated uncertainty than frame-based perception?
- **Potential contribution:** Temporal world-state estimation that preserves evidence provenance, uncertainty and missing/conflicting sensor information for driver warnings.
- **Minimum evidence:** Rights-cleared multimodal road data grouped by complete route/drive/time, sensor metadata and event annotations; water-depth ground truth only when measured and independently documented.
- **Primary evaluation:** Event recall at fixed false-alert rate, warning lead time, calibration, false alerts per driving hour and edge latency; compare frame-based, temporal and context-aware baselines.
- **Validation design:** Hold out complete routes/drives and adverse-weather conditions. Driver advisory only; no steering, throttle or braking control claims.
- **Main feasibility risk:** Dashcam/road datasets may lack synchronized vehicle signals or valid water-depth ground truth. The 700 mm wading figure remains a proposed engineering target, not evidence.

### M01 — PUI89 AI Step-Through Scooter
**Uncertainty-Aware Multimodal Flood-Hazard Perception and Water-Depth Estimation for Rider Risk Assessment**

- **Research question:** Can rider-view imagery and permitted contextual sensors detect flood hazards and estimate water depth with uncertainty under two-wheel viewpoint variation?
- **Potential contribution:** Fuse visual water-surface cues, road geometry and independent depth references; distinguish hazard classification from measured depth estimation and abstain when depth is unobservable.
- **Minimum evidence:** Rights-cleared rider-view footage; safe controlled collection; independently measured depth references; road/surface/weather metadata; privacy review and route/session splits.
- **Primary evaluation:** Hazard precision/recall, depth MAE/RMSE only on valid ground truth, warning lead time, calibration and false-alert rate; compare visual and geometry baselines.
- **Validation design:** Safe observational data or controlled shallow-water facilities; never deliberately ride through dangerous floodwater. Car footage is not scooter validation. The 20 cm target remains proposed, not validated.
- **Main feasibility risk:** Genuine rider-view footage with measured depth references and clear rights may be scarce.

## 3. Remaining six candidate topics

| Product | Topic ID and candidate title | Role in sequence |
|---|---|---|
| Coconut | **C02 — Uncertainty-Aware Coconut Detection, Range Estimation and Robotic Harvest-Target Localization** | Follow-on after maturity perception; needs calibrated depth/pose ground truth and arm/camera calibration |
| Sentinel | **S02 — Balance-Loss Prediction and Recovery-State Assessment for Safe Quadruped Inspection** | Follow-on after terrain/slip state estimation; needs safe controlled perturbation trials and recovery-state labels |
| AI HOME | **H02 — Uncertainty-Aware Human-Aware Indoor Navigation and Safe-Hold Decisions** | Follow-on after identity-free perception; needs controlled navigation trials and human-factors review |
| SUV | **V02 — ECHO-Safe: Evidence-Conditioned Self-Challenging Intelligence for Reliable Road-Hazard Warnings** | Follow-on after temporal hazard modelling; needs predeclared evidence-conflict and hard-negative test cases |
| Scooter | **M02 — Action-Conditioned Hybrid World Models for Predictive Mobility in Two-Wheelers** | Follow-on after flood-hazard perception; needs synchronized rider input, vehicle-state telemetry and safe closed-course protocol |

## 4. Cross-paper research controls

Apply the same minimum controls to every candidate:

1. **Literature and novelty:** reproducible recent-literature search, related-work matrix, explicit gap and baseline selection. Novelty is unconfirmed until independently reviewed.
2. **Rights and provenance:** exact asset-level permission for commercial use and ML training; source authority, original licence, attribution/share-alike obligations, privacy/consent and publication rights. No unclear or non-commercial material; no China-origin/control resources.
3. **Ground truth:** define unit of analysis, annotation guide, annotator agreement, measurement calibration, uncertainty and adjudication.
4. **Leakage-resistant protocol:** split by independent tree/orchard, robot/site/mission, building, route/drive, rider or recording session as appropriate—not random adjacent frames. Freeze primary endpoints, exclusions, sample-size rationale, baselines and statistical plan before final test access.
5. **Reproducibility:** version data, labels, code, model, configuration and environment; record local compute/time; include baselines, ablations, robustness, failure cases and resource use.
6. **Claim discipline:** distinguish Proposed, Specified, Implemented, Tested and Validated. Simulation is not physical validation; perception metrics do not prove product performance.
7. **Publication readiness:** independent review of rights, protocol, statistics and claim-to-evidence traceability; verify journal scope, indexing and current quartile at submission time. Q1 publication is a target, never a guarantee.

## 5. Suggested academic review request

**One bounded first request:** review the six lead candidates at a high level, then select one paper for detailed feedback. For the selected paper, request comments on:

- Is the research question sufficiently focused and scientifically meaningful?
- What recent work most directly challenges the proposed novelty?
- Are the contribution, baselines, ground truth and evaluation metrics defensible?
- What is the minimum viable experiment that could produce publishable evidence?
- Which limitations or risks should be addressed before data collection?

Do not ask an academic to take responsibility for all twelve projects. If there is interest, agree a specific scope, deliverable and time commitment before starting collaboration.

### Potential collaborator and authorship

**Dr. Olarik Surinta — INVITED / NOT YET CONFIRMED.** No response, supervision, collaboration, endorsement or authorship is assumed. This package is a draft for possible academic review; it has not been sent.

A second-author position is not reserved. Authorship must reflect substantial scholarly contribution, final-manuscript approval and accountability under the target journal's rules. Agree roles using CRediT and confirm author order only after actual contributions are clear. Limited advice may warrant acknowledgement, with permission, rather than authorship.

## 6. Current evidence status

| Item | Status |
|---|---|
| Twelve candidate topics mapped to six products | DOCUMENTED — PROPOSED |
| Six recommended lead candidates | PROPOSED — FOR REVIEW |
| Literature gap and novelty | NOT YET VERIFIED |
| Commercial + ML rights for candidate data | NOT YET VERIFIED |
| Data acquisition, annotation and ground truth | NOT EVIDENCED |
| Frozen splits and preregistered protocol | NOT STARTED |
| Training, baselines and empirical results | NOT EVIDENCED |
| Physical validation | NOT EVIDENCED |
| Academic collaboration / authorship | NOT CONFIRMED / NOT AGREED |
| Q1 readiness or acceptance | NOT ESTABLISHED |

**Next gate:** conduct a literature-and-data-feasibility screen for the six lead candidates, then choose one study only. No data download, training, paid service, hardware purchase, academic contact, merge or deployment is authorised by this package.

## 7. Related canonical materials

- [PUI89 Twelve-Topic Q1 Research & Academic Collaboration Framework](PUI89_12_TOPIC_Q1_RESEARCH_AND_COLLABORATION_FRAMEWORK_2026-12-05.md)
- [Six-project study blueprints](../PROJECT_STUDY_BLUEPRINTS.md)
- [End-to-end publication plans](end-to-end/)

