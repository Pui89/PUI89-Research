# PUI89 — Topic-Specific Systematic Literature Review Protocols

**Version:** 1.0 | **Date:** 2 January 2027 | **Status:** PROTOCOL TEMPLATE / NOT EXECUTED  
**Authority:** Canonical registry v1.3 and AI-Assisted SLR & Human Verification Standard.

## 1. Shared protocol rules

This document defines 12 separate review protocols. It does not claim any review has been run. Preserve each topic's exact canonical scope and exclusions. Search scholarly databases and patent sources independently; record the platform, exact query, date/time, filters, hit count and raw export. Search results are candidates, not evidence of novelty. Do not merge topic-level evidence pools.

### Common sources

- Crossref and Europe PMC for metadata discovery; PubMed where biomedical/health evidence is relevant.
- OpenAlex and Semantic Scholar as additional discovery indexes where accessible; verify metadata against publisher/repository records.
- arXiv and relevant institutional repositories for preprints/theses, labelled by document type and review status.
- WIPO PATENTSCOPE, Espacenet and Google Patents for separate patent-family/claim searches.
- Standards catalogues and official technical reports where the topic requires standards evidence.

Use the repository's `research_tools/harvest_open_literature.py` for metadata discovery only after checking its current CLI and runtime. Its presence is not evidence that a search ran. Do not bypass paywalls. Record file-level licence and permitted use before downloading, parsing, redistributing or submitting full text to any AI service.

### Common eligibility framework

**Include:** work directly addressing the topic's technical task, relevant sensing/measurement, model or physical method, ground truth, evaluation, uncertainty/failure modes, or closest prior-art claims; include relevant methods papers, datasets, standards, theses, preprints and patents but label each type.

**Exclude from primary evidence synthesis:** unrelated task/domain; duplicate version (retain canonical version and link variants); non-substantive mention; inaccessible record with insufficient evidence (retain in retrieval log, do not fabricate findings); out-of-scope claims explicitly prohibited by canonical scope. Do not exclude solely because AI predicts irrelevance.

**Screening:** title/abstract suggestions are advisory. Human reviewer confirms every exclusion; ambiguous records advance to full text. Record exclusion reason and source location. For patents, screen family and claims separately from scholarly papers.

**Extraction:** capture study design, task, setting, data, sensors, GT/labels, method, baselines, metrics/units, numerical results, uncertainty, limitations, source location, rights and version. Verify all numerical fields against the original PDF/table/figure. Verify every citation and manuscript claim at source level.

**Synthesis:** narrative/structured comparison is default. Meta-analysis only if designs, populations/tasks, outcomes and measures are sufficiently comparable and a prespecified statistical plan supports pooling. Do not manufacture pooled estimates.

## 2. Topic-specific protocols

### C01 — Automatic Coconut Appearance-Group Classification under Visual Variations
**Question:** How are observable external appearance groups of coconuts/fruits classified under changes in illumination, viewpoint, texture, occlusion and scene/domain conditions, and how are class definitions and robustness evaluated?
**Search concepts:** (coconut OR fruit) AND (external appearance OR visual group OR surface appearance OR image classification) AND (illumination OR viewpoint OR occlusion OR domain shift OR texture OR robustness).
**Include focus:** observable external appearance ontology, image acquisition, class-boundary definitions, unknown/ambiguous cases, grouped splits and cross-scene robustness.
**Exclude boundary:** biological maturity, cultivar, internal quality, harvest readiness, yield prediction and harvesting safety unless used only as explicitly distinguished adjacent prior art.
**Extraction emphasis:** class ontology, annotation protocol, inter-rater agreement, scene/material/lighting splits, leakage controls, UNKNOWN handling, class-wise metrics and domain-shift tests.
**Novelty test:** distinguish four operational observable-appearance groups from maturity classification; do not relabel maturity classes as appearance groups.

### C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction
**Question:** How do vision/depth and multi-view methods localize partially occluded fruit in 3D and reconstruct geometry with calibrated range/pose uncertainty?
**Search concepts:** (coconut OR fruit OR agricultural object) AND (3D localization OR 3D reconstruction OR point cloud OR depth estimation) AND (occlusion OR multi-view OR calibration OR geometric uncertainty).
**Include focus:** multi-view geometry, RGB-D, calibration, point-cloud processing, object shape priors, occlusion-aware localization and uncertainty.
**Exclude boundary:** reachability, collision-free manipulation, harvesting safety and robot action claims as evidence for C02 localization unless separately assigned to approved C02-R/C02-S work packages.
**Extraction emphasis:** camera calibration, coordinate frames, depth source, geometric GT, visible fraction, occlusion protocol, range/pose metrics and uncertainty calibration.
**Novelty test:** require contribution beyond applying existing fruit-localization methods to coconuts; assess analytic geometry, partial-view observability and deterministic occlusion GT.

