# PUI89 Natural Rubber × AI & Robotics Integration
**Portfolio:** Six products × twelve research slots  
**Status:** DOCUMENTED / PROPOSED ENGINEERING REQUIREMENTS — NOT IMPLEMENTED OR VALIDATED  
**Date:** 19 December 2026

## 1. Purpose and boundaries

This programme integrates natural rubber (NR), natural-rubber latex and NR-based composites as candidate engineering materials across the six existing PUI89 products. It does not create a seventh product, replace any canonical research topic, establish novelty, or claim a Q1 result.

Natural rubber is treated as a physical material/interface. AI remains responsible for the existing product research tasks. Material properties must be measured; they must not be inferred from material names or assumed formulations.

**Portfolio rules**
- Preserve all canonical product identities and research-topic titles.
- No human annotation, manual label correction or AI pseudo-labels as ground truth.
- Synthetic labels may come only from simulator state, geometry, physics, deterministic rules and traceable metadata. Physical ground truth must be independently measured and kept separate.
- Use `UNKNOWN` when evidence is missing, unobservable, uncalibrated or contradictory.
- No paid APIs, paid cloud/GPU, purchases or Kaggle dependency.
- Real media may be discovered worldwide subject to asset-level commercial-use, AI-training, privacy and provenance review. Non-media hardware, models/weights, software, cloud and infrastructure must pass PUI89 origin/control restrictions.
- No product safety, fire resistance, waterproofing, durability, impact rating or certification claim without the applicable tests.

## 2. Six-product integration map

| Product | Candidate natural-rubber application | Existing research integration |
|---|---|---|
| Coconut Harvest AI | Compliant fruit-contact pads, replaceable gripper sleeves, vibration-isolated camera/boom mounts | C01 appearance evidence remains visual; C02 3D target localisation may use measured contact geometry as a separate constraint |
| PUI89 Sentinel | Replaceable foot pads, compliant contact inserts, sensor/electronics isolation | S01 terrain traversability; S02 terrain-induced vibration vs robot anomaly |
| AI HOME | Low-noise wheel tread, vibration-isolated sensor mounts, protective feet/enclosures | H01 identity-free occupancy; H02 sensor-fault-aware home hazard evidence |
| AI NOMAD | Layered outer NR protection + softer natural-latex cushioning, isolated sensor mounts | N01 luggage handling-event reconstruction; N02 status must follow canonical registry authority (see §3) |
| PUI89 AI Global SUV | Candidate vibration-isolating mounts, seals and contact components; tyre material is a separate qualified automotive workstream | V01 adverse road/water perception; V02 asynchronous multimodal risk with abstention |
| AI Step-Through Scooter | Candidate tyre/contact compound, vibration-isolating mounts, weather-protective seals | M01 rider-view floodwater depth; M02 two-wheel stability anomaly under sensor faults |

All listed applications are research candidates. None is a selected supplier formulation, final design, approved bill of materials or validated product capability.

## 3. Twelve-slot registry handling

The latest available topic-level evidence identifies eleven active topic titles. The 12th slot, NOMAD N02, has conflicting repository documentation: the 19 December evidence report marks it retired, while the current main README describes a restored candidate. This integration branch does not resolve that governance conflict, invent a title, or silently reactivate it.

