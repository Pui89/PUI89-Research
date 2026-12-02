# PUI89 Master Engineering Baseline v1.0

**Version:** 1.0  
**Date:** 3 December 2026  
**Status:** Proposed engineering baseline — owner review required  
**Portfolio authority:** Exactly six active products; Shared AI Core is common infrastructure, not a product.  
**Purpose:** A navigational engineering baseline that connects product requirements, AI capabilities, hardware planning, evidence, safety and validation. It complements—not replaces—the detailed governance, technology-map and BOM documents linked below.

> **Truth rule:** A capability in this document is a proposed or specified engineering target unless its implementation and test evidence are linked in the relevant repository. No physical prototype, product performance, field validation, certification, manufacturing readiness or commercial readiness is implied.

## 1. Executive direction

PUI89 is an independent, founder-led AI & Robotics initiative. Its long-term direction is a globally trusted Industrial AI & Physical Intelligence Platform Company.

**Strategy:** Build the Core. Prove the Products. Scale Globally.  
**Slogan:** From AI Projects to AI Products. Build. Prove. Deliver.

The engineering objective is to develop six distinct products on a reusable, hardware-neutral software foundation. Product teams must define a real user need, operating environment, measurable requirements, hazards, evidence and acceptance tests before committing to hardware or model choices.

### 1.1 Portfolio boundary

| ID | Active product | Primary mission | First engineering proof |
|---|---|---|---|
| P01 | Coconut Harvest AI | Orchard perception and supervised harvesting support | Four-class maturity assessment with traceable real-orchard evidence |
| P02 | PUI89 Sentinel — All-Terrain Inspection Robot Dog | Human-supervised quadruped inspection | Stable, bounded inspection mission with safety and evidence logging |
| P03 | PUI89 AI HOME — Indoor Assistance Robot | Indoor environmental awareness and assistance | Privacy-preserving indoor perception and safe assistance workflow |
| P04 | PUI89 AI NOMAD — Compact Four-Wheel Mobile Assistant | User-directed outdoor mobile assistance | Four-wheel mobility, obstacle awareness and safe-stop evaluation |
| P05 | PUI89 AI Global SUV | Driver-facing mobility intelligence | Advisory-only road-hazard perception and warning evaluation |
| P06 | PUI89 AI Step-Through Scooter | Rider-facing mobility intelligence | Advisory-only road/flood hazard awareness and rider-information evaluation |

**Not products:** PUI89 Shared AI Core, Security Core, Intelligence Factory and PUI89-Research are shared infrastructure or programme resources. Extreme Flood Rescue AI is retired from the active portfolio. Flood awareness may be a bounded advisory capability inside a relevant active mobility product. Sentinel narcotics/X-ray screening is excluded.

## 2. Engineering status vocabulary

Use the most advanced state supported by dated, reviewable evidence:

1. **Proposed** — concept or hypothesis.
2. **Specified** — requirements and measurable acceptance criteria documented.
3. **Implemented** — code, CAD, circuit or design artefact exists.
4. **Software-tested** — named tests ran and results are retained.
5. **Simulated** — tested in a named simulator with version and assumptions.
6. **Bench-tested** — identified physical component tested in a controlled setup.
7. **Integrated-tested** — specified subsystems tested together.
8. **Field-tested** — supervised test in a defined real environment.
9. **Validated** — intended need and acceptance criteria supported by reviewed evidence in the intended context.
10. **Released / Certified** — only after the relevant release or independent conformity gate is documented.

A test not run is **Not Tested**, not Pass. Synthetic, simulated, estimated and measured results must never be conflated.

## 3. Shared AI and software architecture

The Shared AI Core is the common software foundation. It is not a seventh product and does not make product-specific safety decisions.

### 3.1 Four common contracts

- **Observation:** source, timestamp, modality, sensor/model identity, quality, calibration state and provenance.
- **WorldState:** time-aware interpretation of observations, including uncertainty, stale/missing/conflicting evidence and coordinate frames.
- **ActionProposal:** bounded, explainable recommendation with preconditions, confidence/uncertainty, expiry and human-review requirement.
- **FailureReport:** fault, degraded mode, rejected input, safety-state transition, recovery action and supporting evidence.

