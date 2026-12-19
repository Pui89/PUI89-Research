# PUI89 — Q1 All-Topic Novelty Screening & Evidence Programme

**Date:** 19 December 2026  
**Status:** IMPLEMENTED AS A RESEARCH CONTROL DOCUMENT / G1 NOVELTY CLEARANCE: HOLD  
**Portfolio target:** all 12 registered topic slots across six products; N02 is a proposed thermal-intelligence replacement; canonical adoption is pending the separate registry review.  
**Execution mode:** parallel, synthetic-first, zero-cost/local-first; no human annotation and no pseudo-labels.

## 1. Objective and non-negotiable rule

Prepare every eligible PUI89 topic for a credible Q1-journal submission by establishing a defensible, falsifiable contribution before implementation and manuscript drafting. “Q1” is a journal-quartile classification, not a property that can be assigned to a topic or guaranteed by this plan. Novelty is not inferred from a new title, product application, material choice, model combination, dataset, or use of AI.

**Current portfolio decision: G1 = HOLD for every topic.** This document establishes the screening protocol and topic-specific novelty hypotheses. It does not claim that a systematic review, claim-level patent review, experiment, training run, validation, or journal submission has been completed.

## 2. Portfolio scope and naming control

Use the canonical topic IDs and working titles in `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`:

| ID | Product | Working research focus | Novelty question to test |
|---|---|---|---|
| C01 | Coconut Harvest AI | Appearance-group classification under visual variation | Does a measurable, appearance-only taxonomy plus controlled counterfactual/temporal robustness evaluation add knowledge beyond ordinary fruit classification and domain augmentation? |
| C02 | Coconut Harvest AI | Occlusion-aware 3D localization and geometric reconstruction | Does geometry-supervised uncertainty under cluster occlusion and multi-view change outperform established RGB-D/multi-view localization baselines in a clearly defined operating envelope? |
| S01 | Sentinel | Robot-conditioned terrain traversability with uncertainty | Does conditioning traversability on robot morphology, gait and operating envelope produce better calibrated transfer than terrain-only traversability methods? |
| S02 | Sentinel | Physics-guided separation of terrain vibration and robot anomalies | Can causal excitation/fault interventions and synchronized dynamics distinguish terrain-induced vibration from robot faults beyond conventional vibration classification or anomaly detection? |
| H01 | AI HOME | Identity-free occupancy estimation | Can occupancy be estimated without identity features or persistent identifiers while retaining calibrated performance under occlusion, sensor sparsity and household layout changes? |
| H02 | AI HOME | Sensor-fault-aware multimodal hazard evidence assessment | Does explicit three-state evidence handling (hazard / supported no-hazard / UNKNOWN) under sensor faults and modality contradiction improve risk–coverage over fusion systems that force a binary decision? |
| N01 | AI NOMAD | Luggage handling-event reconstruction from multimodal sensors | Does pose-compensated, contact-aware event reconstruction quantify handling exposure across payload/orientation changes better than inertial-only activity recognition? |
| N02* | AI NOMAD | Thermal-model residual-based detection of cooling degradation and energy-aware control in mobile Edge-AI luggage | Can a thermal model conditioned on workload and ambient state distinguish cooling degradation from normal thermal variation, and can the diagnosis improve energy/temperature trade-offs over established control baselines? |
| V01 | AI Global SUV | Road and water-hazard perception in adverse conditions | Does joint road/water geometry with calibrated uncertainty improve hazard perception under visibility/weather shifts over single-frame object/semantic baselines? |
| V02 | AI Global SUV | Asynchronous multimodal risk estimation with fault-aware abstention | Does explicit timestamp uncertainty, sensor disagreement and abstention improve risk calibration when modalities are asynchronous or faulty? |
| M01 | Step-Through Scooter | Rider-view floodwater depth and two-wheel hazard assessment | Does rider-view geometry and vehicle-specific hazard envelope improve depth/risk estimation over generic flood segmentation or monocular depth? |
| M02 | Step-Through Scooter | Physics-guided two-wheel stability anomaly detection under sensor faults | Can physics-consistent counterfactual disturbances separate road excitation, instability and sensor faults more reliably than generic IMU anomaly detection? |

`*N02 is a proposed replacement candidate pending the registry change in PR #266.` The former motion-compensated environmental-hazard-attribution candidate is superseded. The proposed N02 scope is thermal-model residual diagnosis of cooling degradation plus energy-aware supervisory fan/load control for mobile Edge-AI luggage. N02 remains a candidate for screening only; G1 is HOLD / NOT ESTABLISHED. Thermal modelling, residual-based fault diagnosis, fan control and smart-luggage cooling have adjacent prior art. A full-text literature comparison and official claim-level patent review are required. Do not mark Novelty PASS or begin implementation/training until the scope is approved and the differentiating claim survives review.



