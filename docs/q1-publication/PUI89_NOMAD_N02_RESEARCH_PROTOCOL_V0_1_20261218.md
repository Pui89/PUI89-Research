# PUI89 AI NOMAD N02 — Research Protocol v0.1 (2026-12-18)

**Status:** PROPOSED RESEARCH PROTOCOL — NOT IMPLEMENTED OR EXPERIMENTALLY VERIFIED  
**Canonical topic:** N02 — Privacy-Preserving Context-Aware Travel Environment Perception  
**Product:** AI NOMAD  
**Parent scope decision:** `PUI89_NOMAD_N02_FIRST_PAPER_SCOPE_BOUNDARY_20261218.md`  
**Decision:** Protocol may guide bounded implementation after the novelty and feasibility gates pass. It does not establish novelty, Q1 suitability, or product safety.

## 1. Research objective

Investigate whether sensor-validity-conditioned, wearer-relative, sector-level environmental risk assessment can make better-supported hazard decisions when camera observations are physically unavailable, sensor coverage is partial, or multiple sensing channels experience correlated degradation.

The study is about the validity of environmental evidence and risk decisions, not person identification, criminal-intent inference, emergency communications, or a guarantee of personal safety.

### Proposed research question

> Can sensor-validity-conditioned, sector-level environmental risk assessment maintain reliable wearer-relative hazard estimates under physical camera privacy mode, partial sensor coverage, and correlated sensor degradation?

This is a working question. It must be revised or rejected if the full-text prior-art audit finds a direct equivalent or if the proposed evaluation cannot isolate a defensible contribution.

### Hypotheses to test

- **H1:** Explicit per-sector sensor validity and coverage inputs reduce unsupported hazard decisions relative to naïve fusion under controlled sensor degradation.
- **H2:** A three-way decision that distinguishes `HAZARD_SUPPORTED`, `NO_HAZARD_SUPPORTED`, and `UNKNOWN` reduces false-safe decisions in unobserved or invalid sectors, with a measurable abstention cost.
- **H3:** Under physical camera-off conditions, non-camera modalities support decisions only in sectors and scenarios where their independently measured coverage and observability are sufficient; unsupported sectors remain `UNKNOWN`.

No hypothesis is accepted until tested against pre-registered baselines and scenarios.

## 2. Scope and exclusions

### In scope

- Wearer-relative spatial representation and direction-specific sector outputs.
- Sensor health, coverage, calibration status, timestamp freshness, and cross-sensor consistency.
- Multimodal evidence fusion with explicit evidence sufficiency.
- Physical camera-off simulation and, later, verified hardware cutoff testing.
- Partial observability, occlusion, missing modalities, isolated faults, and common-cause/correlated degradation.
- Deterministic synthetic ground truth, baseline comparisons, ablations, uncertainty and abstention evaluation.

### Out of scope for the first paper

- LoRa/LoRaWAN, cellular, satellite, radio hardware, gateway provisioning, emergency beacon protocols, and SOS delivery.
- Police, military, rescue, dispatch, or public-safety agency integration.
- Face recognition, identity tracking, person re-identification, emotion inference, or criminal-intent prediction.
- Claims of certified safety, guaranteed 360-degree coverage, theft prevention, or validated real-world protection.
- Ballistic protection, deployable shields, wheel-lock control, and mechanical product validation.

The separate SOS product requirements remain active; this paper boundary does not cancel them.

## 3. Operational definitions

- **Sector:** A fixed angular region in the wearer-relative horizontal plane. Start with four cardinal sectors for a minimal prototype; evaluate eight 45-degree sectors only if the simulator and sensor model support them. Sector count is an experimental parameter, not a coverage claim.
- **Hazard:** A scenario-defined physical condition that violates a predeclared geometric or kinematic safety criterion. It is not a label for a person's intent or identity.
- **Sensor validity:** A structured assessment of whether a sensor observation is usable for a specific sector and time, based on health, calibration, coverage, timestamp age, and consistency checks.
- **Evidence sufficiency:** Whether valid observations cover the required variables and time interval for the defined decision. It must be determined by explicit rules or a separately evaluated model, not by raw model confidence alone.
- **UNKNOWN:** The system abstains because required evidence is missing, invalid, stale, conflicting, or insufficient. UNKNOWN is not equivalent to no hazard.
- **Physical camera-off:** Camera sensing is unavailable because the physical power cutoff is engaged. A software flag alone is not evidence of physical disconnection.