### 3.2 Reusable AI capability layers

| Layer | Candidate tasks | Required safeguards and evidence |
|---|---|---|
| Data and perception input | RGB/video, depth, thermal, LiDAR, radar, audio, IMU, GNSS, wheel/vehicle telemetry where actually installed | Sensor identity, timestamp, calibration, quality, privacy and provenance |
| Visual perception | Detection, classification, segmentation, tracking, scene parsing, OCR only where justified | Class definitions, annotation protocol, per-class metrics, false-positive/negative review |
| Spatial understanding | Depth, geometry, occupancy, free space, point clouds, localisation and mapping | Ground-truth method, coordinate frame, calibration, uncertainty; relative depth is not metric distance |
| Temporal intelligence | Event detection, tracking over time, forecasting, anomaly and change detection | Sequence-level splits, event latency, false-alert rate, missing-data tests |
| Multimodal fusion | Camera + depth/LiDAR/thermal/IMU/GNSS/telemetry as available | Synchronisation, sensor health, disagreement handling and modality-ablation tests |
| Reasoning and language | Grounded VLM/LLM summaries, evidence explanation, task interpretation | Source-grounded output, hallucination tests, abstention and human review |
| Planning and assistance | Route or task proposals, risk ranking, operator/rider alerts | Bounded operating domain; no direct safety authority from a foundation model |
| Edge execution | CPU/GPU/NPU/MCU workload placement, quantisation, scheduling and fallback | Exact hardware, latency distribution, memory, power and thermal measurements |
| Safety and recovery | Watchdogs, interlocks, emergency stop, safe-state transitions and manual override | Independent deterministic protection; fault-injection and recovery tests |
| Evidence intelligence | Evidence Passport, experiment records, provenance and audit trail | Immutable revision, traceability, reproducibility and privacy controls |

### 3.3 Model and technology selection gates

Model families and tools listed in research documents are candidates, not automatically approved dependencies. For every exact revision, verify developer and origin, code licence, weight licence, training-data statements where available, dataset rights, commercial-use rights, redistribution terms, dependencies, security, maintenance, hardware fit and benchmark reproducibility.

PUI89 policy:
- Commercial use must be explicitly permitted and evidenced for the intended use. Research-only, non-commercial, personal-use or unclear terms are rejected.
- No China-origin or unclear-origin models, tools, datasets, cloud services, hardware or suppliers.
- Prefer free, local/offline, auditable tools. No paid API, subscription, cloud GPU, purchase, download or installation without explicit approval.
- A model is not approved because it is free, open-source, open-weight or popular.
- Keep a model register with states such as DISCOVERED, PROVENANCE_REVIEW, LICENCE_REVIEW, APPROVED_FOR_DEFINED_USE, BENCHMARKED, PRODUCT_CANDIDATE, REJECTED and SUSPENDED.
- Record the exact revision and scope of every decision. Re-review on licence, model, dataset or dependency changes.

## 4. Product engineering baselines

### P01 — Coconut Harvest AI

**Mission:** AI-assisted orchard observation and harvesting decision support. The mechanical concept is a crane/arm-style harvesting system; tree climbing is excluded.

**Perception and AI task catalogue**
- Image/video quality, blur, exposure, occlusion and viewpoint assessment.
- Coconut tree, crown, bunch and individual-fruit detection.
- Four maturity classes: **Young Green, Mature Green, Yellow and Brown**. Do not infer maturity from colour alone; use expert-reviewed visual criteria and, where available, agronomic ground truth.
- Fruit counting, bunch association, visible-fruit counting and tracking across genuine video.
- Bunch/fruit segmentation, overlap and occlusion handling.
- Tree/crown/bunch spatial context; distance and height estimation only with a defined calibrated measurement method.
- Uncertainty, out-of-distribution detection, abstention and human confirmation.
- Harvest-readiness explanation and supervised task proposal; no autonomous cutting claim.