### N02 — AI NOMAD thermal-model residual diagnosis (candidate update)

**Candidate title:** Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage.

**Candidate claim to test:** A workload- and ambient-conditioned thermal response model may help distinguish cooling-path degradation from normal workload/ambient temperature changes; the diagnostic may then inform energy-aware supervisory fan-speed and compute-load control.

**Known collision zones:** thermal observers and RC models; residual-based fault detection; fan/RPM and airflow fault monitoring; workload-aware thermal management; predictive or model-predictive fan control; portable/enclosed electronics cooling; smart-luggage temperature sensing and automatic fan operation. These areas make a broad novelty claim unsafe.

**Required discriminating experiments:** vary workload, ambient boundary conditions, cooling-path degradation and sensor faults independently; compare threshold, rate-of-rise, thermal-observer-only, residual-threshold and conventional energy-aware controller baselines; measure fault confusion, detection delay, false alarms, peak temperature/constraint violations, fan duty/energy and compute-throttling impact. Use grouped unseen thermal configurations and counterfactual fault schedules.

**Ground truth:** deterministic simulator state and injected fault schedules only for the initial synthetic study. No human annotation, manual correction or pseudo-labels. Synthetic results must not be described as physical performance.

**Decision:** G1 HOLD. No Novelty PASS, implementation, training, test, physical calibration or validation is claimed. If claim-level comparison shows no defensible distinction, reject or redesign N02 rather than preserving the topic count.

## 3. G1 novelty-screening protocol — required for every topic

### G1.1 Freeze the research claim before searching
For each topic, write one primary contribution claim in this form:

> Under **[declared conditions]**, **[specific method/mechanism]** improves or reveals **[measurable outcome]** compared with **[closest baseline]**, because **[testable mechanism]**; the claim is falsified if **[predeclared failure condition]**.

Split broad claims into atomic claims. Do not use “first”, “novel”, “state of the art”, “real-time”, “robust”, “safe” or “energy-efficient” without a defined comparison and evidence.

### G1.2 Search the closest prior art
For each atomic claim, search:
1. Peer-reviewed journal and conference literature (IEEE Xplore, ACM Digital Library, SpringerLink, ScienceDirect, PubMed where relevant, arXiv for preprints clearly marked as such, Crossref/OpenAlex/Semantic Scholar for discovery).
2. Patent publications and full claim sets (Google Patents, WIPO PATENTSCOPE, Espacenet, national patent offices).
3. Benchmarks, datasets, open-source implementations and technical reports that establish the strongest relevant baselines.

Search exact task terms, synonyms, mechanism terms, sensor combinations, evaluation terms and negative/alternative formulations. Search by application and by underlying method; a paper from another industry can be the closest prior art. Record search date, database, exact query, filters, result count and screening decisions. Follow citation chains backward and forward. Deduplicate versions and patent family members.

### G1.3 Build claim-to-prior-art comparison
For every closest paper/patent, record:
- Full citation, DOI/publication number, family members, year, venue/status and stable URL.
- Exact claim/feature being compared; patent claim number and exact passage where applicable.
- Task, operating context, sensors, data/GT source, method, baseline, metrics and limitations.
- What is identical, partially overlapping and genuinely different.
- Whether the alleged difference is technical and measurable, or merely wording/application.
- Whether the prior work anticipates the claim or makes it obvious when combined with another reference.
- What experiment would demonstrate the difference and what result would falsify it.

Do not infer freedom to operate from a literature review. Patentability and freedom-to-operate are different questions; legal conclusions require qualified patent counsel.

### G1.4 Minimum novelty evidence
A topic cannot receive G1 PASS until all are present:
- Search log covering scholarly literature, patents and adjacent application domains.
- At least the 10 closest relevant works where the field provides that many; if fewer are found, document the query breadth and stopping rationale. This is a minimum screening target, not a claim that ten sources prove novelty.
- Claim-level comparison of the closest patent documents, including independent claims and relevant dependent claims.
- A gap statement that survives the closest-work comparison.
- One falsifiable contribution claim and one explicit negative result that would reject it.
- A baseline/ablation plan showing that the contribution is isolated from model size, data volume, sensor count and compute budget.
- A feasibility note for zero-cost implementation and lawful data/model rights.
- Independent second-pass review of the search and claim matrix before PASS.

