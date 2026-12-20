# PUI89 Q1 Research Quality Standard v1.0

**Scope:** all six active PUI89 products and all twelve canonical research topics.  
**Status:** proposed research-governance standard; it does not certify novelty, scientific validity, Q1 journal status, or submission readiness.

## 1. Purpose and publication principle

This standard defines the minimum scientific evidence expected before a PUI89 study is described as Q1-submission-ready. Q1 is a journal quartile designation that depends on the ranking database, subject category and reporting year. It is not a property that can be guaranteed for an individual manuscript. Verify the target journal's current status in the relevant authoritative database at the time of submission.

A strong paper must make a clear, testable contribution beyond replacing one model with another. Every claim must be traceable to a protocol, data source, experiment and analysis. Planned work, simulated results, measured results and independently verified evidence must never be conflated.

## 2. Mandatory quality dimensions

Every topic must address all ten dimensions below. A dimension may be marked NOT APPLICABLE only with a written scientific justification.

1. **Research gap and state of the art:** systematic, reproducible literature search; dated search strategy; claim-to-source matrix; comparison of datasets, methods, limitations and evaluation protocols.
2. **Novelty and contribution:** explicit distinction from the closest prior work; a contribution statement that can be falsified or independently assessed; no novelty claim based solely on a new product name, dataset combination or model swap.
3. **Research questions and hypotheses:** measurable outcomes, defined unit of analysis, target population/environment and falsifiable hypotheses established before test-set access.
4. **Baselines:** simple, conventional and relevant strong baselines; fair compute/data conditions; exact versions and configurations; comparison against the closest prior methods where reproducible and rights-permitted.
5. **Ablation and component analysis:** isolate the contribution of sensors, modalities, features, temporal context, geometry, rules, model components and uncertainty mechanisms. Do not claim component value without a controlled comparison.
6. **Independent validation:** evaluate against reference evidence that is independently measured or traceably sourced and is not the same signal/rule used to generate operational labels.
7. **Generalisation and robustness:** evaluate across held-out sites, environments, devices, routes, sessions, seasons, lighting, weather or terrain as appropriate. Use group-aware splits to prevent leakage.
8. **Statistical analysis:** predefine primary outcomes; justify sample size where feasible; report effect sizes, confidence intervals, error distributions and suitable paired/grouped tests; address multiple comparisons and missing data.
9. **Efficiency and deployment constraints:** report latency, throughput, memory, CPU/GPU class, energy/power where measurable, model size and failure/degraded-mode behaviour. State the actual hardware and runtime.
10. **Reproducibility and transparency:** preserve protocol, code/configuration, dependency and model versions, seeds, data provenance/rights, split manifests, logs, metrics, exclusions, failures and deviations to the extent lawful.

## 3. PUI89 automatic-label governance

The Founder-approved policy is **zero human labeling**. No person may manually annotate, draw boxes or masks, classify samples, correct generated labels or create training labels by visual inspection. **Pseudo-labels are prohibited.**

Only these five sources may generate operational labels:

1. **Sensor-derived direct measurements** — calibrated sensor readings with units, timestamp, device identity and quality flags.
2. **Geometry-based labels** — calculations from calibrated geometry, coordinate frames, known dimensions and documented transforms.
3. **Deterministic rule-based labels** — explicit, version-controlled rules with thresholds, rationale and execution logs.
4. **Physics-based labels** — documented equations, physical constraints and parameter assumptions with uncertainty propagation where applicable.
5. **Metadata-based traceable reference records** — authoritative records linked to the exact sample/event, source and timestamp.

If evidence is missing, conflicting, out of calibration or below a predeclared quality threshold, emit **UNKNOWN / ABSTAIN** rather than guessing. Every label must record its method category, source references, generator/rule/formula version, timestamp, calibration state, confidence or uncertainty where meaningful, and provenance.

Operational labels and evaluation references must be stored separately. A label generated from a sensor/rule cannot independently validate that same sensor/rule. Do not recycle test predictions as labels or reference truth. No source category automatically constitutes ground truth; independence and traceability must be demonstrated.

## 4. Twelve-topic contribution and evaluation matrix