**Real-world data and geometry**
- Prioritise genuine orchard photographs/video showing whole trees, crowns, bunches and fruit at varied viewpoints, distances, lighting and weather.
- Explicitly capture tall trees and coconuts high in the canopy. Target documented tree/canopy-height coverage up to 0–30 m where safely obtainable; an initial 0–20 m height subset is acceptable if measured and clearly reported. Record camera-to-target distance as a separate field rather than treating it as tree height. These are dataset-coverage targets, not validated robot reach or operating limits.
- Record tree height, camera-to-target distance, lens/FOV, viewpoint, date, orchard/site, scale reference and measurement method. Do not label metric height from visual impression.
- Preserve natural orchard conditions, including grass/weeds, realistic 5–7 m tree spacing where representative, and varied backgrounds. Avoid synthetic-only evidence for final claims.
- Use four-class expert annotation, inter-annotator agreement, adjudication, group/site/tree-aware train/validation/test splits and leakage checks.

**Hardware and mechanical work packages**
- RGB camera/lens/lighting and protected mounting; optional calibrated depth or LiDAR only if justified.
- Edge compute and local storage; calibration target and measurement tools.
- Crane/arm structure, reach and payload analysis, end-effector/gripper or cutting tool design, joint/actuator selection, brakes/holding, cable routing and guarded pinch/cut zones.
- Weather/dust protection, power/thermal budget, emergency stop and exclusion-zone controls.
- No component, reach, payload or supplier is selected until measured requirements and origin evidence are approved.

**First demonstrator and acceptance evidence**
- Reproducible four-class benchmark with per-class precision, recall, F1, confusion matrix, macro-F1, calibration and abstention results.
- Separate tree/site test split; report distance/height bands and failure cases.
- Human-reviewed count and bunch-association metrics.
- Measured geometry error against a documented reference if metric distance/height is claimed.
- Crane/arm simulation and hazard review before any physical motion; supervised bench test only after an approved safety plan.

### P02 — PUI89 Sentinel — All-Terrain Inspection Robot Dog

**Mission:** Human-supervised quadruped inspection and environmental evidence capture. Narcotics, X-ray and forensic screening are excluded.

**Perception and AI task catalogue**
- Terrain/ground segmentation, traversability and slope/step/edge awareness.
- Obstacle, person, vehicle, animal and infrastructure-object detection.
- 3D geometry, point-cloud mapping, localisation and pose estimation.
- Visual/thermal anomaly and equipment-condition observation where lawful sensors and ground truth exist.
- Event detection, temporal tracking, change detection and inspection-route coverage.
- Sensor health, occlusion, stale-data and localisation-confidence monitoring.
- Multimodal evidence fusion and concise human-reviewed inspection reports.
- Mission progress and route proposals; no unsupervised hazardous-area operation.

**Hardware and robotics work packages**
- Quadruped frame, joints/actuators, motor drives, foot/contact sensing and mechanical stops.
- RGB, depth, 360-degree LiDAR, thermal, IMU and optional GNSS/environmental sensors only where selected and available.
- Compute, battery/BMS, communications, emergency stop, watchdog and protective enclosure.
- Centre-of-mass, payload, torque, thermal, runtime, ingress and fall-recovery budgets.
- ROS 2, state estimation, mapping and navigation are software candidates; integration is not implied.

**First demonstrator and acceptance evidence**
- Named supervised inspection route and operating envelope.
- Terrain-class metrics, obstacle detection/recall, localisation error, map consistency and coverage.
- Stability, stopping distance, slope/step limits and recovery tests on a controlled course.
- Sensor dropout, communication loss, low battery, thermal and emergency-stop fault injection.
- Human operator authority and physical safety controls demonstrated independently of AI.

### P03 — PUI89 AI HOME — Indoor Assistance Robot