## 4. Proposed method

### 4.1 Inputs

Each observation should carry, where applicable:

- `device_id` or pseudonymous sensor identifier (no personal identity);
- `sensor_type` and `sensor_instance`;
- monotonic capture timestamp and synchronization status;
- coordinate frame and calibration version;
- measurement value and unit;
- health state: `HEALTHY`, `DEGRADED`, `FAILED`, or `UNKNOWN`;
- coverage/visibility state for each sector;
- observation age and validity interval;
- quality flags and provenance identifier.

Raw camera data should remain local by default and should not be retained or transmitted unless a separate, explicit privacy policy authorizes it. The first synthetic study can use geometric observations and sensor metadata without storing identifiable imagery.

### 4.2 Processing stages

1. **Time alignment:** Align observations to a common evaluation time. Preserve original timestamps and record synchronization error; do not silently interpolate across invalid gaps.
2. **Coordinate normalization:** Transform measurements into a documented wearer-relative frame using known simulator poses and calibration parameters.
3. **Per-sensor validity:** Evaluate health, calibration, timestamp freshness, saturation/stuck values, coverage, and known failure flags.
4. **Per-sector evidence construction:** Associate each usable observation with sectors and observable variables. Do not infer coverage from a sensor's mere presence.
5. **Evidence sufficiency:** Determine whether the available valid evidence supports a hazard or no-hazard decision for each sector.
6. **Risk inference:** Estimate hazard state and relevant geometric/kinematic quantities only where the evidence gate permits.
7. **Abstention:** Return `UNKNOWN` for unsupported sectors and record machine-readable reason codes.
8. **Owner-facing output:** Convert validated outputs to a risk indicator only after risk calibration. The five-level LED is a product interface, not the research contribution.

### 4.3 Output schema (proposed)

Each sector-time output should contain:

- `sector_id`;
- `decision`: `HAZARD_SUPPORTED`, `NO_HAZARD_SUPPORTED`, or `UNKNOWN`;
- `risk_estimate` and `risk_scale_version`, nullable when unsupported;
- `evidence_sufficiency`;
- `valid_sensor_set` and `invalid_sensor_set`;
- `coverage_state`;
- `observation_age_ms`;
- `reason_codes` (for example `CAMERA_OFF`, `NO_COVERAGE`, `STALE_INPUT`, `SENSOR_FAILED`, `CALIBRATION_INVALID`, `CROSS_SENSOR_CONFLICT`, `INSUFFICIENT_MODALITIES`);
- `method_version`, `scenario_id`, and `random_seed`.

Missing values must remain explicitly missing; do not replace them with zero-risk values.

### 4.4 Decision policy

The method must keep hazard state separate from sensor-health state. A sensor failure is not itself a hazard, and absence of a hazard observation is not evidence of safety.

The evidence gate must be auditable and versioned. Its thresholds must be selected using training/validation scenarios only, then frozen before held-out evaluation. Do not tune thresholds on the test set.

## 5. Synthetic ground truth and data policy

### Permitted ground-truth sources

- simulator scene geometry and object poses;
- deterministic relative-position and relative-velocity calculations;
- physics engine state and contact/collision events;
- known sensor field-of-view, occlusion, range, and simulated fault state;
- deterministic scenario metadata and seeded perturbations.

### Prohibited label sources

- human annotation or manual correction;
- pseudo-labels from any AI model;
- treating a model prediction or confidence score as ground truth;
- copying third-party benchmark labels without source-level rights and provenance review.

### Required separation

Maintain separate identifiers and reporting for:
- `SYNTHETIC_GT`: simulator-derived truth;
- `PHYSICAL_MEASURED_GT`: later, independently measured physical evidence, if collected.

Do not pool these into one headline metric. A simulator result is not physical validation.

### Data rights and provenance