### S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation
**Question:** How is terrain traversability estimated conditional on robot morphology, gait, contact capability and declared operating envelope, with calibrated uncertainty?
**Search concepts:** (quadruped OR legged robot) AND (terrain traversability OR terrain assessment OR contact support) AND (robot-conditioned OR capability-aware OR uncertainty OR calibration).
**Include focus:** robot-specific terrain capability, contact/support GT, terrain mechanics, uncertainty calibration and cross-envelope transfer.
**Exclude boundary:** universal terrain-safe labels and unqualified real-world safety claims.
**Extraction emphasis:** robot geometry/mass/gait, terrain material/geometry, contact model, GT source, operating envelope, uncertainty, calibration and physical validation.
**Novelty test:** identify contribution beyond morphology-conditioned traversability; require measurable contact/support truth and falsifiable transfer.

### S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies
**Question:** Which physical, statistical and sensor-fusion methods distinguish external terrain excitation from robot/system faults using synchronized dynamics?
**Search concepts:** (mobile robot OR quadruped OR legged robot) AND (vibration OR inertial signal) AND (terrain-induced OR ground excitation) AND (fault OR anomaly OR source separation OR attribution).
**Include focus:** vibration source attribution, IMU/current/kinematic fusion, dynamic models, injected faults and synchronized ground truth.
**Exclude boundary:** generic anomaly detection without source attribution; fault diagnosis certification or autonomous recovery claims.
**Extraction emphasis:** sensor synchronization, sampling, robot dynamics, terrain excitation, fault injection, confounders, labels, attribution metrics and domain transfer.
**Novelty test:** do not claim source separation itself as novel; compare narrowly defined causal attribution, simulator-truth or fault-abstention contributions.

### H01 — Privacy-Preserving Identity-Free Occupancy Estimation
**Question:** How can occupancy be estimated without identity recognition, biometric inference or persistent cross-session identifiers, and how is privacy leakage tested?
**Search concepts:** (occupancy estimation OR occupancy detection OR people counting) AND (privacy-preserving OR identity-free OR device-free OR anonymous) AND (Wi-Fi OR radar OR thermal OR acoustic OR non-camera sensing).
**Include focus:** anonymous occupancy sensing, threat models, privacy leakage/re-identification tests, empty-room and moving-object confounders.
**Exclude boundary:** face recognition, identity inference, demographic inference or persistent tracking as target functionality.
**Extraction emphasis:** modality, room layout, occupancy GT, privacy threat model, identifiers retained, retention, leakage tests, occupancy errors and uncertainty.
**Novelty test:** “identity-free” wording alone is insufficient; require operational threat model and empirical evidence against re-identification/persistent identifiers.

### H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment
**Question:** How do multimodal hazard systems distinguish supported hazard, supported no-hazard and insufficient evidence under sensor faults, drift, missing data and contradictions?
**Search concepts:** (home OR residential OR indoor) AND (hazard detection OR fire OR gas OR leak OR overheating) AND (multimodal OR sensor fusion) AND (sensor fault OR drift OR missing modality OR uncertainty OR evidence).
**Include focus:** sensor reliability, fault injection, contradiction handling, evidence sufficiency, selective prediction and recovery.
**Exclude boundary:** claims of replacing certified smoke/fire/gas/electrical alarms or emergency response systems.
**Extraction emphasis:** hazard source, sensor modality/response, fault model, nuisance events, GT, three-state semantics, calibration, false alarm/miss trade-offs and recovery.
**Novelty test:** distinguish evidence sufficiency under faults/contradictions from generic multimodal hazard fusion.

### N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data
**Question:** How are luggage handling events reconstructed from time-aligned inertial/contact telemetry across payload, orientation and handling conditions?
**Search concepts:** (luggage OR baggage OR portable device) AND (handling event OR impact OR drop OR throw OR contact event) AND (IMU OR inertial OR accelerometer OR multimodal OR sensor fusion).
**Include focus:** rigid-body/contact event reconstruction, time alignment, impact exposure, airport/baggage handling telemetry and relevant patent claims.
**Exclude boundary:** impact is not proof of physical damage; baggage-flow tracking alone is adjacent, not direct evidence.
**Extraction emphasis:** sensor placement/transforms, sampling/time synchronization, payload, event taxonomy, contact impulse GT, event timing and false alarms.
**Novelty test:** inspect patent families and claims; distinguish reconstruction from generic drop detection or logistics tracking.