**Mission:** Privacy-preserving indoor awareness and bounded assistance, initially focused on condominium common areas such as lobbies and corridors. It is not an enforcement, face-identification or certified alarm system.

**Perception and AI task catalogue**
- Indoor scene and room/corridor understanding.
- Person, pet, door, lift/elevator, furniture, cart and obstacle detection where relevant.
- Free-space, near-field obstacle, doorway and corridor-width estimation.
- Human-aware motion context and congestion/blocked-route awareness without identifying individuals.
- Fall-like event or unusual event cues only as uncertain alerts requiring human verification; do not claim medical diagnosis.
- Temperature/humidity or other environmental monitoring only when a real sensor is specified and installed.
- Temporal event summaries, sensor-health monitoring and local alerts.
- Privacy masking/data minimisation, no face recognition, no identity profiling and no remote camera activation.

**Hardware and robotics work packages**
- Compact four-wheel chassis; proposed complete-system mass target 4–6 kg, maximum 10 kg.
- RGB/depth sensing only as justified; optional environmental sensors after exact interface selection.
- Compute, MCU, battery/BMS, bump/contact sensing, local display/alerts, manual override and emergency stop.
- Wheel/drive design, braking/holding, charging, acoustic/thermal design and protective enclosure.
- Local-first operation; no cloud dependency assumed.

**First demonstrator and acceptance evidence**
- Privacy-reviewed, non-identifying indoor dataset or controlled scenario set.
- Per-class precision/recall, obstacle detection distance by object size, false-alert rate and sensor-loss handling.
- Corridor/doorway clearance and stopping tests in simulation before supervised physical tests.
- Manual override, safe hold, local alert and privacy controls verified.
- Clearly separate software tests from installed-sensor or mobile-robot validation.

### P04 — PUI89 AI NOMAD — Compact Four-Wheel Mobile Assistant

**Mission:** Discreet premium upright suitcase-style four-wheel outdoor/mobile assistant with four integrated wheels and a retractable telescopic handle. It is not a quadruped, bodyguard, conventional carry-on luggage or an assumed autonomous-following robot.

**Perception and AI task catalogue**
- Ground/terrain and surface classification: smooth floor, pavement, rough ground, ramps, transitions and wet surfaces where safely represented.
- Obstacle/person/vehicle detection, tracking and near-field spatial awareness.
- Free-space, slope, curb/step and traversability estimation.
- Wheel slip, wheel jam, tilt and motion anomaly detection when corresponding sensors exist.
- Localisation and route-context proposals; user-directed assistance rather than unsupervised public autonomy.
- Weather/environmental context only from verified sensor or authorised data.
- Confidence-aware warning, safe-stop proposal and human override.

**Hardware and mechanical work packages**
- Four-wheel chassis and drive architecture, wheels/tyres, motor/gearbox/driver and braking/holding.
- Retractable telescopic handle, grip/height adjustment, load path, fatigue and pinch-point protection.
- Proposed target mass approximately 7 kg, maximum 10 kg; treat as design targets until measured.
- Payload/stability envelope, centre of gravity, curb/ramp handling and stopping distance.
- RGB/depth/IMU/odometry and compute only after coverage, power and cost studies.
- Deep Navy with restrained Electric Cyan visual language; safety indicators must remain clear.

**First demonstrator and acceptance evidence**
- Mass, dimensions, handle strength/fatigue, static/dynamic stability and payload tests.
- Surface-specific traction, slip, braking, stopping distance and slope/ramp tests.
- Obstacle detection by size, range and lighting; route/terrain classification metrics.
- Water/dust exposure tests only against a defined configuration and protocol.
- Supervised operating envelope and manual recovery procedure.

### P05 — PUI89 AI Global SUV

**Mission:** Five-seat global SUV concept with driver-facing, advisory-only intelligence. Driver retains steering, throttle and braking authority.

**Research preferences—not validated vehicle specifications:** RWD-first with AWD capability; Full HEV rather than PHEV; 700 mm target wading depth. Vehicle platform, architecture and compliance remain open engineering decisions.