If any element is missing, conflicting or inaccessible: HOLD. If a close prior work already discloses the core claim and no defensible distinction remains: REJECT or redesign the claim; do not rename it.

## 4. Topic-specific novelty tests and likely collision zones

| ID | Search collision zones | Required differentiating experiment | Reject/hold trigger |
|---|---|---|---|
| C01 | Fruit maturity/quality classification; appearance grading; domain generalization; temporal classification | Hold out object identities and appearance parameter ranges; compare rule/SVM/CNN/embedding and temporal baselines under controlled lighting/occlusion counterfactuals | If four groups require subjective labels or imply biological maturity, HOLD/REJECT |
| C02 | Fruit detection; RGB-D localization; multi-view geometry; occlusion-aware 3D detection; uncertainty-aware depth | Geometry-derived GT; compare RGB, RGB-D and multi-view; stratify by occlusion/range; calibration and error propagation | If contribution is only applying a known detector to coconuts, REJECT |
| S01 | Terrain traversability; legged robot foothold planning; robot-conditioned terrain maps; uncertainty estimation | Cross robot morphology/gait envelopes and unseen terrain seeds; compare terrain-only vs robot-conditioned models | If “robot-conditioned” is only a metadata input without measurable benefit, REJECT |
| S02 | Vibration-based fault diagnosis; terrain classification; condition monitoring; domain adaptation | Factorial simulator interventions independently vary terrain excitation and injected robot fault; test unseen combinations and synchronized sensor ablations | If labels conflate external excitation and machine fault or no causal intervention exists, HOLD |
| H01 | Occupancy detection; privacy-preserving sensing; radar/mmWave/PIR/CO2 fusion; anonymous people counting | Compare identity-free sensor sets across layout/occlusion; measure occupancy error and privacy attack surface without identity labels | If method relies on identity recognition or persistent tracking, REJECT |
| H02 | Multimodal anomaly/hazard detection; sensor fault diagnosis; open-set recognition; selective prediction | Inject sensor dropout, bias, stuck-at, delay and contradiction; evaluate three-state evidence and risk–coverage | If UNKNOWN is silently mapped to no-hazard, REJECT |
| N01 | IMU luggage activity recognition; impact detection; baggage handling classification; contact dynamics | Factor payload, orientation, contact surface and handling event; compare IMU-only vs pose/contact-aware reconstruction; use simulator contact impulse GT | If impact score is presented as physical damage diagnosis, REJECT |
| N02* | Thermal observers / RC models; residual-based fault diagnosis; fan/RPM and airflow monitoring; workload-aware cooling; energy-aware fan/load control; smart-luggage cooling | Independently vary workload, ambient boundary conditions, cooling-path degradation and sensor faults; compare threshold, rate-of-rise, observer-only, residual diagnosis and energy-aware control baselines | Reject broad thermal monitoring or fan automation claims; require a claim-level distinction in workload/ambient-conditioned cooling-degradation diagnosis and measured energy/temperature trade-offs |
| V01 | Road-scene understanding; flood/water segmentation; adverse-weather perception; monocular depth | Hold out weather/road geometry; compare segmentation-only vs geometry-aware risk; calibrate uncertainty by visibility | If claim implies safe wading or relies only on generic segmentation, REJECT |
| V02 | Asynchronous sensor fusion; temporal alignment; fault-tolerant fusion; uncertainty-aware decision systems | Controlled timestamp jitter, dropout, calibration drift and disagreement; compare synchronous assumption vs explicit time uncertainty and abstention | If timestamps are merely concatenated features or abstention is not evaluated, REJECT |
| M01 | Floodwater segmentation/depth; road geometry; rider-view perception; two-wheel risk models | Compare generic flood depth vs rider-view geometry and scooter-specific envelope under held-out road profiles | If only generic flood segmentation is delivered, REJECT |
| M02 | Motorcycle stability estimation; IMU anomaly detection; road roughness/vibration; sensor fault detection | Independently inject road disturbance, instability state and sensor faults; evaluate class separation and early-warning calibration | If no validated simulator dynamics envelope or labels are circular, HOLD |

These are search hypotheses and collision zones, not statements that prior art has or has not disclosed the contribution.

## 5. Shared experimental and reporting rules

