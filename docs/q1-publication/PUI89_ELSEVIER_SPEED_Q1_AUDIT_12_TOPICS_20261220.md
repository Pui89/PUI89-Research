# PUI89 — Elsevier Speed & Q1 Journal-Fit Audit (12 Topics)

**Audit date:** 20 December 2026  
**Status:** IMPLEMENTED AS A WORKING AUDIT PROTOCOL / JOURNAL MATCHING: NOT YET EXECUTED IN ELSEVIER JOURNAL FINDER  
**Branch:** `feat/elsevier-speed-q1-audit-12-topics-20261220`  
**Canonical naming authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md` (main; unchanged)  
**Purpose:** Match each of the 12 canonical research topics to suitable Elsevier journals, then compare scope fit, editorial speed, publication speed, quartile/category, article type, and publication route before selecting a target.

> **Important evidence boundary:** This document creates search-ready draft abstracts and a reproducible audit procedure. The drafts have not been submitted to Elsevier Journal Finder. No live Journal Finder result, journal metric, current Q1 status, acceptance probability, or publication-time value is claimed here. All journal choices remain provisional until verified from the relevant journal pages and authoritative ranking source.

## 1. Official tools and source hierarchy

1. **Elsevier Journal Finder:** https://journalfinder.elsevier.com/  
   Use the exact topic-specific draft abstract below with “Match my abstract”. Elsevier says its tool ranks matching journals by relevance; it does not guarantee acceptance. It displays impact and speed metrics where available.
2. **Journal Insights / journal homepage:** https://www.elsevier.com/publishing/publish-in-a-journal/journal-selection  
   Record the journal's current editorial review and publication speed. Where available, inspect historical data rather than relying on a single headline metric.
3. **Scopus Sources:** https://www.scopus.com/sources  
   Verify the title, active coverage, subject categories, CiteScore year, percentile/rank and CiteScore quartile for the relevant category. A journal can have different quartiles in different categories.
4. **Journal Guide for Authors:** verify aims & scope, article types, required structure, word/figure limits, data/code policy, ethics, fees and subscription route.
5. **Clarivate Journal Citation Reports (if available):** verify JCR year, category and quartile separately. Do not describe CiteScore/SJR Q1 as JCR Q1 or vice versa.

### Metric interpretation

- **Time to first decision:** not an acceptance-time estimate. It can include editorial desk decisions; a short time may mean a fast rejection.
- **Time to decision after review / review time:** record separately when the journal reports it.
- **Time to acceptance:** record only if explicitly reported.
- **Acceptance to online publication / time to publication:** record separately.
- **Acceptance rate:** record only when officially disclosed; otherwise write NOT DISCLOSED.
- **APC / publication route:** record Gold OA APC and subscription route separately. Do not assume subscription publication is free of all possible charges; verify journal-specific policies.
- **Quartile:** always attach the database, subject category and year.

Official guidance consulted:
- Journal Finder purpose, ranking, limitations and metrics: https://www.elsevier.support/publishing/answer/how-can-i-find-the-right-journal-in-journal-finder
- Journal Insights / review-time guidance: https://www.elsevier.support/publishing/answer/when-can-i-expect-a-decision-from-the-editor
- Publication speed guidance: https://www.elsevier.support/publishing/answer/when-will-my-article-be-published
- Scopus Sources and CiteScore quartiles: https://www.elsevier.support/scopus/answer/how-do-i-use-the-scopus-sources-feature
- Registered Reports overview: https://www.elsevier.com/researcher/author/policies-and-guidelines/registered-reports

## 2. Audit workflow

For each topic:

1. Copy the corresponding draft abstract into Elsevier Journal Finder. Do not submit confidential or unpublished sensitive material; these drafts contain only public-safe research descriptions.
2. Save the first 10 relevant recommendations (or all relevant results if fewer). Capture the result date, journal title, relevance rank/score if shown, first-decision metric and publication metric.
3. Open each journal homepage and inspect Aims & Scope and at least 5 recent papers that are genuinely close to the proposed task/method—not merely the same application domain.
4. Inspect Journal Insights. Record first decision, review/decision time, acceptance-to-publication, time to publication and acceptance rate only where disclosed. Preserve the exact wording and unit (days/weeks).
5. Verify Scopus coverage and CiteScore quartile for the exact subject category and year. If JCR is a requirement, verify it separately in JCR.
6. Read Guide for Authors and verify the article type. Check whether Registered Reports are explicitly accepted; do not assume availability.
7. Record publication route, APC, subscription option and any mandatory charges.
8. Score the candidate using the matrix below. Select one primary and one backup journal only after scope and quartile verification.
9. Repeat Journal Finder matching with a revised abstract only if the scientific scope has genuinely changed. Do not keyword-stuff abstracts to manipulate the recommendations.
10. Preserve screenshots or dated exports of results as evidence. No journal is “selected” until the record is complete.

## 3. Journal candidate scoring rubric

Score each candidate from 0–5 in each category; record evidence and rationale.

| Criterion | Weight | Scoring guidance |
|---|---:|---|
| Scope and recent-paper fit | 30% | 5 = directly publishes the task and method; 0 = outside scope |
| Verified target quartile | 20% | 5 = verified Q1 in required database/category/year; 0 = not indexed or not verified |
| Editorial speed | 15% | 5 = faster than the other viable scope-matched candidates using reported review/decision metrics; 0 = no data (unknown, not necessarily slow) |
| Publication speed | 10% | 5 = faster production metric among viable candidates; 0 = no data |
| Article-type fit | 10% | 5 = clearly accepts the intended original research format |
| Evidence and reproducibility fit | 10% | 5 = policies support the data/code/protocol evidence the paper can provide |
| Cost and route fit | 5% | 5 = a verified no-APC subscription route fits the project constraints |
 
**Do not treat a missing metric as zero performance.** Mark it UNKNOWN and show the score as provisional. A high weighted score cannot compensate for a fatal scope mismatch or unverified Q1 requirement.

## 4. Topic-specific Journal Finder search abstracts

These are **search-ready draft abstracts**, not completed studies, results, or submission-ready manuscript abstracts. They intentionally contain no fabricated numerical results or claims of superiority.

### C01 — Automatic Coconut Appearance-Group Classification under Visual Variations

Coconut appearance classification from images is affected by illumination, viewpoint, surface texture, partial occlusion and acquisition conditions. This study will investigate an appearance-only classification framework for four operational groups of observable external coconut appearance, with explicit separation from biological maturity, internal quality and harvest-readiness assessment. The proposed evaluation will use controlled synthetic appearance parameters and deterministic group rules to generate traceable ground truth, followed by counterfactual changes in lighting, viewpoint, texture and visibility. The method will be compared with conventional image-classification and representation-learning baselines, including augmentation-only approaches. Evaluation will measure group classification performance, cross-condition consistency, calibration and the ability to abstain as UNKNOWN when visual evidence is insufficient. Generalization will be assessed on held-out appearance and scene configurations. The study is intended to establish a reproducible protocol for appearance-group recognition under controlled visual variation.

### C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction

Three-dimensional localization of clustered coconut targets is challenged by partial occlusion, camera-pose variation, calibration error and depth uncertainty. This study will examine an occlusion-aware multi-view geometric localization framework that estimates visible target positions in 3D and propagates uncertainty from camera calibration and pose to reconstructed target coordinates. Initial experiments will use known synthetic object geometry, camera parameters, rendered depth and deterministic visibility states to provide traceable ground truth without manual annotation or pseudo-labels. The proposed approach will be compared with single-view detection, RGB-D localization, multi-view triangulation and geometry-based baselines. Experiments will independently vary occlusion level, viewing geometry, range, depth noise and calibration perturbation. Outcomes will include 3D localization error, uncertainty calibration, coverage and failure/UNKNOWN behavior. The scope is limited to localization and geometric reconstruction, not manipulation reachability or harvesting safety.

### S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation

Terrain traversability depends not only on observed surface properties but also on the geometry, gait and operating envelope of the robot expected to traverse the terrain. This study will investigate a robot-conditioned terrain assessment method for a declared quadruped configuration, estimating terrain properties and traversability together with predictive uncertainty. Synthetic terrain meshes, height maps, contact/support states and fixed robot configurations will provide deterministic ground truth. The evaluation will compare robot-conditioned predictions with terrain-only classification, terrain cost-map and other relevant traversability baselines. Experiments will hold out terrain families and robot configurations to test transfer beyond training conditions, while varying slope, roughness, friction assumptions, support geometry and sensor degradation. Performance will be measured using traversability error, calibration, risk–coverage and abstention behavior. Synthetic results will be reported strictly as simulation evidence and will not be presented as physical robot validation.

### S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies

Vibration measured on a mobile quadruped can arise from external terrain contact, normal locomotion dynamics or internal robot/system anomalies. These sources may overlap in time and frequency, making generic vibration classification insufficient for reliable attribution. This study will investigate physics-guided separation of terrain-induced excitation from robot anomalies using synchronized simulated dynamics, contact forces and sensor signals. Deterministic simulator states and independently injected fault events will provide traceable labels. The evaluation will compare signal-statistical classifiers, conventional vibration fault-diagnosis methods, temporal learning baselines and physics-free models. A factorial experiment will independently vary terrain excitation, gait, speed, actuator or structural anomalies and sensor faults, including unseen combinations. Outcomes will include source-attribution performance, false alarms, detection delay, uncertainty calibration and robustness under sensor degradation. The work will distinguish external excitation from internal anomalies within a declared simulation envelope and will not claim certified fault diagnosis or autonomous recovery.

### H01 — Privacy-Preserving Identity-Free Occupancy Estimation

Occupancy estimation can support home automation and environmental awareness, but camera-based approaches may expose identity-related information or enable persistent tracking. This study will investigate identity-free occupancy estimation using non-identifying environmental and geometric sensor evidence, without face recognition or persistent cross-session identifiers. Synthetic room geometry, agent positions, obstacle layouts and sensor states will provide deterministic occupancy ground truth. The method will be compared with threshold-based sensing, individual sensor baselines and conventional multimodal occupancy fusion. Experiments will vary room layout, occupancy count, occlusion, sensor sparsity, sensor placement and environmental conditions. Utility will be measured through occupancy estimation error and calibration, while privacy will be assessed using an explicitly defined threat model and tests for identity inference from the retained outputs. The study will evaluate the trade-off between occupancy utility and privacy leakage; it will not claim legal compliance or identity protection beyond the tested threat model.

### H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment

Multimodal home hazard monitoring can produce unsafe conclusions when sensors fail, become delayed or provide contradictory evidence. This study will investigate a fault-aware evidence assessment framework that distinguishes supported hazard, supported no-hazard and insufficient evidence (UNKNOWN), rather than forcing a binary decision under all conditions. Deterministic simulator hazard states, physical-source parameters, sensor response models and injected fault schedules will provide traceable ground truth. The proposed framework will be compared with single-sensor thresholds, conventional sensor fusion, majority voting and multimodal classifiers without explicit fault-aware evidence handling. Experiments will independently inject sensor dropout, bias, delay, stuck-at faults and contradictory readings. Evaluation will include false-safe rate, false alarms, risk–coverage, calibration, UNKNOWN frequency and detection delay. The scope is research evaluation of evidence reliability, not a certified replacement for smoke, gas, water or other safety detectors.

### N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data

Luggage handling involves sequences of lifting, tilting, rolling, placement, impact and transport events that may be difficult to reconstruct from inertial signals alone. This study will investigate multimodal event reconstruction using time-aligned inertial and contact-related telemetry, with explicit estimation of event boundaries and impact exposure under changes in payload, orientation and contact surface. Rigid-body simulation states, contact events and impulses, sensor transforms and deterministic event rules will provide automatic ground truth. The approach will be compared with IMU thresholding, statistical-feature classifiers, temporal sequence models and inertial-only event segmentation. Experiments will vary payload, orientation, handling sequence, surface properties, sensor sampling and missing data. Outcomes will include event classification and segmentation performance, boundary uncertainty, impact-exposure estimation, calibration and UNKNOWN behavior. Impact exposure will not be interpreted as proof of physical damage without independent physical damage ground truth.

### N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage

Thermal behavior in compact mobile computing enclosures changes with workload, ambient conditions, airflow and cooling-system degradation. This study will investigate whether residuals from a declared thermal model, conditioned on workload and ambient state, can distinguish cooling degradation from normal thermal variation and support energy-aware fan and compute-load control within a defined portable-luggage thermal envelope. A deterministic thermal-network simulator, known heat inputs, boundary conditions and injected cooling faults will provide automatic ground truth. The evaluation will compare fixed temperature thresholds, rate-of-rise rules, thermal observers, residual-threshold diagnosis and conventional fan/load control. Workload, ambient temperature, airflow restriction, fan degradation, fan failure and sensor faults will be varied independently. Outcomes will include fault detection delay, false alarms, temperature constraint violations, fan energy and compute-throttling impact. The study will not claim physical thermal validation without calibrated hardware experiments.

### V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions

Road and water hazards are difficult to estimate from vehicle-mounted imagery when visibility, illumination and water-surface appearance change. This study will investigate vehicle-centric road and water-hazard perception using geometric references and uncertainty estimation under adverse visual conditions. Synthetic road elevation, water-surface geometry, camera calibration and simulator hazard states will provide deterministic ground truth. The approach will be compared with semantic segmentation, object detection, monocular depth and geometry-based hazard perception baselines. Experiments will vary road profile, water extent and depth, reflections, glare, rain, fog, low illumination and camera pose. Evaluation will measure geometry and hazard estimation error, uncertainty calibration, false-safe behavior and UNKNOWN coverage under degraded visibility. The scope is perception and hazard estimation; it does not establish vehicle wading capability, roadworthiness or safe-crossing limits.

### V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention

Vehicle risk estimation may become unreliable when sensor modalities arrive asynchronously, contain stale observations or disagree because of calibration and hardware faults. This study will investigate event-time multimodal risk estimation that explicitly models observation age, timestamp uncertainty and sensor reliability, with abstention when available evidence is insufficient. Simulator world and vehicle states, timestamps, calibration states and injected fault schedules will provide traceable ground truth. The method will be compared with early fusion, late fusion, timestamp-aligned fusion, asynchronous fusion and risk models without explicit abstention. Experiments will vary timestamp jitter, latency, stale data, dropout, calibration drift and modality contradiction, including unseen fault combinations. Evaluation will include risk calibration, event-time error, false-negative risk, detection delay, coverage and risk–coverage behavior. The study will not claim autonomous steering/braking authority or vehicle safety certification.

### M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment

Floodwater depth estimation from a rider-view camera is affected by camera pitch, road slope, reflections, water-surface ambiguity and the lack of stable geometric references. This study will investigate rider-view water-depth estimation using road-reference geometry and camera-pose uncertainty, followed by a two-wheel-specific mobility hazard assessment within a declared operating envelope. Synthetic road profiles, water-surface geometry, calibrated camera pose and water levels will provide deterministic ground truth. The approach will be compared with image segmentation, monocular depth estimation, geometry-only estimation and vehicle-reference flood-depth methods. Experiments will vary camera pitch and roll, road geometry, water appearance, reflections, visibility and scale references. Outcomes will include depth error, uncertainty calibration and hazard-assessment performance. The study will not recommend riding through floodwater or claim a safe-riding guarantee.

### M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults

Two-wheel vehicle motion combines lean, yaw, roll, road excitation and rider/vehicle dynamics, while inertial sensor faults can resemble genuine instability. This study will investigate physics-guided anomaly detection that distinguishes stability anomalies from road disturbances and sensor faults within a declared two-wheel dynamics envelope. Simulator vehicle state, contact state, control inputs, model parameters and deterministic instability rules will provide automatic ground truth. The method will be compared with IMU thresholds, classical signal-processing features, generic anomaly detection and physics-free temporal models. Experiments will independently vary road bumps, lean and yaw dynamics, braking, acceleration, sensor drift, bias and dropout, including combined and unseen cases. Evaluation will include anomaly detection, attribution accuracy, lead time, false alarms, calibration and UNKNOWN behavior. The study will not claim rider safety certification or closed-loop vehicle control.

## 5. Per-topic audit register (to complete from live Journal Finder and official journal pages)

| Topic | Journal Finder run | Candidate journals captured | Speed metrics captured | Q1/category/year verified | Scope checked against recent papers | Decision |
|---|---|---|---|---|---|---|
| C01 | NOT RUN | PENDING | PENDING | PENDING | PENDING | HOLD |
| C02 | NOT RUN | PENDING | PENDING | PENDING | PENDING | HOLD |
| S01 | NOT RUN | PENDING | PENDING | PENDING | PENDING | HOLD |
| S02 | NOT RUN | PENDING | PENDING | PENDING | PENDING | HOLD |
| H01 | NOT RUN | PENDING | PENDING | PENDING | PENDING | HOLD |
| H02 | NOT RUN | PENDING | PENDING | PENDING | PENDING | HOLD |
| N01 | NOT RUN | PENDING | PENDING | PENDING | PENDING | HOLD |
| N02 | NOT RUN | PENDING | PENDING | PENDING | PENDING | HOLD |
| V01 | NOT RUN | PENDING | PENDING | PENDING | PENDING | HOLD |
| V02 | NOT RUN | PENDING | PENDING | PENDING | PENDING | HOLD |
| M01 | NOT RUN | PENDING | PENDING | PENDING | PENDING | HOLD |
| M02 | NOT RUN | PENDING | PENDING | PENDING | PENDING | HOLD |

## 6. Candidate journal families to test — not recommendations or Q1 confirmations

These are starting search hypotheses only. Journal Finder results and recent-paper scope checks must determine the actual shortlist.

| Topic family | Journal families to test in Journal Finder |
|---|---|
| C01, C02 | Computers and Electronics in Agriculture; Engineering Applications of Artificial Intelligence; relevant computer-vision / agricultural engineering journals |
| S01, S02 | Robotics and Autonomous Systems; Engineering Applications of Artificial Intelligence; Measurement; relevant robotics / condition-monitoring journals |
| H01, H02 | Expert Systems with Applications; Engineering Applications of Artificial Intelligence; relevant smart-environment / sensor-system journals |
| N01 | Measurement; Engineering Applications of Artificial Intelligence; relevant sensing / event-recognition journals |
| N02 | Applied Thermal Engineering; Measurement; Engineering Applications of Artificial Intelligence; relevant thermal-management journals |
| V01, V02 | Engineering Applications of Artificial Intelligence; Expert Systems with Applications; relevant intelligent-vehicle / transport technology journals |
| M01 | Engineering Applications of Artificial Intelligence; relevant flood / hydrology / transport-safety journals |
| M02 | Measurement; Engineering Applications of Artificial Intelligence; relevant vehicle-dynamics / vibration journals |

Do not carry forward a journal candidate solely because it appeared in an earlier informal shortlist. Reassess against the exact abstract and current scope.

## 7. Journal evidence capture template

Copy one record per journal per topic.

- Topic ID / canonical title:
- Journal title:
- Journal Finder run date:
- Journal Finder relevance rank / score:
- Journal homepage URL:
- Aims & Scope match (quote/paraphrase with source):
- Closest recent papers (at least 5; DOI/URL and why each is relevant):
- Journal Insights URL and capture date:
- Time to first decision (value, unit, exact metric wording):
- Review / time to decision after review (value, unit):
- Time to acceptance (value, unit or NOT DISCLOSED):
- Acceptance to online publication (value, unit):
- Total time to publication (value, unit):
- Acceptance rate (value or NOT DISCLOSED):
- Scopus active coverage (yes/no; coverage years):
- CiteScore year / value / percentile / rank:
- CiteScore quartile + exact subject category:
- JCR year / category / quartile (if verified):
- Article type accepted:
- Registered Reports accepted? (yes/no/not stated; source):
- Subscription route available? (yes/no; source):
- Gold OA APC (currency/value/date):
- Other mandatory charges:
- Data/code/reproducibility policy:
- Fatal scope or eligibility concerns:
- Weighted score and rationale:
- Decision: PRIMARY / BACKUP / REJECT / HOLD:
- Reviewer and independent second check:

## 8. Decision rules

- **PRIMARY:** exact scope fit, current required Q1 status verified, acceptable article type, metrics captured, no fatal eligibility issue.
- **BACKUP:** scope and quartile fit, but weaker speed/format/cost fit than primary.
- **HOLD:** missing Journal Finder result, missing metrics, unverified quartile, incomplete scope check or uncertain article-type eligibility.
- **REJECT:** out of scope, unsuitable article type, discontinued/inactive indexing where active indexing is required, or other documented fatal issue.
- A journal's short first-decision time is never sufficient by itself to select it.
- No claim that a topic is “Q1-ready” follows from journal matching. Scientific novelty, rights, methods, experiments and manuscript quality gates remain separate.

## 9. Current implementation status

- [x] Canonical 12-topic IDs and titles retrieved from the registry on main.
- [x] Search-ready draft abstract prepared for each of the 12 topics.
- [x] Journal Finder / Journal Insights / Scopus verification workflow documented.
- [x] Metric definitions and evidence-capture template documented.
- [ ] Submit all 12 draft abstracts to Elsevier Journal Finder and capture results.
- [ ] Inspect Journal Insights for every viable candidate journal.
- [ ] Verify CiteScore quartile by category and year in Scopus Sources.
- [ ] Verify JCR quartile separately if required.
- [ ] Inspect recent papers and Guide for Authors for each finalist.
- [ ] Complete independent review and select primary/backup journals.

**Current decision:** This audit protocol is implemented as a working document. The live matching and metric verification stages remain NOT YET EXECUTED. All topic journal decisions remain HOLD. No submission, acceptance, Q1 status or publication-speed outcome is claimed.