| Slot | Product | Topic title / identity | Natural-rubber relationship | Status |
|---|---|---|---|---|
| C01 | Coconut | Coconut appearance-group classification | Contact-pad material must not alter visual-label ontology | Active scope; supporting |
| C02 | Coconut | Occlusion-aware 3D coconut localisation | Contact geometry may be an independently measured constraint | Active scope; indirect |
| S01 | Sentinel | Terrain traversability with uncertainty | Foot-pad stiffness, tread and contact mechanics are terrain covariates | Active scope; direct |
| S02 | Sentinel | Terrain-induced vibration vs robot anomaly | NR damping and ageing affect vibration signatures | Active scope; direct |
| H01 | HOME | Identity-free occupancy | Wheel/mount vibration is an engineering nuisance variable, not an occupancy label | Active scope; supporting |
| H02 | HOME | Sensor-fault-aware home hazard evidence | Isolation, loosening and ageing can produce sensor faults | Active scope; direct |
| N01 | NOMAD | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | Layered cushioning changes transmitted IMU/contact signals and must be modelled | Active scope; direct |
| N02 | NOMAD | Do not assign a title in this document | If reinstated by the canonical registry, assess material-motion effects only after scope confirmation | Registry conflict / HOLD |
| V01 | SUV | Adverse road/water perception | Tyre/contact and mount vibration are context, not a substitute for perception evidence | Active scope; supporting |
| V02 | SUV | Asynchronous multimodal risk with abstention | Rubber-isolated mounts may introduce delay, attenuation or sensor disagreement | Active scope; direct |
| M01 | Scooter | Rider-view floodwater depth | Tyre and seal properties are vehicle context; not water-depth ground truth | Active scope; supporting |
| M02 | Scooter | Two-wheel stability anomaly under sensor faults | Tyre compliance and mount degradation can affect IMU and stability signals | Active scope; direct |

**Registry gate:** Before N02-specific implementation or publication, reconcile the canonical registry file and the conflicting README/report state. Do not use retired or obsolete topic names as current titles.

## 4. Shared material characterization programme

Create a versioned material record for each candidate specimen. Minimum fields:

- Supplier/source, country of origin, batch/lot, natural-rubber or latex identity, additives/fillers and full composition where disclosed.
- Formulation and process history, cure/cross-link conditions, specimen geometry and conditioning.
- Density, thickness, hardness and dimensional tolerance.
- Stress–strain response, compression set, recovery and hysteresis.
- Dynamic mechanical response: storage/loss modulus or equivalent measured frequency/temperature response.
- Vibration transmissibility and damping across declared frequencies and mounting/preload conditions.
- Impact response using a documented fixture, input pulse/energy and sensor calibration.
- Thermal response and heat build-up under cyclic loading.
- Fatigue/degradation under declared cycle count, amplitude, temperature and humidity.
- Water, oil, UV, ozone, abrasion and ageing resistance only where relevant to the intended product environment.
- Raw data, calibration certificates, test method/version, operator/lab, uncertainty, exclusions and SHA-256.

Do not infer fire performance, smoke/toxicity, electrical insulation, ingress protection, biocompatibility or automotive qualification from a generic rubber datasheet. Require the applicable composition- and product-specific evidence.

## 5. Common experimental design

### Stage A — desk screening
1. Review literature and patents claim-by-claim for each proposed contribution.
2. Verify composition disclosure, technical datasheets, commercial rights and supply provenance.
3. Screen material compatibility, ageing, heat build-up, flammability requirements, outgassing/odour, water/oil exposure and serviceability.
4. Reject or hold candidates with unknown composition, untraceable origin or missing critical safety data.

### Stage B — controlled specimen tests
- Compare at least a non-rubber reference, a single-layer NR candidate and a multilayer candidate where applicable.
- Use matched geometry, mass, preload, fixture and conditioning.
- Randomize test order; repeat specimens and cycles; report sample counts and uncertainty.
- Keep specimen/batch groups separate between development and locked evaluation where feasible.
- Record raw instrument outputs and calibration; do not hand-label waveforms.

### Stage C — physics and synthetic data
- Model constitutive behaviour only from measured parameters or clearly declared literature assumptions.
- Generate synthetic sensor traces from explicit dynamics, geometry and contact models.
- Derive labels from simulator state and deterministic equations.
- Keep synthetic and physical records in separate partitions and report the simulation-to-physical gap.
- Use counterfactuals: vary stiffness, damping, thickness, preload, payload, temperature, ageing, impact direction and sensor faults independently.

