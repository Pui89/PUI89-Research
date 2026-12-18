# PUI89 AI NOMAD N02 — Synthetic Benchmark Preparation Plan v0.1 (2026-12-18)

**Canonical topic:** N02 — Privacy-Preserving Context-Aware Travel Environment Perception  
**Status:** DOCUMENTED / PROPOSED EXPERIMENT PLAN  
**Implementation:** NOT IMPLEMENTED  
**Novelty:** HOLD — NO NOVEL CONTRIBUTION ESTABLISHED  
**Execution:** Zero-cost, local/offline-first; no paid API, hosted inference, paid cloud/GPU or purchases.

## 1. Purpose and boundary

Prepare a reproducible synthetic benchmark to evaluate direction-specific spatial observability when a wearable travel device's physical camera privacy shutter is engaged. The benchmark must distinguish spatial coverage, sensor health, hazard perception and decision sufficiency. Do not collapse these into one confidence score.

This plan does not establish physical 360-degree coverage, product readiness, emergency response capability or Q1 novelty. No simulator, dataset, model, training, experiment or test is implemented or run by this document.

Research question for investigation, not a novelty claim:

> How accurately can a wearable travel device quantify direction-specific residual spatial observability when a physical camera privacy shutter is engaged, using independently characterized non-camera sensing channels?

## 2. Coordinate frame and sectors

- Define the device/wearer reference origin, axes, orientation convention and units.
- Start with four cardinal sectors: front, rear, left and right.
- Specify non-overlapping sector boundaries and deterministic handling of boundary objects.
- Expand to eight sectors only if sensor geometry and experimental need justify it.
- Store every object's pose, dimensions, class, velocity and timestamp.
- Keep world-to-wearer transformations explicit and testable.

## 3. Sensor and privacy-state models

For each sensor, specify field of view, range, update rate, latency, mounting pose, occlusion and failure states.

Candidate channels:
- Camera: field of view, optical shutter state, hardware power state and frame availability.
- Proximity/ranging: beam geometry, effective range and blind zones.
- IMU: device motion/orientation only; it is not direct evidence that an external object was detected.
- Optional depth/ranging sensor: include only with a defined field of view and range model.
- Microphone: exclude from the minimum benchmark until privacy, consent and physical microphone-cutoff requirements are specified.

Model shutter CLOSED separately from camera hardware power CUT. A closed opaque shutter must yield no valid camera scene observations. A powered-off camera must yield no camera frames or camera-derived features. Never infer visual coverage while the camera is unavailable.

## 4. Deterministic geometry ground truth

At each time step and sector, derive ground truth from simulator geometry and sensor configuration:
- which sensors geometrically cover the sector;
- line of sight, field-of-view, occlusion and effective range;
- camera shutter and hardware power state;
- whether the remaining non-camera channels can observe the specific spatial property being claimed.

Permitted ground truth sources: simulator geometry/state, physics, direct simulated sensor measurements and deterministic metadata. Prohibit human annotation, manual label correction, pseudo-labels and AI predictions as ground truth.

Coverage state:
- OBSERVABLE: required observation opportunity is provided by defined, functioning sensor geometry.
- PARTIALLY_OBSERVABLE: only a specified portion or subset is covered.
- NOT_OBSERVABLE: no eligible sensor covers the relevant region.
- UNKNOWN: sensor state, geometry or evidence is insufficient.

OBSERVABLE does not mean hazard-free or safe.

## 5. Scenario matrix

Generate fixed-seed, versioned scenarios:
1. Healthy sensors with camera available.
2. Physical shutter closed while camera power remains on.
3. Camera hardware power cut.
4. Partial camera field of view and mounting blind zones.
5. Single non-camera sensor missing or degraded.
6. Sensor range reduction or field-of-view obstruction.
7. Timestamp delay, jitter and dropped samples.
8. Cross-sensor disagreement against known simulator truth.
9. Correlated faults: shared power loss, shared clock error, mount displacement or common environmental obstruction.
10. Dynamic objects entering, crossing and leaving sector boundaries.
11. Static objects and sector-boundary edge cases.
12. Recovery after sensor restoration or privacy-state change.
13. Uncertain sensor-health state.
14. No-hazard scenes with deliberately incomplete coverage to test false-safe assertions.

Each scenario must store generator version, configuration, seed, sensor parameters, ground-truth output and artifact hash.

## 6. Output contract

Each sector/time-step record should contain:
- timestamp and wearer-relative sector;
- observability state;
- contributing sensor IDs and sensor-health states;
- hazard decision: HAZARD_SUPPORTED, NO_HAZARD_SUPPORTED or UNKNOWN;
- deterministic evidence/provenance references;
- model/configuration revision;
- abstention reason when applicable.

