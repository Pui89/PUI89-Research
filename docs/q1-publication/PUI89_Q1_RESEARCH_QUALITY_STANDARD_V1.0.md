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
| C01 — Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features | Appearance-based stage classification with temporal consistency and explicit UNKNOWN handling; do not claim biological maturity validation without independent evidence. | Stage-wise performance, illumination/season/site generalisation, temporal stability, abstention quality and calibration. |
| C02 — Uncertainty-Aware Coconut Detection, Range Estimation and Robotic Harvest-Target Localization | Joint target localization and calibrated spatial uncertainty under orchard constraints. | 2D/3D localization error, range error, uncertainty calibration, occlusion robustness and arm-reachability constraint violations. |
| S01 — Automatic Terrain Perception and Uncertainty-Aware Traversability Assessment for Quadruped Inspection Robots | Evidence-grounded traversability with uncertainty across terrain types, without treating a model score as physical safety proof. | Terrain-stratified performance, false-safe rate, abstention, cross-site generalisation and sensor/component ablations. |
| S02 — Balance-Loss Prediction and Recovery-State Assessment for Safe Quadruped Inspection | Early indicators of balance degradation and explicit recovery/safe-stop state assessment. | Warning lead time, stability-margin estimation, false alarms, missed events and safe-stop decision evaluation in controlled tests. |
| H01 — Privacy-Preserving, Identity-Free Perception for Shared Residential Common Areas | Task-relevant occupancy/environment understanding while minimizing identity-bearing information. | Task performance versus privacy leakage, data minimisation, modality ablation and robustness; no face identification. |
| H02 — Uncertainty-Aware Human-Aware Indoor Navigation and Safe-Hold Decisions | Human-aware clearance and uncertainty-conditioned stop/hold decisions in shared spaces. | Clearance error, near-miss proxies, safe-hold precision/recall, latency and scenario generalisation. |
| N01 — Learning Adaptive Wheel–Terrain Interaction for a Compact Four-Wheel Mobile Assistant | Wheel–terrain interaction estimation and adaptive mobility reasoning under changing surface conditions. | Slip/traction estimation error, odometry drift, terrain-stratified tests, sensor ablation and resource use. |
| N02 — Uncertainty-Aware Traversability and Mobility-Failure Prediction for Four-Wheel Outdoor Robots | Predict mobility degradation/failure with calibrated uncertainty and justified abstention. | Failure prediction lead time, false-safe rate, calibration, unseen-terrain generalisation and controlled failure scenarios. |
| V01 — Evidence-Grounded, Uncertainty-Aware Multimodal Temporal World Modeling for Predictive Road-Hazard Intelligence | Temporal fusion of road evidence with explicit evidence support, conflicts and uncertainty. | Hazard-wise precision/recall, warning lead time, calibration, modality ablation, weather/route generalisation and latency. |
| V02 — ECHO-Safe: Evidence-Conditioned Self-Challenging Intelligence for Reliable Road-Hazard Warnings | Evidence sufficiency and conflict-aware warning/abstention policy; challenge cases must be specified before evaluation. | Evidence sufficiency, conflict handling, justified abstention, false-warning/missed-hazard rates and robustness. |
| M01 — Uncertainty-Aware Multimodal Flood-Hazard Perception and Water-Depth Estimation for Rider Risk Assessment | Water-depth/risk estimation with uncertainty and traceable sensor/reference consistency. | Depth error against independent gauges or surveyed references, threshold sensitivity, calibration and environmental robustness. |
| M02 — Action-Conditioned Hybrid World Models for Predictive Mobility in Two-Wheelers | Action-conditioned dynamics with physics-consistency constraints and explicit simulation/real evidence separation. | Prediction error by horizon/action, physics violations, robustness, simulation-to-hardware gap and compute cost. |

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