### Stage D — AI and validation
- Begin with physical equations, deterministic thresholds and classical ML baselines.
- Add temporal/fusion models only where justified by the topic.
- Calibrate uncertainty on validation data; test abstention on locked test data.
- Split by specimen batch, material formulation, test session, scene/episode or route—not adjacent frames.
- Report subgroup performance, failure cases, confidence intervals, coverage and unknown counts.
- Never use model predictions as ground truth.

## 6. Product-specific experiment plans

### Coconut Harvest AI — C01/C02
**Material questions:** Does a compliant NR contact pad reduce measured fruit-surface contact pressure or impact compared with a rigid reference? Does pad deformation change camera pose or 3D localization error?

**Measurements:** contact force/pressure where instrumented, fruit surrogate deformation, pad compression/recovery, camera/boom vibration, target localization error and repeatability.

**AI boundary:** C01 remains appearance-only. Rubber colour, wear or deformation must not become appearance-stage labels. C02 uses calibrated geometry and measured camera transforms; contact is auxiliary evidence only.

**Safety:** Begin with instrumented inert surrogates, not harvesting fruit or live trees. No cutting or harvesting actuation is authorized by this document.

### Sentinel — S01/S02
**Material questions:** How do foot-pad geometry, hardness, stiffness, tread and ageing affect contact, slip and vibration across terrain types?

**Measurements:** contact state, slip ratio with a declared convention, foot force, body acceleration, vibration spectra, terrain geometry, pad temperature and wear.

**AI boundary:** S01 traversability is robot/gait/configuration-specific. S02 separates terrain-induced vibration from mechanical anomaly while conditioning on the installed pad and its measured state.

**Safety:** Simulator first; then isolated instrumented foot/leg rigs. No unsupervised quadruped field testing.

### AI HOME — H01/H02
**Material questions:** Can wheel tread and sensor isolation reduce nuisance vibration without degrading obstacle/occupancy sensing or delaying hazard evidence?

**Measurements:** wheel vibration, camera/LiDAR/IMU mount response, sensor timestamp integrity, drift, loosening and environmental exposure.

**AI boundary:** H01 remains identity-free; no face or persistent identity inference. H02 must detect stale, disconnected, shifted or vibration-corrupted sensors and return UNKNOWN when evidence is insufficient.

**Safety/privacy:** No resident surveillance data is required for initial synthetic/bench studies. Certified home alarms remain independent.

### AI NOMAD — N01 and N02 governance gate
**Material questions for N01:** How do payload, centre of gravity, orientation, impact direction and multilayer NR/latex cushioning change the measured sensor signatures of luggage handling events?

**Architecture candidate:** firmer outer natural-rubber protection layer + softer natural-latex cushioning layer + mechanically isolated electronics tray. This is a design candidate, not a validated formulation.

**Measurements:** input and transmitted acceleration, angular velocity, contact/impact force where measured, enclosure deformation, payload mass/centre of gravity, temperature, sensor saturation, event timing and recovery.

**AI boundary:** N01 reconstructs event sequences; it must not equate a damped signal with absence of an impact. Include transfer-function/material-state covariates and sensor-fault/abstention tests. Existing patent-overlap review remains a separate novelty gate.

**N02:** no implementation or claim until canonical topic status is reconciled.

### AI Global SUV — V01/V02
**Material questions:** Do rubber-isolated sensor mounts introduce frequency-dependent attenuation, phase delay, asynchronous observations or calibration drift under road vibration and temperature?

**Measurements:** mount transmissibility, phase/time delay, camera/LiDAR/IMU extrinsic stability, timestamp jitter, temperature, vibration and sensor disagreement.

**AI boundary:** V01 road/water perception retains its existing perception scope. V02 must expose stale/asynchronous/faulty evidence and abstain when cross-sensor evidence is inadequate. Rubber is not a road/water label or a substitute for depth/visual ground truth.

**Safety:** Bench/vehicle-in-loop research only until qualified automotive engineering review. No steering, throttle or braking authority.