**Perception and AI task catalogue**
- Surround-scene understanding and object detection for vehicles, pedestrians, cyclists, motorcycles, animals, roadworks and obstacles.
- Lane/road-edge, road-surface, free-space and road-geometry perception.
- Temporal tracking, object motion and hazard prediction.
- Flood/water-on-road awareness and water-depth estimation only with defensible ground truth; warnings must communicate uncertainty and must not imply safe wading.
- Weather, visibility, glare, night and adverse-condition awareness.
- Sensor health, occlusion, calibration drift and disagreement detection.
- Driver-facing risk explanation and warning prioritisation; no autonomous steering, throttle or braking.

**Hardware and vehicle work packages**
- Vehicle platform and HEV/AWD integration led by qualified automotive specialists.
- Camera/radar/LiDAR/ultrasonic/IMU/GNSS candidates subject to coverage and safety analysis.
- Automotive-grade compute, power conditioning, thermal/environmental protection and secure vehicle-network gateway.
- Driver HMI, alert timing, distraction analysis, diagnostics and cybersecurity.
- Water-ingress, high-voltage, crashworthiness, EMC and regulatory work packages must be reviewed by qualified parties.

**First demonstrator and acceptance evidence**
- Offline replay and controlled simulation using rights-cleared road data.
- Per-class AP/precision/recall, tracking metrics, hazard lead time, false alerts per distance/time and calibration.
- Flood-depth error only against measured ground truth and defined water/road conditions.
- Sensor-fault, night/glare/rain and domain-shift tests.
- HMI comprehension and driver-distraction evaluation.
- No vehicle control connection or public-road test without explicit approval and qualified safety/regulatory review.

### P06 — PUI89 AI Step-Through Scooter

**Mission:** Rider-first step-through scooter with mild-hybrid direction: petrol engine as primary propulsion with electric assist, subject to feasibility and regulatory engineering. It is not an electric-only scooter concept.

**Perception and AI task catalogue**
- Forward/rear/side road-user and obstacle detection where sensors provide coverage.
- Road-surface and hazard classification: potholes, debris, gravel, standing water, flood conditions and work zones.
- Lane/road-edge and free-space context where technically supportable.
- Rain/visibility and water-on-road awareness; depth estimates require measured reference and uncertainty.
- Temporal tracking and short-horizon hazard prediction.
- Vehicle condition/diagnostic monitoring only from defined, validated signals.
- Rider-facing alerts designed to minimise distraction; no autonomous steering, throttle or braking.

**Hardware and vehicle work packages**
- Step-through ergonomics, skirt-compatible ingress/egress, rider reach, seating and stability.
- Petrol powertrain plus electric-assist architecture, energy storage, motor/inverter, BMS and thermal/fire protection; final architecture TBD.
- Braking, tyres, suspension, lighting, frame, water sealing and serviceability.
- Camera/radar/other sensors, compute, MCU and rider HMI only after packaging and distraction review.
- Remote-market repairability, parts availability, low maintenance and fuel/service realities must be part of requirements.

**First demonstrator and acceptance evidence**
- Rider ergonomics and human-factors review before powered prototype work.
- Road-hazard benchmark with per-class metrics, false-alert rate and alert latency.
- Flood/water estimation error only against measured ground truth and stated conditions.
- Rider distraction/comprehension, vibration, rain/water ingress and thermal tests.
- Powertrain safety, braking and homologation plan reviewed by qualified specialists.
- AI remains advisory-only.

## 5. Hardware, materials and supply-chain baseline

For every proposed or selected component, record:
- Subsystem and function; manufacturer; exact part number and revision.
- Country of manufacture and origin evidence (not inferred from brand headquarters or reseller).
- Supplier and source; quote/list-price type; date; currency; unit quantity; shipping/tax/duty assumptions; lead time and MOQ.
- Datasheet, interface, voltage/current, power/thermal limits, mass/dimensions, environmental rating and lifecycle status.
- Software/firmware dependencies, licence/security posture and maintenance.
- Compatibility, qualification tests, alternatives, risks and reviewer.