### N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage
**Question:** How do thermal observers/residuals distinguish cooling degradation in portable edge-compute enclosures under ambient, workload, fan-command and airflow confounding, and what energy-aware control is evaluated?
**Search concepts:** (portable electronics OR edge AI OR embedded computer OR electronics enclosure) AND (thermal model OR thermal observer OR RC network OR residual-based fault detection) AND (cooling degradation OR fan degradation OR airflow obstruction OR thermal resistance OR energy-aware cooling).
**Include focus:** thermal RC/observer methods, fan/airflow degradation, residual fault diagnosis, workload/ambient confounding and portable thermal envelopes.
**Exclude boundary:** unrelated building HVAC unless methodologically relevant; no claim that thermal residuals are novel without closest-prior-art comparison.
**Extraction emphasis:** network topology, parameters, thermal sensors, heat inputs, ambient/workload controls, injected faults, identifiability, residual thresholds, energy metrics and physical calibration.
**Mandatory status:** NOVELTY HOLD. If no defensible claim-level distinction is established, redesign or reject rather than preserve by topic-count pressure.

### V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions
**Question:** How are road and water hazards perceived from a vehicle-centric frame under adverse weather/visibility, with geometric and scale uncertainty?
**Search concepts:** (vehicle OR automotive) AND (road hazard OR water hazard OR floodwater OR road-water geometry) AND (perception OR depth estimation OR geometry) AND (adverse weather OR visibility OR calibration).
**Include focus:** vehicle-frame geometry, road/water surface estimation, adverse-condition robustness, camera/range calibration and patent claims.
**Exclude boundary:** no inference of safe wading, vehicle capability or safe-crossing depth from perception accuracy alone.
**Extraction emphasis:** sensor pose, scale source, waterline/road GT, weather, visibility, uncertainty, vehicle frame and hazard metrics.
**Novelty test:** distinguish vehicle-centric geometric perception from depth-only alerts or crossing recommendations.

### V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention
**Question:** How do vehicle-risk systems handle asynchronous modalities, timestamp age/clock drift, contradiction, sensor faults and calibrated abstention?
**Search concepts:** (vehicle OR automotive) AND (asynchronous sensor fusion OR late fusion OR multimodal fusion) AND (timestamp uncertainty OR clock drift OR sensor fault OR graceful degradation OR abstention OR selective prediction).
**Include focus:** time alignment, age-of-information, sensor health, contradiction-aware risk, selective risk and fault recovery.
**Exclude boundary:** autonomous steering/braking authority or vehicle safety certification claims.
**Extraction emphasis:** sensor clocks, timestamp handling, latency, fault/dropout model, risk GT, abstention definition, calibration, warning rates and recovery.
**Novelty test:** require contribution beyond late fusion/dropout handling; reproduce and diagnose any reported warning-rate anomaly before threshold changes.

### M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment
**Question:** How is floodwater depth inferred from rider-view geometry and assessed against two-wheel mobility hazards under uncertain visibility and road reference?
**Search concepts:** (motorcycle OR scooter OR two-wheeler) AND (rider-view OR camera) AND (floodwater depth OR water depth estimation OR road-water geometry) AND (hazard OR mobility OR uncertainty).
**Include focus:** rider-view camera pose, road/water reference geometry, depth uncertainty and two-wheel-specific hazard assessment.
**Exclude boundary:** generic flood mapping without rider-view relevance as direct evidence; no dangerous floodwater riding tests or safe-riding guarantee.
**Extraction emphasis:** camera pose, road profile, water surface, scale calibration, visibility, uncertainty and two-wheel hazard endpoints.
**Novelty test:** rider-view geometry and two-wheel envelope must be central, not a generic flood detector.

### M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults
**Question:** How do physics-guided methods distinguish incipient two-wheel instability from road disturbance, rider input and sensor faults within a declared dynamics envelope?
**Search concepts:** (motorcycle OR powered two-wheeler OR single-track vehicle) AND (stability anomaly OR instability detection OR roll dynamics OR yaw dynamics) AND (physics-guided OR model residual) AND (IMU fault OR sensor bias OR dropout OR road disturbance).
**Include focus:** two-wheel dynamics, roll/yaw state, model residuals, sensor-fault discrimination and controlled dynamics envelopes.
**Exclude boundary:** generic state estimation alone; no actuator control or riding-safety certification.
**Extraction emphasis:** vehicle/rider model, tire-road assumptions, sensor placement, road excitation, rider input, injected faults, instability GT and detection delay/false alarm.
**Novelty test:** distinguish anomaly detection from state estimation and generic sensor fusion; test causal confounder separation.

## 3. Search execution record and stopping rules

For each topic, document all databases/platforms searched and the exact query actually submitted. Do not claim database coverage from a suggested query. Record date/time and hit count. Search updates should be rerun close to manuscript submission. Stop only when the prespecified sources and query families are completed, duplicate handling and screening are reconciled, and the team documents whether additional searches materially change the evidence set. This is a pragmatic stopping rule, not proof that all literature worldwide was found.

## 4. Status

All 12 protocols are defined as starting protocols. Searches, screening, extraction, synthesis, patent review, PRISMA flow counts and novelty clearance are **NOT EXECUTED / NOT VERIFIED** until their ledgers contain actual records and human-reviewed decisions.