| Topic | Minimum distinctive scientific contribution to test | Essential evaluation |
|---|---|---|
| C01 — Automatic Coconut Appearance-Group Classification under Visual Variations | Classify four operational groups of observable external appearance under visual nuisance changes; no biological maturity, internal quality, cultivar or harvest-readiness claim. | Group-wise performance, lighting/viewpoint/texture/occlusion robustness, cross-generator generalisation, calibration and UNKNOWN handling. |
| C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | Localize visible coconut targets in 3D and quantify geometric/range uncertainty under occlusion and multi-view changes. | 3D localization/reconstruction error, reprojection residual, calibration/pose uncertainty propagation, occlusion robustness and UNKNOWN coverage. |
| S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | Estimate traversability conditional on a declared quadruped geometry, gait and operating envelope; no universal terrain-safe label. | Terrain-property and traversability error, false-safe risk, uncertainty calibration, abstention, held-out terrain/robot configurations and sensor ablations. |
| S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | Distinguish external terrain/contact excitation from robot/system anomalies using synchronized dynamics and sensor evidence. | Source-attribution macro-F1, fault precision/recall, false alarms, detection delay, sensor-fault robustness and UNKNOWN coverage. |
| H01 — Privacy-Preserving Identity-Free Occupancy Estimation | Estimate occupancy without identity recognition or persistent cross-session identifiers; define a measurable privacy threat model. | Occupancy utility, identity/linkability leakage, privacy–utility frontier, layout/domain shift and modality ablations. |
| H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | Distinguish supported hazard, supported no-hazard and insufficient evidence under sensor faults and contradictory modalities. | Hazard-wise false-safe/false-alarm rates, evidence consistency, risk–coverage, fault detection, latency and UNKNOWN handling. |
| N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data | Reconstruct handling events and quantify impact exposure from time-aligned inertial/contact telemetry across payload and orientation changes. | Event Macro-F1, onset/boundary error, impact-impulse error, calibration, payload/orientation/contact-surface shift and sensor-fault robustness. |
| N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | Detect cooling degradation against a transient healthy thermal reference under ambient/workload variation; assess energy-aware fan/load control within a declared luggage envelope. | Residual error, fault precision/recall, diagnosis delay, thermal constraint violations, energy use, sensor-fault robustness and uncertainty coverage. |
| V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | Estimate road/water geometry and hazards under weather and visibility changes; no safe-crossing or wading-capability claim. | Geometry/depth error, hazard-wise precision/recall, uncertainty calibration, optical degradation and held-out route/weather generalisation. |
| V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | Estimate vehicle risk while exposing timestamp uncertainty, sensor contradiction, faults and insufficient evidence. | Event-time fusion error, risk calibration, stale-data/fault detection, false-warning/missed-hazard rates and abstention quality. |
| M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | Estimate water depth relative to rider-view road geometry and assess a two-wheel-specific hazard envelope. | Metric depth error against independent references, camera-pose/road-geometry robustness, uncertainty calibration and false-safe risk. |
| M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | Detect incipient instability and distinguish road disturbances from sensor faults within a declared two-wheel dynamics envelope. | Instability detection delay, false alarms, attribution accuracy, sensor-fault robustness, parameter sensitivity and UNKNOWN coverage. |

These are proposed contribution directions, not proof of novelty. Each topic must complete a focused literature comparison before its novelty statement is accepted.

## 5. Experimental design and leakage controls

- Define the unit of independence before splitting. Group by tree/orchard, robot/device, home/site, route/vehicle, rider/session, camera, day or other shared source as applicable.
- Keep training, validation and sealed test sets separate. External test data should be independently sourced where feasible.
- Do not split adjacent video frames or repeated measurements from the same physical event across train and test.
- Freeze primary metrics, thresholds and hypotheses before final test evaluation. Label post-hoc analyses as exploratory.
- Report class imbalance, coverage, abstention rate, calibration and subgroup performance; accuracy alone is insufficient.
- Include negative results, failure cases, exclusions and protocol deviations.
- Simulation and synthetic fixtures may support software development and controlled analysis, but must be labeled SIMULATED/SYNTHETIC and never presented as real-world hardware validation.

## 6. Rights, privacy, technology and resource gates

No data, media, model, software or hardware may be used merely because it is publicly accessible or free of charge. Verify asset-level provenance, commercial AI-training/adaptation rights, privacy, redistribution limits and source authority before use. Apply the current PUI89 media-origin exception and separate non-media technology-origin/control restrictions; record the exact decision for every asset/resource. Unknown or ambiguous rights mean HOLD.

Use zero-cost resources only: no paid API, subscription, cloud GPU, paid service or purchase under this programme. Do not invoke GitHub Actions or other workflows without explicit approval. A document or registry entry does not mean a resource was acquired, approved for training or executed.

## 7. Research maturity gates

| Stage | Required evidence | Permitted status wording |
|---|---|---|
| R0 — Gap identified | Dated literature search, closest-work comparison, problem definition | Research gap identified; novelty unconfirmed |
| R1 — Method specified | Testable hypotheses, method, label provenance design, baselines, metrics, split/statistical plan | Method specified; no experiment claimed |
| R2 — Pipeline implemented | Reproducible code/config, automatic-label generator, provenance records, tests and integrity checks | Implemented; execution status stated separately |
| R3 — Experiments and independent validation completed | Actual run logs, held-out results, independent reference evidence, statistics, robustness, ablations and failures | Tested/validated only to the exact documented scope |
| R4 — Manuscript ready for submission | Complete evidence package, independent review, claim-to-evidence matrix, ethics/rights statements and current journal-fit check | Manuscript-ready; not accepted or guaranteed Q1 |

A stage cannot be passed by documentation alone when its evidence requires execution or independent review. Use **PROPOSED / IMPLEMENTED / TESTED / VALIDATED / NOT YET VERIFIED** precisely.

## 8. Minimum manuscript package

Each paper must contain: (a) reproducible literature-search method and gap matrix; (b) novelty/contribution statement; (c) research questions and hypotheses; (d) data and rights/provenance statement; (e) automatic-label method and independence statement; (f) protocol and leakage-resistant split design; (g) baselines and ablations; (h) primary/secondary metrics and statistical plan; (i) results with uncertainty and failure analysis; (j) generalisation and efficiency analysis; (k) limitations and reproducibility materials; and (l) claim-to-evidence matrix plus independent review record.

## 9. Current portfolio status

This standard is a research-quality specification. It does not mean that any of the twelve topics has completed R3/R4, that data rights have been cleared, that training or evaluation has run, or that novelty has been established. Report actual evidence separately for each topic. No Q1 acceptance or publication outcome is guaranteed.