Unknowns remain **TBD**. Do not invent prices, manufacturers, origin, part numbers or supplier commitments. Do not double-count chips already included in purchased modules. A BOM is not procurement approval.

Detailed cost worksheet: [Prototype BOM & Cost Framework](PROTOTYPE_BOM_AND_COST_FRAMEWORK.md).

## 6. Verification, validation and quantitative scorecards

Every product shall have a versioned Verification & Validation Plan (VVP) linked to requirement IDs. Define test conditions and acceptance thresholds before running the final evaluation.

### 6.1 AI and perception metrics

Choose metrics that fit the task; do not report a single accuracy number as proof of capability.

- Classification: per-class precision, recall, F1, macro-F1, confusion matrix, calibration and class support.
- Detection: AP at stated IoU thresholds, per-class precision/recall, small/occluded-object performance and false positives.
- Segmentation: class-wise IoU/Dice, boundary quality and failure review.
- Tracking: IDF1/HOTA or suitable metrics, identity switches and track fragmentation.
- Depth/geometry: MAE/RMSE, percentile error, bias and uncertainty against measured ground truth.
- Temporal/event tasks: event precision/recall, false alerts per hour/km, detection delay and event-level confidence.
- Fusion: performance under missing, delayed, contradictory and degraded modalities; ablation against single-sensor baselines.
- Calibration/uncertainty: reliability diagrams, ECE or suitable calibration metrics, risk-coverage and abstention quality.
- Edge performance: p50/p95/p99 latency, throughput, peak RAM/VRAM, storage, power, temperature and deadline misses on exact hardware.

### 6.2 Dataset and statistical integrity

- Document source, creator, exact URL/identifier, acquisition date, licence evidence, permitted use, privacy/consent and redistribution constraints per asset or clearly defined asset group.
- Do not download, import, upload or redistribute assets until rights and user approval gates pass.
- Use subject/site/tree/route/vehicle/session-aware splits to prevent leakage.
- Keep a locked test set; tune only on train/validation data.
- Report sample counts, class imbalance, confidence intervals, repeated runs, effect sizes where appropriate, baselines, ablations and negative results.
- Preserve failed runs, exclusions, protocol changes and deviations.

### 6.3 Physical test sequence

Requirements review → hazard analysis → simulation/digital scenario → bench/component test → subsystem integration → controlled supervised test → field validation → independent review. Skip no safety gate. Simulation cannot establish physical performance.

## 7. Safety, privacy, cybersecurity and human authority

- AI perception and foundation models provide estimates or proposals; independent safety systems retain authority over hazardous motion and energy.
- Provide product-appropriate emergency stop, manual override, watchdog, interlock, protective stop and recovery. The safe response must be hazard-specific.
- Analyse foreseeable misuse, sensor faults, stale data, network loss, power loss, thermal events, battery faults, environmental exposure and human interaction.
- Apply least privilege, secure boot/update where applicable, signed artefacts, vulnerability tracking, dependency review, logging and recovery planning.
- Minimise data collection and retention; local-first processing; no face identification or enforcement in AI HOME; no remote camera activation.
- Human approval is required for procurement, external data transfer, downloads/installations, physical testing, consequential actions, public claims, deployment, merge and release.

## 8. Manufacturer and prototype readiness package

A product is not manufacturer-ready until the applicable package is complete and reviewed:
1. Product Requirements Specification (PRS) and intended-use statement.
2. System architecture and interface-control documents.
3. Mechanical CAD/drawings, materials, tolerances and assembly process.
4. Electrical schematics, wiring, power/thermal budgets and protection.
5. Software architecture, model/data/dependency manifests and reproducible test reports.
6. Hazard analysis, safety requirements and residual-risk register.
7. Verified BOM with exact part, origin evidence and dated quotations.
8. DFM/DFA, quality inspection, traceability and acceptance plan.
9. Verification/validation results and known limitations.
10. Repairability, diagnostics, spare parts, update and end-of-life plan.
11. Destination-market standards/regulatory applicability matrix and independent test plan.

