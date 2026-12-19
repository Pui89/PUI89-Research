# PUI89 — 12-Topic Research Claim Cards and Prior-Art Comparison Matrices

**Date:** 19 December 2026  
**Status:** DOCUMENTED / WORKING CLAIM CARDS — NOT LEGAL CLAIMS; PRIOR-ART COMPARISON INCOMPLETE  
**Parent sprint:** `PUI89_MAXIMUM_SPEED_NOVELTY_SPRINT_ALL_12_20261219.md`  
**Canonical authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md` Version 1.1  
**Method source:** `PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md`  
**Decision:** 0/12 Novelty PASS. All 12 remain HOLD.

> These are research-claim cards for scientific novelty screening, not patent claims, legal claim construction, freedom-to-operate opinions, or proof of novelty. The "candidate distinction" column is a hypothesis to test, not an established gap. No title, topic ID, product mapping or scope is changed.

## 1. Shared claim-card protocol

For each topic, freeze the following before implementation:
- **Problem:** precise failure mode, not a broad application area.
- **Input and conditions:** sensors, calibration, timestamps, operating envelope and known faults.
- **Output:** exact state/geometry/event/risk estimate plus uncertainty or UNKNOWN.
- **Automatic GT:** independently generated simulator state, geometry, physics or deterministic rules.
- **Candidate contribution:** one falsifiable mechanism or measurable property.
- **Closest prior art:** papers and patent families, with full-text and official claim evidence.
- **Comparison:** element-by-element disclosure map; do not infer absence from an abstract.
- **Experiment:** strong baselines, ablations, counterfactual interventions, held-out splits and predeclared stop criteria.

### Evidence labels
- **DISCLOSED:** directly evidenced in an inspected source section/claim.
- **POSSIBLE OVERLAP:** source is adjacent; full comparison required.
- **NOT VERIFIED:** no adequate source evidence yet. This does not mean absent from prior art.
- **CANDIDATE DIFFERENCE:** proposed testable distinction, not a novelty finding.

## 2. Portfolio claim-card summary

| ID | Narrow research claim to investigate | Main collision to resolve | Candidate difference to test | Current G1 |
|---|---|---|---|---|
| C01 | Four operational external-appearance groups from deterministic appearance features, with nuisance robustness and UNKNOWN boundary handling. | Fruit classification, appearance/texture features, domain adaptation and synthetic data. | Whether an objectively parameterized four-group appearance ontology plus worst-condition consistency/abstention yields a measurable result beyond conventional fruit classifiers. | HIGH COLLISION / HOLD |
| C02 | 3D coconut target localization under partial visibility with explicit geometric observability and calibrated position bounds. | RGB-D spherical-fruit centre patents, occlusion-aware dual-view localization and orchard point-cloud reconstruction. | Whether observability/identifiability conditions can reliably distinguish constrained from underdetermined centre estimates and improve false-confident rejection. | HIGH COLLISION / HOLD |
| S01 | Quadruped-specific traversability under declared robot geometry/gait envelope, with support-state and uncertainty constraints. | Risk-aware terrain maps, gait-aware mapping and robot-capability-conditioned traversability. | Whether a formal robot/contact envelope and calibrated out-of-envelope abstention improve false-safe rate on held-out robot/terrain combinations. | HIGH COLLISION / HOLD |
| S02 | Separate terrain-caused excitation, robot-system anomaly and sensor fault using synchronized dynamics and controlled counterfactuals. | Vibration fault diagnosis, terrain classification, contact dynamics and sensor fault detection. | Whether paired counterfactual attribution is identifiable when terrain and robot faults coexist, and where it must abstain. | HIGH COLLISION / HOLD |
| H01 | Estimate occupancy without identity targets or persistent cross-session identifiers, while quantifying re-identification leakage. | Privacy-preserving occupancy counting/tracking and identity-free sensing. | Whether a measurable privacy-utility frontier plus session non-persistence can be demonstrated against explicit attacker probes. | MEDIUM-HIGH COLLISION / HOLD |
| H02 | Three-way home hazard evidence assessment with sensor-health, contradiction and UNKNOWN reasoning. | Multimodal smart-home hazard fusion, structural crack/environment monitoring, mould prediction and fault diagnosis. | Whether hazard-specific observability and fault-aware abstention reduce unsupported alerts without breaching a predeclared missed-hazard bound. | HIGH COLLISION / HOLD |
| N01 | Reconstruct handling-event type, timing and impact exposure from synchronized luggage telemetry across payload/orientation changes. | Parcel rough-handling/event recognition, IMU package classification, shock monitoring and luggage sensor patents. | Whether event-boundary reconstruction and exposure estimation remain robust to clock drift, payload and orientation beyond event classification/threshold methods. | HIGH COLLISION / HOLD |
| N02 | Attribute environmental hazard evidence while compensating for luggage motion and asynchronous low-power sensors. | Motion artefact compensation, wearable/mobile environmental sensing and low-power sensor fusion. | Whether environmental change is identifiable separately from pose/motion artefacts under paired controlled conditions and a measured energy budget. | NOT SCREENED / HOLD |
| V01 | Estimate road/water geometry from vehicle-centric sensing under adverse conditions, with unobservable submerged regions marked UNKNOWN. | Flood-depth estimation, vehicle-as-flood-gauge, road-water perception and adverse-weather sensing. | Whether vehicle-pose/road-reference geometry improves depth bounds and false-safe control beyond generic image flood-depth estimates. | HIGH COLLISION / HOLD |
| V02 | Estimate vehicle risk from asynchronous modalities with event-time uncertainty, sensor health and contradiction-aware abstention. | Asynchronous sensor fusion, time synchronization, fault diagnosis and risk estimation. | Whether explicit event-time intervals alter risk ordering and reduce unsupported high-confidence decisions versus naive synchronization/late fusion. | HIGH COLLISION / HOLD |
| M01 | Rider-view flood depth relative to road profile plus a two-wheel mobility hazard envelope; UNKNOWN if references are unobservable. | Generic flood-depth estimation and road-water geometry; potential overlap with V01. | Whether rider-view geometry and two-wheel-specific operating envelope add measurable value beyond generic flood-depth estimation. | HIGH COLLISION / HOLD |
| M02 | Separate two-wheel instability, road disturbance and sensor fault within a declared dynamics envelope. | Motorcycle stability estimation/control, IMU fault detection and physics-based anomaly detection. | Whether controlled multi-cause attribution and early warning can be calibrated under simultaneous road disturbances and sensor faults. | HIGH COLLISION / HOLD |

---

## 3. Individual claim cards and element comparison matrices

## C01 — Automatic Coconut Appearance-Group Classification under Visual Variations

**Research problem:** Operational appearance grouping becomes inconsistent under illumination, viewpoint, surface texture, blur and partial occlusion; biological maturity is explicitly outside scope.

**Input:** RGB image/sequence, camera metadata and declared imaging conditions.  
**Output:** one of four externally observable appearance groups, or UNKNOWN, with calibrated confidence.  
**Automatic GT:** procedural material/appearance parameters and a versioned deterministic four-group mapping; ambiguous boundaries are UNKNOWN.  
**Candidate claim under investigation:** a parameter-defined appearance grouping and evaluation protocol that measures worst-condition consistency and unjustified forced decisions across counterfactual views of the same synthetic object.

| Claim element | Closest prior-art area / evidence | Preliminary mapping | Candidate distinction to test | Missing evidence |
|---|---|---|---|---|
| Fruit appearance classification | Broad fruit classification literature; C01 initial G1 screen | POSSIBLE OVERLAP | Four operational external-appearance groups, explicitly not maturity labels | Full-text closest coconut/fruit classifiers |
| Colour/texture representation | HSV, colour moments, GLCM and learned image features are established | DISCLOSED AS GENERAL METHODS | No novelty asserted for these descriptors | Exact closest method comparison |
| Nuisance robustness | Illumination/viewpoint augmentation and domain robustness are established | POSSIBLE OVERLAP | Paired same-object counterfactual consistency and worst-condition reporting | Benchmark comparison |
| Abstention at ambiguous group boundaries | Selective classification/calibration is established | POSSIBLE OVERLAP | Deterministic ontology boundary and UNKNOWN rule may be operationally useful, not yet novel | Closest selective classification papers/patents |
| Synthetic automatic labels | Procedural labels are established | POSSIBLE OVERLAP | Reproducible parameterized four-group dataset may be a benchmark contribution only if it fills a demonstrated gap | Dataset novelty and rights audit |

**Required experiment:** deterministic rule/SVM/Random Forest baselines; image embedding or CNN only if license/compute permit; held-out generator parameters; nuisance counterfactual pairs; macro-F1, worst-condition F1, consistency, calibration, selective risk and UNKNOWN coverage.  
**Reject/hold if:** four groups require subjective human judgment, or gains disappear against simple rules.  
**G1 decision:** HIGH COLLISION / HOLD.

## C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction

**Research problem:** Partial visibility and uncertain calibration can make a 3D centre estimate underdetermined; a confidence score alone may conceal non-observability.

**Input:** calibrated RGB-D and/or multi-view images, camera poses and visible target surfaces.  
**Output:** 3D centre/range estimate, geometric reconstruction, uncertainty bounds and OBSERVABLE / UNKNOWN status.  
**Automatic GT:** known non-spherical target geometry and transforms, camera intrinsics/extrinsics, depth/z-buffer and exact world/camera coordinates.  
**Candidate claim under investigation:** a visibility-conditioned observability test that abstains when the visible surface does not constrain the 3D target location within a declared tolerance.

| Claim element | Closest prior-art area / evidence | Preliminary mapping | Candidate distinction to test | Missing evidence |
|---|---|---|---|---|
| RGB-D spherical fruit 3D centre | CN122550671A (2026), RGB-D spherical-fruit centre localization; claims include depth extraction, point-cloud back-projection, spherical geometry and centre fusion | VERY HIGH COLLISION | Restrict to non-spherical coconut geometry only if a technical effect beyond routine model substitution is proven | Official publication, family/status and full claim verification |
| Occlusion-aware dual-view fruit localization | Liu et al. (2025), DOI 10.1016/j.compag.2025.110634 | HIGH COLLISION | Observability decision and calibrated abstention rather than only dual-view localization | Full methods/results and claim comparison |
| Orchard multi-view RGB-D reconstruction | CN120655820A (2025), multi-view RGB-D fruit-bunch reconstruction; Liu et al. (2026), DOI 10.1016/j.compag.2026.111989 | HIGH COLLISION | Exact observability boundary under controlled baseline/visibility/calibration changes | Patent family/status; full paper |
| Geometry-aware point-cloud learning | Wang et al. (2025), DOI 10.1002/rob.22567 | POSSIBLE OVERLAP | Identifiability analysis and false-confident rejection | Full text |
| Occlusion-aware fruit shape priors | Liang et al. (2024), DOI 10.1016/j.compag.2024.108620 | HIGH COLLISION | Quantitative bounds when shape prior is mismatched or visible patch is insufficient | Full method and baselines |

**Required experiment:** compare visible-point centroid, sphere/ellipsoid fit, RGB-D centre method, triangulation and point-cloud registration. Intervene on visible fraction, patch location, camera baseline, pose/calibration error, depth noise and non-spherical shape mismatch. Report 3D centre/range error, interval coverage/width, false-confident rate, UNKNOWN utility and held-out counterfactual results.  
**Reject/hold if:** observability rule is a routine confidence threshold or cannot beat strong geometric baselines.  
**G1 decision:** HIGH COLLISION / HOLD.

## S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation

**Research problem:** terrain labels that ignore robot geometry, gait, contact support and operating envelope can produce misleading traversability estimates.

**Input:** terrain geometry/depth/LiDAR and declared robot configuration, gait, speed and payload.  
**Output:** robot-conditioned traversability estimate, support/clearance evidence, uncertainty and UNKNOWN outside the declared envelope.  
**Automatic GT:** terrain mesh/height map, friction/compliance parameters, simulated contact/support state, robot footprint and deterministic constraints.  
**Candidate claim:** an explicit contact/support feasibility envelope with calibrated abstention on unseen robot-terrain combinations.

| Claim element | Closest prior-art area / evidence | Preliminary mapping | Candidate distinction to test | Missing evidence |
|---|---|---|---|---|
| Risk-aware quadruped traversability map | TRIP, Oh et al. (2024), https://arxiv.org/abs/2411.17134 | HIGH COLLISION | Formal support-envelope test, not generic risk map | Full paper and implementation comparison |
| Gait-aware 3D mapping | Zhao et al. (2026), DOI 10.1016/j.isprsjprs.2026.02.010 | HIGH COLLISION | Calibrated out-of-envelope UNKNOWN and false-safe control | Full text |
| Continual terrain traversability learning | Bricarello et al. (2026), https://arxiv.org/abs/2609.39755 | POSSIBLE OVERLAP | Physics-derived support/clearance labels with held-out robot configuration | Full paper comparison |
| Robot sensor/contact-based terrain evaluation | CN119929016B (2025) | HIGH COLLISION | Quantitative uncertainty boundary across gait/payload/terrain shifts | Official claims/family/status |
| Physics/geometry terrain metrics | Gholami & Ramirez-Serrano (2025), DOI 10.3390/s25020439 | HIGH COLLISION | Demonstrate gain over geometry and physics baselines | Full experimental comparison |

**Required experiment:** geometry-only and physics-rule baselines; vary slope, roughness, steps/gaps, friction, compliance, payload, gait and sensor degradation; hold out combinations. Report false-safe rate, PR-AUC, constraint violations, calibration and UNKNOWN coverage.  
**Reject/hold if:** labels are not tied to explicit robot/gait assumptions or the candidate only restates risk-aware traversability.  
**G1 decision:** HIGH COLLISION / HOLD.

## S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies

**Research problem:** vibration caused by terrain can be confused with robot/system anomalies and sensor faults.

**Input:** synchronized IMU, body/joint state, motor/actuator and contact/force streams, terrain/contact context.  
**Output:** attribution among terrain excitation, robot anomaly, sensor fault, mixed/uncertain and UNKNOWN.  
**Automatic GT:** simulator dynamics, terrain/contact forces, injected robot faults and sensor faults with deterministic event schedules.  
**Candidate claim:** paired counterfactual source attribution with explicit non-identifiability under co-occurring causes.

| Claim element | Closest prior-art area / evidence | Preliminary mapping | Candidate distinction to test | Missing evidence |
|---|---|---|---|---|
| Vibration-based machinery/robot fault detection | Established vibration diagnosis field | HIGH COLLISION | No novelty in anomaly detection alone | Exact quadruped/legged-robot closest papers |
| Terrain-conditioned quadruped dynamics | Terrain perception and locomotion estimation literature | POSSIBLE OVERLAP | Counterfactual separation of external excitation from internal fault | Full-text search |
| IMU/joint sensor fault detection | Established sensor fault detection | HIGH COLLISION | Mixed terrain + robot + sensor fault identifiability | Patent and paper claim comparison |
| Physics residuals | Established model-based diagnosis | HIGH COLLISION | Measured attribution gain under paired interventions | Full baselines |

**Required experiment:** threshold/spectral, physics residual, unconditioned temporal and terrain-conditioned baselines. Cross terrain × gait × payload × injected robot fault × sensor fault. Report attribution macro-F1, false alarms/hour, onset delay, fault recall and UNKNOWN under non-identifiability.  
**Reject/hold if:** apparent gains arise by suppressing alarms or simulator labels encode the answer trivially.  
**G1 decision:** HIGH COLLISION / HOLD.

## H01 — Privacy-Preserving Identity-Free Occupancy Estimation

**Research problem:** occupancy estimation should not require identity recognition or persistent cross-session tracking, but absence of RGB does not prove privacy.

**Input:** identity-free sensor representations (e.g., depth/ToF/radar/aggregate environmental signals), room geometry and session-local observations.  
**Output:** occupancy map/count and obstacle state; no identity or persistent identifier.  
**Automatic GT:** simulator occupancy cells, agent geometry/position and obstacle geometry; simulator identity is evaluator-only and never a model target.  
**Candidate claim:** occupancy utility under a measured attacker-based privacy leakage and session non-persistence protocol.

| Claim element | Closest prior-art area / evidence | Preliminary mapping | Candidate distinction to test | Missing evidence |
|---|---|---|---|---|
| Privacy-preserving occupancy counting | Jeong & Park (2025), DOI 10.4218/etrij.2025-0022, ToF and clustering | DIRECT AREA OVERLAP | Quantified leakage/utility frontier under explicit attacker model | Full paper and cited works |
| Identity-free sensing | Privacy-preserving radar/ToF occupancy work | HIGH COLLISION | Session reset/non-persistence as measurable property | Search exact radar/ToF patent claims |
| Occupancy/obstacle estimation | Established indoor sensing | HIGH COLLISION | Joint occupancy and obstacle task only if gap demonstrated | Full text |
| Privacy metric/attacker probe | Privacy-preserving ML literature | POSSIBLE OVERLAP | A threat model tailored to occupancy sensor representation | Prior-art metric comparison |

**Required experiment:** occupancy/obstacle utility, attacker probes for identity-bearing attributes, session linkage test, retention audit and privacy-utility frontier. No identity target in training.  
**Reject/hold if:** privacy is inferred merely from removing RGB, or attacker probes recover persistent identity-bearing features.  
**G1 decision:** MEDIUM-HIGH COLLISION / HOLD.

## H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment

**Research problem:** multimodal home sensors can fail, drift or contradict each other; a system must distinguish hazard, no hazard and insufficient evidence.

**Input:** environmental, vibration, electrical/water/proximity and other declared home sensor streams with health/timestamp metadata.  
**Output:** supported hazard / supported no-hazard / insufficient evidence, evidence trace and sensor-health state.  
**Automatic GT:** simulator hazard source/event, sensor response model, fault schedule and deterministic evidence rules.  
**Candidate claim:** hazard-specific observability and fault-aware abstention calibrated to a missed-hazard constraint, rather than generic fusion.

| Claim element | Closest prior-art area / evidence | Preliminary mapping | Candidate distinction to test | Missing evidence |
|---|---|---|---|---|
| Degradation-aware multimodal hazard fusion | Heng et al. (2026), DOI 10.3390/s26237472 | HIGH COLLISION | Three-way evidence decision with hazard-specific observability | Full text and exact tasks |
| Structural crack inspection with multiple sensors | 2026 housing inspection research, https://www.sciencedirect.com/science/article/abs/pii/S1474034626005562 | HIGH COLLISION | Explicit distinction from crack localization/quantification | Full text |
| Crack + temperature/humidity/vibration fusion | Prior PUI89 G1 collision finding | VERY HIGH COLLISION | Do not claim generic deterioration fusion; compare exact sensor/event claim | Source retrieval and claim chart |
| Mould prediction from environmental time series | Prior PUI89 G1 collision finding | HIGH COLLISION | Avoid biological mould diagnosis; focus evidence sufficiency/fault observability only if defensible | Source retrieval and full-text review |
| Sensor fault diagnosis | Established field | HIGH COLLISION | Hazard decision impact of fault and contradiction | Closest methods and patents |

**Required experiment:** rule-based hazard thresholds, ordinary score fusion, fault-aware fusion. Inject stuck/drift/delay/dropout/contradiction. Report missed-hazard rate, unsupported alert rate, fault recall, lead time, three-way accuracy, calibration and coverage.  
**Reject/hold if:** alert reduction increases missed hazards beyond the predeclared bound or the contribution is generic multimodal fusion.  
**G1 decision:** HIGH COLLISION / HOLD.

## N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data

**Research problem:** handling events and impact exposure must be reconstructed despite changing payload, orientation, sensor placement and time alignment; impact is not proof of damage.

**Input:** synchronized IMU, contact/handling telemetry, sensor transforms, sampling and payload/configuration metadata.  
**Output:** event type, start/end time, sequence and impact exposure, with UNKNOWN for unsupported intervals.  
**Automatic GT:** rigid-body simulator state, contact events/impulses, sensor transforms and deterministic event rules.  
**Candidate claim:** separate reconstruction of event boundaries and exposure under payload/orientation and clock perturbation, rather than event classification alone.

| Claim element | Closest prior-art area / evidence | Preliminary mapping | Candidate distinction to test | Missing evidence |
|---|---|---|---|---|
| Parcel rough-handling recognition | Close 2026 parcel rough-handling recognition found in prior G1 screen | VERY HIGH COLLISION | Exact event boundary/exposure vs class label | Full citation, paper and claim chart |
| Unsupervised parcel-event detection | Close prior G1 finding | VERY HIGH COLLISION | Robustness to payload/orientation and clock drift | Full text |
| IMU package classification/shock monitoring | Established research and product patent space | HIGH COLLISION | Quantitative reconstruction, not threshold shock alarm | Patent families |
| Luggage inertial monitoring | Prior G1 patent collision | HIGH COLLISION | Specific event sequence and exposure uncertainty | Official claims/status |

**Required experiment:** peak threshold, spectral/handcrafted features, temporal classifier and reconstruction model. Vary payload, orientation, sensor placement, impact direction, sampling, drift and dropout. Report event macro-F1, boundary error, exposure MAE, calibration and UNKNOWN coverage.  
**Reject/hold if:** it reduces to parcel rough-handling classification or threshold shock detection.  
**G1 decision:** HIGH COLLISION / HOLD.

## N02 — Motion-Compensated Environmental Hazard Attribution for Energy-Constrained Smart Luggage

**Research problem:** movement of luggage can alter sensor readings and create apparent environmental changes; low-power sensing must distinguish these artefacts from actual environmental state changes.

**Input:** luggage pose/motion, asynchronous environmental sensors, timestamp uncertainty, sensor response and energy/activation metadata.  
**Output:** environmental hazard evidence attribution, motion-artefact estimate, uncertainty/UNKNOWN and measured energy/latency.  
**Automatic GT:** simulator environmental state, luggage pose/linear/angular motion, sensor response model, timestamps and deterministic fault/artefact injection.  
**Candidate claim:** paired counterfactual attribution that separates identical environmental conditions under different luggage motion from identical motion under different environmental changes, with explicit observability and energy bounds.

| Claim element | Closest prior-art area / evidence | Preliminary mapping | Candidate distinction to test | Missing evidence |
|---|---|---|---|---|
| Motion artefact compensation | Wearable/mobile sensor signal processing | POSSIBLE OVERLAP | Luggage-specific geometry/orientation and environmental source attribution | Exact papers/patents |
| Low-power environmental sensing | Established IoT/embedded sensing | HIGH COLLISION | Joint attribution-quality/energy/latency frontier | Exact energy-aware fusion prior art |
| Asynchronous multimodal fusion | Established sensor fusion | HIGH COLLISION | Event-time and motion-compensated evidence attribution | Claim-level search |
| Smart luggage hazard monitoring | Product patent space | NOT VERIFIED | No novelty inferred from luggage product context | Search luggage sensor patents |

**Required experiment:** stationary vs moving luggage, controlled environmental changes, same environment/different motion, same motion/different environment, sensor latency/drift/dropout, power-state budget. Compare raw threshold, motion-only compensation and multimodal timestamp-aware methods. Report attribution error, false attribution, energy/decision, latency, calibration and UNKNOWN coverage.  
**Reject/hold if:** environmental state cannot be independently varied from motion artefacts, or energy benefit is not measured.  
**G1 decision:** NOT SCREENED / HOLD.

## V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions

**Research problem:** road and water geometry under adverse visibility can be ambiguous; submerged or unreferenced areas may not be observable.

**Input:** vehicle-mounted camera/depth/LiDAR, vehicle pose, calibration, road reference and weather context.  
**Output:** road geometry, water extent/depth and hazard evidence with uncertainty/UNKNOWN.  
**Automatic GT:** simulator road profile/elevation, water surface, vehicle/camera pose, calibration and weather state.  
**Candidate claim:** vehicle-pose and road-reference-conditioned depth bounds with explicit non-observability under adverse conditions.

| Claim element | Closest prior-art area / evidence | Preliminary mapping | Candidate distinction to test | Missing evidence |
|---|---|---|---|---|
| Image-based flood-depth estimation | Established flood depth from street imagery | HIGH COLLISION | Vehicle motion/pose and local road geometry contribution | Full-text benchmark comparison |
| Vehicle-as-flood-gauge | Prior PUI89 G1 collision finding | HIGH COLLISION | Exact geometry and uncertainty bounds | Source claim chart |
| Road/water segmentation | Established perception | HIGH COLLISION | Do not claim segmentation novelty | Closest papers |
| Adverse-weather perception | Established multimodal perception | HIGH COLLISION | Calibrated UNKNOWN for submerged/unobservable geometry | Full papers and patents |

**Required experiment:** RGB-only flood-depth, geometry-reference, depth/LiDAR and fusion baselines. Vary water level, road slope, vehicle pose, reflection, turbidity, rain and calibration. Report depth MAE/RMSE, hazard recall, false-safe rate, interval coverage and UNKNOWN coverage.  
**Reject/hold if:** candidate only combines known flood-depth estimation with vehicle cameras.  
**G1 decision:** HIGH COLLISION / HOLD.

## V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention

**Research problem:** asynchronous sensor streams, clock uncertainty and faults can create stale or contradictory risk evidence.

**Input:** camera/radar/LiDAR/IMU/vehicle-state streams with acquisition timestamps, latency and health metadata.  
**Output:** risk state and uncertainty, event-time interval, contradiction/fault flags and UNKNOWN.  
**Automatic GT:** simulator world/vehicle state, acquisition times, clock offsets, latency/jitter/dropout/drift and deterministic risk rules.  
**Candidate claim:** risk-ordering stability and abstention driven by event-time uncertainty and modality contradiction, not simply timestamp synchronization.

| Claim element | Closest prior-art area / evidence | Preliminary mapping | Candidate distinction to test | Missing evidence |
|---|---|---|---|---|
| Asynchronous multimodal fusion | Established robotics/autonomous vehicle sensor fusion | HIGH COLLISION | Event-time interval and risk-ordering impact | Closest papers |
| Sensor time synchronization | Established clock alignment/temporal calibration | HIGH COLLISION | Risk-aware abstention under unresolved time uncertainty | Patent claim search |
| Sensor fault detection | Established fault diagnosis | HIGH COLLISION | Quantify risk consequence of contradictory/stale modalities | Exact integrated prior art |
| Uncertainty-aware risk estimation | Established risk estimation/calibration | HIGH COLLISION | Falsifiable reduction in unsupported high-confidence risk decisions | Full-text comparison |

**Required experiment:** naive synchronization, late fusion, timestamp correction and proposed event-time/abstention approach. Vary clock offset, jitter, latency, dropout, drift and contradictory events. Report risk MAE/macro-F1, alignment residual, fault recall, unsupported high-confidence rate, calibration and risk-coverage.  
**Reject/hold if:** abstention hides hazards or gains vanish against a competent asynchronous fusion baseline.  
**G1 decision:** HIGH COLLISION / HOLD.

## M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment

**Research problem:** rider-view depth estimation requires a road reference and a two-wheel-specific operating envelope; generic water segmentation is insufficient.

**Input:** rider-view camera, camera pose/calibration, road profile/reference, water surface and declared two-wheel geometry/operating envelope.  
**Output:** water depth relative to road, uncertainty, mobility hazard envelope and UNKNOWN when road/water reference is unobservable.  
**Automatic GT:** simulator road elevation, water surface, rider-view camera pose and deterministic two-wheel envelope.  
**Candidate claim:** rider-view geometric depth plus two-wheel-specific hazard assessment, with measurable gain over generic flood-depth perception.

| Claim element | Closest prior-art area / evidence | Preliminary mapping | Candidate distinction to test | Missing evidence |
|---|---|---|---|---|
| Camera flood-depth estimation | Established flood-depth perception | HIGH COLLISION | Rider viewpoint geometry only if it changes observability/error | Closest rider-view papers |
| Road/water reference geometry | Established monocular geometry and road plane methods | HIGH COLLISION | Coupling to a two-wheel mobility envelope | Exact integrated methods |
| Two-wheel stability/mobility under water | Motorcycle/scooter dynamics and water hazard adjacent fields | POSSIBLE OVERLAP | Explicit water-depth/road-profile operating envelope | Patents and studies |
| UNKNOWN under unobservable road/water boundary | Selective perception and uncertainty methods | POSSIBLE OVERLAP | Quantified false-safe reduction | Closest abstention work |

**Required experiment:** generic flood-depth baseline, rider-view geometry, two-wheel envelope and combined model. Vary road profile, water level, camera pose, reflection, turbidity and visibility. Report depth error, hazard PR-AUC, false-safe rate, interval coverage and UNKNOWN coverage.  
**Reject/hold if:** M01 duplicates V01 without a demonstrable two-wheel/rider-view technical effect.  
**G1 decision:** HIGH COLLISION / HOLD.

## M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults

**Research problem:** road disturbances, incipient two-wheel instability and sensor faults can produce overlapping signals.

**Input:** IMU, wheel speed, steering angle, suspension/contact and vehicle dynamics signals with timestamps and sensor-health metadata.  
**Output:** normal, road disturbance, instability, sensor fault, mixed/uncertain or UNKNOWN with calibrated onset/evidence.  
**Automatic GT:** simulator vehicle/rider state, road/contact state, parameters, inputs and deterministic instability/fault rules.  
**Candidate claim:** multi-cause separation with calibrated early warning and abstention under simultaneous road and sensor disturbances.

| Claim element | Closest prior-art area / evidence | Preliminary mapping | Candidate distinction to test | Missing evidence |
|---|---|---|---|---|
| Motorcycle stability estimation/control | Extensive motorcycle dynamics/control literature | HIGH COLLISION | No novelty in roll/yaw estimation alone | Exact papers and patents |
| IMU sensor fault detection | Established inertial fault diagnosis | HIGH COLLISION | Attribution under simultaneous instability and sensor fault | Exact integrated methods |
| Physics-based anomaly detection | Established model-based diagnosis | HIGH COLLISION | Quantified early warning under multi-cause interventions | Full-text comparisons |
| Two-wheel operating envelope | Vehicle dynamics literature | POSSIBLE OVERLAP | Explicitly bounded envelope and UNKNOWN outside it | Relevant standards/patents |

**Required experiment:** physics residual, threshold, temporal baseline and proposed multi-cause model. Vary road excitation, speed, payload, friction, steering input, sensor bias/drift/dropout and instability onset. Report event PR-AUC, onset lead time, false alarms, fault attribution, calibration and UNKNOWN coverage.  
**Reject/hold if:** model confuses road disturbance with instability or gains depend on simulator-specific shortcuts.  
**G1 decision:** HIGH COLLISION / HOLD.

---

## 4. Cross-topic collision and duplication controls

1. **C01 vs C02:** appearance grouping is not 3D localization. Do not use C01 class output as C02 geometry ground truth.
2. **S01 vs S02:** traversability is terrain/robot support feasibility; S02 is source attribution for vibration/anomaly. Do not reuse a terrain class as robot-fault GT.
3. **H01 vs H02:** occupancy/privacy is distinct from home hazard evidence assessment. No identity labels in H01; sensor fault and hazard event labels belong to H02.
4. **N01 vs N02:** N01 reconstructs luggage handling events; N02 attributes environmental hazard evidence after motion compensation. Keep datasets, outputs and claims distinct.
5. **V01 vs V02:** V01 estimates road/water geometry; V02 estimates risk from asynchronous/faulty evidence. V02 must not claim V01 perception.
6. **V01 vs M01:** both may use road/water geometry. M01 must demonstrate a rider-view and two-wheel-specific contribution beyond a renamed V01 pipeline.
7. **S02 vs M02:** both study dynamics/fault attribution but use distinct robot platforms, physics and operating envelopes. Platform substitution alone is not novelty.

## 5. Patent and literature retrieval ledger

| Topic | Current source evidence | Official full-text/claim verification | Family/status/prosecution verification |
|---|---|---|---|
| C01 | Broad fruit appearance classification collision | NOT COMPLETED | NOT COMPLETED |
| C02 | CN122550671A; CN120655820A; CN120937633A; CN117501990B; CN110298914B; journal works listed above | PARTIAL / NOT COMPLETE | NOT COMPLETED |
| S01 | TRIP; gait-aware quadruped mapping; CN119929016B | NOT COMPLETED | NOT COMPLETED |
| S02 | General vibration diagnosis, contact dynamics and sensor fault literature | NOT COMPLETED | NOT COMPLETED |
| H01 | Jeong & Park (2025), ToF privacy-preserving occupancy | ABSTRACT/SEARCH-LEVEL ONLY | NOT COMPLETED |
| H02 | Heng et al. (2026), housing inspection, prior G1 close findings | PARTIAL | NOT COMPLETED |
| N01 | Prior G1 parcel rough-handling, unsupervised event, IMU and luggage patent findings | PARTIAL | NOT COMPLETED |
| N02 | Adjacent motion artefact and low-power sensing only | NOT COMPLETED | NOT COMPLETED |
| V01 | Prior G1 flood-depth / vehicle-as-flood-gauge findings | PARTIAL | NOT COMPLETED |
| V02 | Asynchronous fusion/fault/risk adjacent field | NOT COMPLETED | NOT COMPLETED |
| M01 | Prior G1 flood-depth overlap | PARTIAL | NOT COMPLETED |
| M02 | Motorcycle stability and sensor-fault adjacent field | NOT COMPLETED | NOT COMPLETED |

**Important:** A source being absent from this ledger is NOT evidence that no prior art exists. Search coverage is incomplete.

## 6. Execution checklist and advancement gates

| Gate | Required artifact | Current status |
|---|---|---|
| G1-A | 12 narrow research claim cards | DOCUMENTED (this file) |
| G1-B | 12 source-backed full-text literature matrices | PARTIAL / NOT COMPLETED |
| G1-C | 12 official patent independent/dependent claim charts | NOT COMPLETED |
| G1-D | Family, priority, legal status and prosecution history | NOT COMPLETED |
| G1-E | Claim-level distinction signed off | NOT COMPLETED |
| G2 | Exact simulator/measurement protocol and independent GT | DOCUMENTED IN ALIGNMENT MATRIX; per-topic code not complete |
| G3 | Rights/provenance/privacy/hash approvals for any external data | NOT COMPLETED |
| G4 | Frozen splits, baselines, metrics, thresholds and counterfactuals | PROPOSED |
| G5 | Experiments, ablations, results and failure analysis | NOT RUN |
| G6 | Independent reproduction | NOT RUN |

### Minimum PASS rule
A topic cannot receive Novelty PASS until (a) closest relevant full texts are reviewed; (b) official patent claims/families/status are checked; (c) a claim-element matrix identifies a defensible technical distinction; (d) that distinction is not merely an application rename, known sensor combination, dataset, representation label or routine parameter change; and (e) reproducible experiments establish a meaningful effect against strong baselines. Patentability/FTO and journal acceptance are separate determinations.

## 7. Immediate next execution order

1. Finish official patent and closest-paper retrieval for **C02, H02, N01** first because current evidence indicates the strongest direct collisions and these can be screened out quickly if claims are already disclosed.
2. Run focused full-text and patent retrieval for **C01, S01, S02, H01, V01, V02, M01, M02** in parallel.
3. Screen **N02** as a separate reopened candidate; do not infer novelty from its NOT SCREENED status.
4. Only after a defensible gap remains, implement synthetic benchmark code with deterministic state-based GT and UNKNOWN handling.
5. No training, paid services, model downloads, CI, merge or deployment is implied or authorized by this dossier.

**Final portfolio decision:** claim cards and comparison matrices are documented for 12/12. Novelty PASS remains 0/12. All 12 remain HOLD pending complete evidence.