Before importing external assets or datasets, verify file-level provenance, commercial-use and AI-training rights, privacy conditions, source URL, acquisition date, license version, and SHA-256. No Kaggle or paid resources. A model or dataset license does not automatically clear third-party content rights. No dataset is approved or acquired by this protocol.

## 6. Scenario design

Build deterministic scenario families with fixed manifests and reproducible seeds:

- **S00 Baseline:** normal operation, complete supported coverage.
- **S01 Camera privacy:** physical camera channel unavailable; non-camera channels remain as specified.
- **S02 Partial coverage:** one or more sectors are outside all active sensor fields of view.
- **S03 Occlusion:** known geometry blocks one or more observations.
- **S04 Single-sensor faults:** dropout, stale timestamps, stuck values, saturation, noise, calibration offset, or communication loss.
- **S05 Cross-sensor conflict:** simultaneously valid-looking channels produce inconsistent observations.
- **S06 Correlated/common-cause faults:** multiple channels degrade due to a shared cause, such as shared power, mounting displacement, environmental obstruction, or synchronization failure.
- **S07 Dynamic hazard:** moving objects with deterministic trajectories and relative-motion ground truth.
- **S08 Boundary cases:** objects near sector boundaries, range limits, decision thresholds, and time-to-contact limits.
- **S09 Recovery:** sensors recover after a fault; measure whether the system returns to supported decisions without stale state.

Fault magnitude, duration, correlation structure, object motion, and scene complexity must be parameterized and recorded. Use held-out combinations of fault causes and scene layouts to test generalization.

## 7. Baselines and ablations

### Baselines

1. **B1 Modality-specific:** best available single-modality baseline for each scenario.
2. **B2 Naïve late fusion:** combine modality outputs without explicit sensor-validity conditioning.
3. **B3 Confidence-weighted fusion:** weight outputs by model-reported confidence; document calibration.
4. **B4 Validity-gated fusion:** exclude invalid observations using sensor-health and coverage rules, without the proposed sector-level evidence policy.
5. **P Proposed method:** sector-level validity-conditioned fusion with explicit evidence sufficiency and UNKNOWN abstention.

Ensure each baseline receives the same input information that it is entitled to use. Do not give the proposed method simulator ground truth at inference time.

### Ablations

- remove sensor-health inputs;
- remove sector-level coverage;
- remove timestamp freshness;
- remove cross-sensor consistency checks;
- remove common-cause fault indicators;
- replace three-way output with binary output;
- replace sector-level decisions with one global pooled decision;
- disable camera modality while preserving other valid modalities.

Document which ablations are technically meaningful for each scenario.

## 8. Evaluation metrics

Report per-scenario and per-sector results, with confidence intervals where appropriate.

- Hazard precision, recall, and F1 on decisions with supported ground truth.
- False-safe rate: hazardous sector reported as `NO_HAZARD_SUPPORTED`.
- Unsupported-assertion rate: a non-UNKNOWN decision made when the predeclared evidence-sufficiency oracle says evidence is insufficient.
- UNKNOWN/abstention rate.
- Selective risk versus retained decision coverage.
- Sector localization/bearing error where geometric estimation is evaluated.
- Risk calibration (for example Brier score and expected calibration error) only on outputs for which a calibrated probabilistic interpretation is defined.
- Detection latency and end-to-end processing latency.
- Recovery time after sensor restoration.
- Resource use (CPU, memory, and energy estimates or measurements); distinguish measured from simulated values.

Define every metric mathematically in the experiment implementation before running the final evaluation. Report denominators and excluded/UNKNOWN cases; do not inflate accuracy by silently dropping difficult cases.

## 9. Experimental protocol and statistics

- Split by scene layout, trajectory family, and fault configuration, not by randomly splitting adjacent frames from the same episode.
- Keep a locked test set with unseen combinations of scenes and correlated fault causes.
- Fix and publish scenario manifests, software versions, simulator version, configuration, and random seeds.
- Use multiple independent seeds and report mean, dispersion, and confidence intervals.
- Compare paired methods on identical scenarios. Select statistical tests based on metric distribution and experimental design; report effect sizes and uncertainty, not only p-values.
- Perform ablations and sensitivity analyses on fault severity, sensor count, sector count, and evidence thresholds.
- Predefine stopping rules and exclude no failed runs without a documented reason.
- Record runtime failures, invalid simulations, and missing outputs as part of the evidence.