Never output NO_HAZARD_SUPPORTED merely because a detector returned no object. It requires adequate validated observability and functioning relevant sensors. Otherwise return UNKNOWN.

The five-level product light indicator is downstream UI only. It is not ground truth and must never convert UNKNOWN into green/low risk.

## 7. Baselines and ablations

Compare independently:
- geometry-only observability oracle (reference upper bound, not a deployable learned model);
- modality-specific detector/classifier where applicable;
- naive late fusion;
- confidence-weighted fusion;
- sensor-validity-gated fusion;
- a proposed method only after its exact algorithm is specified and prior-art review supports it.

Ablate sensor-health input, explicit coverage representation, timestamp checks, cross-sensor consistency, common-cause indicators, binary versus three-way output, global versus sector output, and camera-available versus shutter-closed versus hardware-power-cut states.

Do not describe a proposed method as novel before primary-paper comparison is complete.

## 8. Metrics

**Coverage:** sector observability precision/recall/F1; coverage-boundary error with units; blind-sector detection recall; false-observability claim rate; partial-coverage estimation error.

**Hazard decisions:** precision/recall/F1 where applicable; false-safe assertion rate; unsupported hazard assertion rate; sector-bearing error; breakdown by distance, angular position, occlusion and motion.

**Abstention/reliability:** UNKNOWN rate; selective risk versus coverage; error among non-abstained outputs; calibration metrics only when probabilities and calibration protocol are valid; recovery time after sensor restoration.

**Resources/reproducibility:** CPU latency, peak memory on a declared machine, checkpoint size, throughput, missed-deadline rate, repeatability across fixed seeds and independent runs, exact environment and dependency manifest.

Report denominators, scenario breakdowns and confidence intervals where appropriate. Never silently discard UNKNOWN cases or failed runs.

## 9. Synthetic data and splits

- Use simulator geometry, physics, object states and deterministic metadata as the only synthetic ground-truth sources.
- Keep synthetic ground truth separate from future physical measured ground truth.
- Split by scene layout, object configuration and scenario seed; do not split adjacent frames from one trajectory across train and test.
- Reserve held-out combinations of sensor faults and geometry for stress testing.
- Record generator version, configuration, seed, schema version and SHA-256 for every artifact.
- Never use model predictions as ground truth.
- Report synthetic-only results as synthetic benchmark results, not real-world performance.

## 10. Model and rights policy

The model shortlist is not an approved ensemble. Compare models independently only after exact artifact review: immutable revision, code/weight license, upstream lineage, disclosed training-data rights, PUI89 origin/control restrictions, security review and SHA-256 verification.

A permissive checkpoint license alone is insufficient. Do not make an artifact with unresolved commercial training-data rights a commercial product dependency. Begin with deterministic geometry logic and lightweight CPU-feasible baselines; do not download every candidate or require audio/large video-language models for the minimum benchmark.

## 11. Stage gates

| Gate | Pass condition | Current status |
|---|---|---|
| G0 Specification | Coordinate frame, sensor models, output schema and scenarios reviewed | DOCUMENTED / PROPOSED |
| G1 Novelty | Defensible distinction established by primary-paper comparison | HOLD |
| G2 Simulator | Deterministic simulator and geometry GT implemented and independently checked | NOT IMPLEMENTED |
| G3 Dataset | Synthetic data generated, hashed, split and schema-validated | NOT GENERATED |
| G4 Model rights | Exact artifact and upstream data rights approved | HOLD |
| G5 Runtime | Local/offline CPU smoke tests and resource measurements | NOT RUN |
| G6 Benchmark | Baselines, ablations, metrics and statistics completed | NOT RUN |
| G7 Validation | Independent reproduction and separate physical evaluation | NOT STARTED |

## 12. Immediate implementation sequence

1. Freeze coordinate frame and four-sector convention.
2. Implement a minimal deterministic 2D geometry generator before learned models.
3. Unit-test sector assignment, field of view, occlusion, range and camera-off behavior against hand-computable cases. These tests are not yet run.
4. Generate a small fixed-seed scenario set and validate schema, determinism and hashes.
5. Inspect geometry/coverage records; do not infer correctness from model output.
6. Add one CPU-feasible perception baseline only after rights and security gates pass.
7. Benchmark independently and publish failures and UNKNOWN cases.

**Conclusion:** This is a preparation specification only. No simulator, dataset, code, model execution, benchmark, training, test or validation is claimed complete.