Standards are candidates until applicability is assessed by qualified specialists. Naming ISO/IEC or automotive standards does not establish compliance or certification.

## 9. Portfolio milestones and decision gates

| Gate | Deliverable | Exit evidence |
|---|---|---|
| G0 — Scope freeze | Product identity, user, mission, operating envelope and exclusions | Owner-reviewed product scope |
| G1 — Requirements | PRS, requirement IDs, measurable acceptance criteria | Traceable requirement baseline |
| G2 — Risk and architecture | Hazard/privacy/cyber analysis, system architecture, interfaces | Reviewed safety and architecture package |
| G3 — Data and model rights | Asset/model register, provenance and licence decisions | Rights-approved exact revisions and data splits |
| G4 — Software proof | Reproducible baseline, tests, metrics and failures | Test reports with limitations |
| G5 — Simulation | Scenario suite, edge cases, fault injection | Versioned simulation evidence |
| G6 — Hardware readiness | Verified BOM, compatibility, origin, cost and safety review | Owner-approved configuration; no automatic purchase |
| G7 — Bench/integration | Controlled component and subsystem tests | Recorded results and passed safety gates |
| G8 — Field validation | Supervised test protocol and independent review | Context-specific validation evidence |
| G9 — Release decision | Service, compliance, security, quality and support package | Explicit owner release approval |

No gate is passed by completing documentation alone. No milestone authorises spending, purchasing, installation, deployment or merging without separate approval.

## 10. Source-of-truth documents

This master baseline is a navigation and alignment layer. Detailed requirements and records remain in their specialised documents:

- [Six-Product Engineering Governance](PUI89_SIX_PRODUCT_ENGINEERING_GOVERNANCE_V1.0.md)
- [Canonical Product Register](CANONICAL_PRODUCT_REGISTER.md)
- [Prototype BOM & Cost Framework](PROTOTYPE_BOM_AND_COST_FRAMEWORK.md)
- [Six-Project Technology Baseline & Model Map](q1-publication/TECHNOLOGY_BASELINE_AND_MODEL_MAP.md)
- [360-Degree Perception Validation Protocol](q1-publication/360_DEGREE_PERCEPTION_VALIDATION_PROTOCOL.md)
- [Global Real-World Image & Dataset Protocol](q1-publication/GLOBAL_IMAGE_DATA_AND_TRAIN_TEST_PROTOCOL.md)
- [Shared AI Core Integration](q1-publication/SHARED_AI_CORE_INTEGRATION.md)
- [Research Experiment Record Template](q1-publication/EXPERIMENT_RECORD_TEMPLATE.md)
- [Research programme and Q1 publication workflow](q1-publication/README.md)

## 11. Change control and review checklist

Any change to product identity, mission, operating envelope, safety boundary, model/data rights, hardware origin, performance target or acceptance criterion must be versioned and reviewed. Keep English and Thai versions aligned. Preserve history; do not silently overwrite prior evidence.

- [ ] Exactly six active products are represented.
- [ ] Shared AI Core and research infrastructure are not counted as products.
- [ ] Retired Extreme Flood Rescue AI and Sentinel screening scope remain excluded.
- [ ] Every proposed AI task has a product-specific use case and measurable test.
- [ ] Tall/high coconut imagery and measured 0–30 m / initial 0–20 m coverage are explicitly addressed.
- [ ] Hardware and supplier fields remain TBD until verified.
- [ ] Commercial-use, non-China-origin and no-paid-resource gates are explicit.
- [ ] Simulation, software tests and physical validation are kept separate.
- [ ] No unsupported prototype, accuracy, safety, certification or manufacturing claims are made.
- [ ] Owner review is obtained before merge or any consequential action.

---

**PUI89 — Independent AI & Robotics Initiative**  
**Build the Core. Prove the Products. Scale Globally.**