### AI Step-Through Scooter — M01/M02
**Material questions:** How do tyre/contact compliance and vibration-mount properties influence rider-view sensor quality and two-wheel stability telemetry under wet/rough-road conditions?

**Measurements:** tyre/contact condition, wheel speed, IMU, vibration transmissibility, mount integrity, temperature, water-ingress evidence and independently measured road/water geometry.

**AI boundary:** M01 water depth requires calibrated road/water geometry; tyre properties cannot supply depth ground truth. M02 must distinguish physical stability changes from sensor mounting faults and use UNKNOWN/abstention when fault attribution is ambiguous.

**Safety:** No dangerous flood riding, public-road experiments or vehicle-control actuation. Use simulation and controlled off-vehicle/bench fixtures first.

## 7. Cross-product AI feature and metric register

| Feature | Primary metrics |
|---|---|
| Impact attenuation | transmitted peak acceleration, impulse/energy ratio where measurable, repeatability |
| Vibration isolation | transmissibility vs frequency, phase delay, resonance, coherence |
| Compression/recovery | compression set, recovery time, hysteresis, permanent deformation |
| Fatigue/ageing | property drift vs cycles/conditioning, crack/wear observations under defined protocol |
| Sensor integrity | bias/drift, timestamp jitter, dropout, saturation, calibration change |
| AI event/perception | task-specific macro-F1/PR-AUC or MAE/RMSE; report per condition |
| Uncertainty | calibration error, interval coverage, risk–coverage, abstention and UNKNOWN counts |
| Generalization | leave-one-batch/formulation/session/terrain/route-out evaluation |
| Resource profile | CPU latency, memory and energy only on named, measured hardware |

Do not combine these into one universal rubber intelligence score. Pre-register task-specific acceptance criteria and compare against a suitable non-rubber or baseline configuration.

## 8. Publication and novelty gates

Potential independent contributions must be demonstrated, not assumed:
- Material-state-conditioned vibration/event reconstruction for N01.
- Joint impact attenuation and sensor-fidelity optimization for protective assemblies.
- Terrain- and pad-state-conditioned contact/vibration inference for Sentinel.
- Sensor-mount degradation/fault attribution for H02/V02/M02.
- Measured material-property-aware robotic contact or slip estimation.

For each proposed paper: conduct a claim-level literature/patent map; define closest prior art; isolate the new technical claim; run controlled baselines and ablations; quantify uncertainty; independently reproduce the result; disclose limitations. Combining NR + sensors + AI alone is not novelty.

Q1 is a target, not a guarantee. Confirm journal quartile in the applicable year/category. A paper is not submission-ready until the research is actually executed and evidence is complete.

## 9. Resource and execution policy

Use free local Python tooling, open standards and synthetic modelling where appropriate. Do not download or train on third-party assets until exact rights, privacy, provenance, hash and PUI89 technology-origin gates pass. Do not acquire material or hardware without explicit budget approval. This documentation change does not authorize purchases, data downloads, training, CI runs, deployments or hardware tests.

## 10. Evidence status

| Deliverable | Status |
|---|---|
| Six-product mapping | DOCUMENTED |
| Eleven active-topic material mapping | DOCUMENTED / PROPOSED |
| N02 slot | REGISTRY CONFLICT / HOLD |
| Material formulation selection | NOT YET VERIFIED |
| Material specimens acquired | NOT YET VERIFIED |
| Mechanical/vibration/impact tests | NOT YET RUN |
| Synthetic material-sensor simulator | NOT YET IMPLEMENTED |
| Topic-specific AI integration | NOT YET IMPLEMENTED |
| Model training and benchmarks | NOT YET RUN |
| Physical product validation | NOT YET RUN |
| Novelty / patent clearance | NOT YET VERIFIED |
| Q1 submission readiness | NOT YET VERIFIED |

**Release rule:** No row may advance without dated evidence, raw artifacts, commands/protocols, hashes, reviewer and explicit pass criteria.