No sample size, effect size, performance threshold, or Q1 result is asserted before a pilot variance estimate and power/precision justification exist.

## 10. Reproducibility artifacts

The implementation stage should produce:

- scenario specification and schema version;
- deterministic generator source and seeded manifests;
- ground-truth generation rules and unit tests;
- sensor-fault injection configuration;
- baseline and proposed-method configuration;
- split manifests;
- evaluation code and metric definitions;
- run logs, environment manifest, model/checkpoint hashes where applicable;
- machine-readable result tables and plots;
- limitations and known simulator-to-reality gaps.

Artifacts must be sufficient for an independent rerun without relying on undocumented manual steps.

## 11. Novelty and prior-art gate

**Current decision: HOLD — novelty not established.**

Before approving algorithm implementation for a Q1 claim, complete a focused full-text audit covering at least these neighboring areas:

- privacy-preserving wearable/mobile environmental perception;
- direction- or sector-conditioned hazard/risk estimation;
- sensor-validity-aware and degradation-aware multimodal fusion;
- common-cause and correlated sensor failure handling;
- evidence sufficiency, selective prediction, and abstention;
- camera-off / camera-free sensing and partial-coverage evaluation;
- backpack, luggage, pedestrian, and wearer-relative sensing systems.

For every closest work, extract the exact problem, inputs, output semantics, sensor validity representation, fault model, ground truth, datasets, baselines, metrics, camera-off conditions, and limitations. Build a claim-to-prior-art matrix. A combination of known components is not novelty by itself.

Only proceed to a novelty decision when the claimed distinction is supported by primary full text and the proposed experiments can falsify it. If a direct equivalent exists, narrow or reject the question; do not rename the same contribution.

## 12. Stage gates

| Gate | PASS requirement | Current status |
|---|---|---|
| G0 Scope | Conforms to canonical N02 and first-paper boundary | DOCUMENTED |
| G1 Novelty | Defensible distinction from closest primary work | HOLD |
| G2 Rights/data | File-level rights, provenance, privacy, hashes verified | NOT STARTED |
| G3 Protocol | Finalized schemas, scenarios, splits, metrics, seeds | PROPOSED |
| G4 Implementation | Reproducible generator, baselines, proposed method | NOT IMPLEMENTED |
| G5 Tests | Unit, integration, and deterministic-GT tests pass | NOT TESTED |
| G6 Experiments | Locked evaluation, ablations, statistics complete | NOT RUN |
| G7 Validation | Independent rerun and limitations audit | NOT VALIDATED |
| G8 Manuscript | Claims traceable to evidence and suitable journal selected | NOT STARTED |

Do not skip a gate or label a later stage complete because an earlier document exists.

## 13. Immediate implementation order after G1 review

1. Freeze the data schema and coordinate-frame convention.
2. Implement a minimal deterministic 2D scene generator with four sectors.
3. Implement geometry-derived sector coverage, relative bearing, relative velocity, and hazard truth.
4. Implement missing-data, stale-data, dropout, and correlated-fault injectors.
5. Unit-test the ground-truth oracle independently of all AI models.
6. Implement B1–B4 baselines before the proposed method.
7. Implement the proposed evidence gate and three-way decision.
8. Run pilot experiments only after the test split and metrics are locked.

This order minimizes premature model selection and prevents an unverified AI model from becoming its own ground truth.

## 14. Current evidence statement

- Research protocol: **DOCUMENTED / PROPOSED**.
- Canonical N02 title: **UNCHANGED**.
- Novelty: **HOLD / NOT ESTABLISHED**.
- Dataset rights and acquisition: **NOT APPROVED / NOT ACQUIRED**.
- Simulator, algorithm, baselines, and metrics implementation: **NOT IMPLEMENTED**.
- Training and experiments: **NOT RUN**.
- Physical prototype, hardware camera cutoff, 360-degree coverage, and field tests: **NOT IMPLEMENTED / NOT TESTED / NOT VALIDATED**.
- Q1 readiness: **NOT READY**.
- No GitHub Actions, deployment, merge, purchase, or physical build is authorized by this document.
