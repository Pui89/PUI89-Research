# PUI89 — Q1 First-Paper Candidate Screen Across All 12 Canonical Topics

**Date:** 18 December 2026  
**Status:** IMPLEMENTED AS A PRELIMINARY DECISION RECORD — NOT A SYSTEMATIC REVIEW; NO NOVELTY CLEARANCE; NO TOPIC APPROVED FOR SUBMISSION.  
**Portfolio authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`  
**Decision scope:** Select the strongest candidate for one Q1 manuscript from the existing 12 topics. This does not change topic IDs, product ownership or the 6 × 12 portfolio.

## 1. Decision rule

This screen ranks *research readiness*, not guaranteed novelty or journal acceptance. Each topic is judged on:

1. **G1 collision risk:** how directly the current task framing overlaps prior work.
2. **Defensible AI contribution:** whether a narrow, falsifiable AI question can be separated from a generic application or engineering build.
3. **Automatic-GT feasibility:** whether target labels can be derived without human annotation, manual correction or pseudo-labels.
4. **Zero-cost execution feasibility:** whether a credible first experiment can be run with procedural/synthetic data and free local tools.
5. **Q1 evidence burden:** how difficult it will be to establish meaningful baselines, ablations, robustness and independent reproducibility.

A topic cannot pass G1 based on a search-result gap or absence of an exact title match. G1 requires a reproducible search strategy, full-text appraisal of closest work, citation chaining, and a precise task/context/GT/method/evaluation comparison. All topics remain HOLD until that work is complete.

## 2. Comparative portfolio screen

| Rank for next-stage investigation | Topic | Current collision signal | AI/GT/zero-cost feasibility | Decision |
|---:|---|---|---|---|
| 1 | **N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data** | Narrower direct academic overlap in the initial search, but adjacent human-object event reconstruction, baggage video monitoring and shock-logging work exist. | Strong synthetic rigid-body/contact GT; temporal event reconstruction is a clear AI task; simulation can start locally. | **LEAD CANDIDATE — CONDITIONAL / G1 HOLD** |
| 2 | **H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment** | Potential gap in the exact three-way evidence decision, but 2026 degradation-aware multimodal hazard fusion and building sensor-fault work materially raise collision risk. | Strong deterministic event/fault GT and synthetic scenarios; AI task is clear. | **BACKUP CANDIDATE — G1 HOLD** |
| 3 | **S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies** | High collision: physics-informed quadruped fault diagnosis and multimodal terrain/vibration recognition are already present. | Excellent simulator GT and controlled causal interventions; execution feasible if simulator scope is kept small. | **RESERVE — NARROW OR REJECT AFTER REVIEW** |
| 4 | **V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention** | High collision with multisensor fault-tolerant driving, synchronization, uncertainty and risk fusion literature. | Good synthetic timestamp/fault GT; strong AI evaluation design but substantial baseline burden. | **HOLD** |
| 5 | **H01 — Privacy-Preserving Identity-Free Occupancy Estimation** | Medium-high collision; occupancy estimation and privacy-preserving sensing are mature and 2026 review coverage is broad. | Strong simulator occupancy GT; privacy leakage needs a formal threat model and credible attacker probes. | **HOLD** |
| 6 | **N02 — Privacy-Preserving Context-Aware Travel Environment Perception** | High collision with privacy-preserving mobile robot navigation and dynamic obstacle perception. | Good synthetic geometry/trajectory GT; privacy claim and travel-specific contribution need sharper differentiation. | **HOLD** |
| 7 | **C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction** | High collision with multi-view 3D reconstruction, occlusion-aware detection and fruit localization. | Excellent geometry-derived GT and local synthetic execution; generic method novelty is weak. | **HOLD** |
| 8 | **M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults** | High collision with motorcycle state/stability estimation and fault diagnosis. | Physics simulator GT is possible; realistic two-wheel dynamics and fault envelope add substantial validation burden. | **HOLD** |
| 9 | **S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation** | High collision with quadruped traversability mapping, terrain costs and physics labels. | Strong simulator GT, but meaningful physics and robot/gait assumptions are difficult to validate. | **HOLD** |
| 10 | **M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment** | High collision with camera/reference-object flood-depth estimation; must also avoid overlap with V01. | Synthetic road/water geometry is feasible; realistic refraction, viewpoint and hazard ground truth are difficult. | **HOLD** |
| 11 | **V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions** | High collision with road/flood perception and adverse-weather autonomous-vehicle perception. | Synthetic geometry is feasible; physical road/water behavior and safety claims create a high evidence burden. | **HOLD** |
| 12 | **C01 — Automatic Coconut Appearance-Group Classification under Visual Variations** | High collision with coconut appearance/quality/maturity classification, including recent work. | Very easy synthetic GT, but subjective class boundaries and synthetic-to-real validity weaken Q1 contribution. | **HOLD** |

**Interpretation:** N01 is ranked first for *further investigation only*, not because its novelty has passed. H02 is the backup, not an approved second paper. The ranking must be revised if full-text review finds a closer N01 paper or if the proposed task cannot be distinguished from existing event-reconstruction work.

## 3. N01 lead-candidate boundary

Keep N01 strictly within its canonical scope:

- Reconstruct handling events from time-aligned inertial/contact telemetry.
- Quantify impact exposure from rigid-body/contact dynamics.
- Evaluate changes in payload, orientation, sensor placement, sampling, noise, delay and dropout.
- Do **not** infer physical damage from impact exposure.
- Do **not** broaden into generic human-object interaction recognition, baggage video surveillance, luggage re-identification or generic anomaly detection.

### Candidate research question

Can a physics-grounded temporal model reconstruct a defined sequence of luggage handling events and estimate impact exposure from asynchronous, incomplete inertial/contact telemetry, while identifying when the evidence is insufficient?

### Candidate differentiation to test — not a novelty claim

1. A deterministic event ontology tied to rigid-body state and contact impulse, with explicit UNKNOWN/ambiguous intervals.
2. Controlled asynchronous clock offset, sampling mismatch, packet dropout, sensor bias and orientation changes.
3. Event-boundary and impact-exposure estimation evaluated separately from event classification.
4. Counterfactual paired trials that change one physical factor at a time, including payload/orientation/sensor mounting.
5. Generalization to held-out handling sequences and simulator parameters, with simple threshold/rule baselines.

These are proposed design axes. The full-text review must determine whether this combination is already established.

## 4. Why H02 is the backup, not the lead

H02 has a useful three-way decision target — supported hazard, supported no-hazard, insufficient evidence — and deterministic sensor-fault injection. However, recent degradation-aware multimodal hazard fusion and multi-sensor building fault detection make the broad framing crowded. H02 advances only if full-text review confirms that its explicit evidence sufficiency/contradiction protocol is not already covered and if it can beat transparent rule-based baselines without trading away missed-hazard performance.

## 5. Required G1 actions before selecting the first manuscript

### N01 — mandatory closest-work search groups

- Luggage/baggage handling event recognition and reconstruction.
- Package/parcel shock and impact monitoring using IMU, accelerometer and contact sensors.
- Transport condition monitoring and shock logger analytics.
- Human-object interaction/event reconstruction from multimodal temporal signals.
- Event segmentation under asynchronous, missing and noisy sensor streams.
- Rigid-body/contact simulation used as automatic event ground truth.

### H02 — mandatory backup search groups

- Multimodal home hazard detection and sensor fusion.
- Degradation-aware audio-visual or multimodal hazard detection.
- Sensor fault diagnosis for gas, smoke, water leak, electrical and indoor environmental monitoring.
- Evidence sufficiency, contradiction detection, selective prediction and abstention for safety monitoring.

For both topics: search scholarly databases and preprints; record date, database, exact query, filters, records retrieved, duplicates, full texts screened, exclusions and reasons. Follow references and citing papers from the closest studies. Compare task, inputs, target ontology, GT, model, test conditions, metrics and claimed contribution.

## 6. Evidence seen in this preliminary update

- REASSEMBLE (RSS 2025) is adjacent prior work in multimodal contact-rich interaction, action segmentation and anomaly detection; it is not luggage-specific but must be compared against N01: https://doi.org/10.15607/RSS.2025.XXI.059
- Airport turnaround monitoring (Sensors, 2026) converts video detections/tracks into timestamped baggage loading/unloading events and activity timelines; it overlaps event reconstruction at the baggage-workflow level but not necessarily inertial/contact telemetry: https://doi.org/10.3390/s26134231
- A 2026 degradation-aware multimodal hazard-detection study reports evaluation under physical sensor degradation; this increases H02 collision risk: https://doi.org/10.3390/s26237472
- A 2024 smart impact detector for shipment transport uses accelerometers for real-time impact monitoring; this is directly adjacent to N01 impact-exposure estimation and must be appraised in full: https://doi.org/10.3390/app14167102
- Multi-sensor fault detection for building monitoring is established prior work: https://doi.org/10.1016/j.jobe.2024.110573
- Privacy-preserving occupancy has broad and recent coverage, including a 2026 systematic review: https://doi.org/10.1109/ACCESS.2026.3741999
- Multi-view 3D reconstruction with uncertainty is established prior work: https://openaccess.thecvf.com/content/WACV2024/papers/Liao_Multi-View_3D_Object_Reconstruction_and_Uncertainty_Modelling_With_Neural_Shape_WACV_2024_paper.pdf
- Recent 2026 autonomous-vehicle perception sensitivity work further crowds broad adverse-condition perception claims: https://doi.org/10.1145/3847141

**Source-integrity note:** Search-result discovery is not full-text appraisal. DOI records above were identified in this search pass; each closest work still requires full-text appraisal and comparison before manuscript citation or novelty decisions. Do not cite this internal screen as proof of novelty.

## 7. Gate decision and status

| Gate | N01 | H02 |
|---|---|---|
| G1 preliminary screen | DISCOVERED / CONDITIONAL HOLD | DISCOVERED / CONDITIONAL HOLD |
| G1 systematic/full-text review | NOT YET DONE | NOT YET DONE |
| G2 exact data/model rights | NOT YET SCREENED | NOT YET SCREENED |
| G3 automatic GT implementation | PROPOSED, NOT IMPLEMENTED | PROPOSED, NOT IMPLEMENTED |
| G4 frozen protocol and baseline | PROPOSED, NOT FROZEN | PROPOSED, NOT FROZEN |
| G5 experiment | NOT RUN | NOT RUN |
| G6 independent validation | NOT RUN | NOT RUN |
| Q1 submission approval | NOT APPROVED | NOT APPROVED |

**Current decision:** Keep N01 as the lead candidate for the next deeper G1 review; retain H02 as backup. Do not start training, claim novelty, write a novelty-led abstract or submit either topic until G1–G4 prerequisites are met. If N01 fails G1, stop it and promote the next candidate only after the same review; do not preserve N01 merely because it was selected earlier.

## 8. PUI89 constraints preserved

- Exactly six products and twelve canonical topics; no new topic is created.
- No human annotation, manual label correction or pseudo-labels.
- AI predictions are not ground truth; unsupported states remain UNKNOWN.
- Zero-cost/local-first; no paid APIs, paid cloud/GPU, paid services, purchases or Kaggle.
- Synthetic ground truth and physical measured ground truth remain separate.
- No unrun tests, training, validation, product capability or Q1 readiness may be claimed.


## 8. Founder decision update — 18 December 2026

**Current first-paper workstream: H02 — AI HOME.** This update supersedes the earlier N01 lead-candidate ranking for the next execution cycle. N01 returns to the candidate pool; it is not rejected as a research topic.

- Canonical topic: **H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment**.
- Provisional research direction: **Evidence Sufficiency under Correlated Sensor Failures for Multimodal Home Hazard Detection**.
- The direction remains inside the existing H02 scope and does not create a new topic ID or change the canonical title.
- Reason for selection: the existing H02 ontology already defines `HAZARD_SUPPORTED`, `NO_HAZARD_SUPPORTED` and `INSUFFICIENT_EVIDENCE`; deterministic simulator hazard/fault state may support zero-human-label experiments; correlated failures and contradiction provide a testable stress axis.
- Important collision: degradation-aware multimodal hazard detection (Sensors, 2026; https://doi.org/10.3390/s26237472) and building multi-sensor fault detection (2024; https://doi.org/10.1016/j.jobe.2024.110573) are mandatory closest-work comparisons. Selective prediction, correlated/common-cause failures, contradiction-aware fusion and missing-modality literature also require review.

**This is a workstream selection, not a novelty clearance or final manuscript approval.** G1 remains HOLD until reproducible searches, full-text appraisal, citation chaining and a task/inputs/GT/method/evaluation comparison are complete. G2 rights, G3 ground-truth implementation, G4 protocol freeze, G5 experiments, G6 independent validation and G7 journal fit remain pending.

Implementation plan: [H02 First-Paper Execution Charter](PUI89_H02_FIRST_PAPER_EXECUTION_CHARTER_20261218.md).



### H02 G1 discovery correction — 18 December 2026

A further targeted discovery search materially increases H02 collision risk. Newly identified close work includes:
- SAFIRE (Fire Technology, published 15 Dec 2026): smart-home fire detection using smoke, temperature and humidity event correlation plus simulated nuisance/fire scenarios: https://doi.org/10.1007/s10694-026-02038-3
- SAFE (IEEE/ACM CHASE 2026): sensor-aware fusion for in-home activity recognition under single- and dual-sensor faults: https://doi.org/10.1109/CHASE69719.2026.00018
- Conformal prediction-based multi-sensor classification (Neurocomputing, 2026): dependent sensor p-value fusion and missing-view handling: https://doi.org/10.1016/j.neucom.2026.133182
- Class-conditional conformal prediction for open-set fault diagnosis (Journal of Process Control, 2026): prediction sets and rejection of unknown faults: https://doi.org/10.1016/j.jprocont.2026.103701
- A 2026 systematic review covers 87 smart-home AI/security studies: https://doi.org/10.1007/s44163-026-02157-4
- A 2026 hazard-detection review examines 89 publications, including 39 original hazard-detection studies: https://doi.org/10.1007/s44443-026-01269-2

**Updated decision:** H02 remains the current workstream for G1 audit because it was selected for investigation, but its collision risk is now **HIGH / HOLD**. The proposed contribution must not be framed as generic multimodal hazard detection, sensor-fault-aware fusion, correlated-sensor fusion, conformal prediction or abstention. Only a rigorously differentiated hazard-evidence decision policy under explicit common-cause faults remains to be tested. Full-text appraisal and citation chaining are incomplete; no novelty clearance is granted.

See the [H02 First-Paper Execution Charter](PUI89_H02_FIRST_PAPER_EXECUTION_CHARTER_20261218.md) for the detailed evidence register and stop rules.