- Synthetic-first is allowed, but synthetic ground truth and physical measured ground truth must remain separate.
- Permitted automatic GT: known scene geometry, simulator state, physics, calibrated sensor measurements, deterministic event rules and metadata.
- Prohibited: human annotation, manual label correction, pseudo-labels, and model predictions treated as GT.
- Unsupported or unobservable state = `UNKNOWN`; never convert it into a negative label.
- Split by independent scene, object, tree, terrain layout, route, household layout, vehicle configuration or simulator episode. Never randomly split adjacent frames from the same sequence across train/test.
- Compare simple, reproducible baselines before larger learned models. Report compute, runtime, memory, seeds, uncertainty, failures, exclusions and negative results.
- Pre-register primary metrics, acceptance thresholds, ablations and stopping criteria before opening the locked test set.
- Dataset/model/code commercial and AI-training rights, provenance, privacy, origin/control and SHA-256 must pass before use. No Kaggle, paid API, paid cloud/GPU or unapproved Actions.
- Model names are candidates, not approved dependencies. Verify current licences and provenance at time of use.
- A synthetic-only result can support a simulation/method paper if scientifically substantial and transparently bounded; it cannot establish physical performance.

## 6. Q1 paper architecture and release gates

Each paper must contain:
1. A narrow problem definition and a reproducible gap statement.
2. Closest-work review and claim-to-prior-art matrix.
3. Method with equations/algorithm and explicit assumptions.
4. Automatic-GT construction and independent provenance.
5. Baselines, ablations, counterfactual/OOD tests and locked splits.
6. Statistical analysis, calibration, uncertainty and failure cases.
7. Reproducibility package and lawful artifact availability.
8. Limitations, scope boundaries and no unsupported safety/product claims.

Release gates:
- **G0 Scope:** canonical ID/title, research question and boundaries frozen.
- **G1 Novelty:** systematic search + claim-level prior-art matrix + independent review; PASS/HOLD/REJECT.
- **G2 Design:** method, GT, baselines, splits, metrics and falsification criteria approved.
- **G3 Rights:** data/model/code rights and provenance approved.
- **G4 Implementation:** source, config, environment and deterministic run artifacts committed.
- **G5 Experiments:** training/evaluation actually executed; logs and hashes retained.
- **G6 Validation:** independent reproduction or physical validation where claimed.
- **G7 Manuscript:** journal scope and current quartile verified at submission time; manuscript internally reviewed.

No topic skips a gate. A G1 PASS is not a guarantee of acceptance or a Q1 publication.

## 7. Parallel execution order

**Wave A — start first (strong simulator/automatic-GT fit):** S02, N01, M02, V02, H02.  
**Wave B — geometry/perception:** C02, S01, V01, M01.  
**Wave C — appearance/privacy:** C01, H01.  
**Wave A candidate extension:** N02 enters G1 literature/patent screening after the proposed registry update is approved; it remains HOLD until claim-level comparison establishes a defensible distinction.

All waves may perform literature and patent discovery in parallel. Implementation priority does not change novelty status. Select the first manuscript only after G1 and G2 evidence, not by product preference.

## 8. Live status register

| ID | G0 scope | Scholarly search | Patent claims | Claim matrix | Independent review | G1 decision |
|---|---|---|---|---|---|---|
| C01 | Registry-defined | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET CREATED | NOT YET DONE | HOLD |
| C02 | Registry-defined | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET CREATED | NOT YET DONE | HOLD |
| S01 | Registry-defined | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET CREATED | NOT YET DONE | HOLD |
| S02 | Registry-defined | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET CREATED | NOT YET DONE | HOLD |
| H01 | Registry-defined | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET CREATED | NOT YET DONE | HOLD |
| H02 | Registry-defined | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET CREATED | NOT YET DONE | HOLD |
| N01 | Registry-defined | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET CREATED | NOT YET DONE | HOLD |
| N02* | Proposed thermal scope; registry approval pending PR #266 | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET CREATED | NOT YET DONE | HOLD / NOT ESTABLISHED |
| V01 | Registry-defined | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET CREATED | NOT YET DONE | HOLD |
| V02 | Registry-defined | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET CREATED | NOT YET DONE | HOLD |
| M01 | Registry-defined | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET CREATED | NOT YET DONE | HOLD |
| M02 | Registry-defined | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET CREATED | NOT YET DONE | HOLD |

## 9. Definition of done for this programme

The programme is not complete when this document is merged. It is complete topic-by-topic only when each eligible topic has:
- a dated reproducible scholarly and patent search log;
- a claim-level comparison against the closest work;
- a written gap and falsification condition;
- an independent second-pass review;
- an evidence-backed G1 decision;
- and, for Q1 submission, completed G2–G7 evidence appropriate to the paper's claims.

**Current honest status:** framework committed on a working branch; novelty clearance for all topics remains HOLD. No claim of novelty PASS, completed systematic review, physical validation, or Q1 acceptance is made.
