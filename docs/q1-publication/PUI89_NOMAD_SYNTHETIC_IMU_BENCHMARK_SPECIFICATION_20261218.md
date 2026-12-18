# PUI89 NOMAD Synthetic IMU Benchmark Specification — 2026-12-18

## 1. Purpose and evidence boundary

This specification defines a reproducible, zero-cost synthetic benchmark for privacy-preserving luggage handling-event reconstruction from non-identifying inertial and optional device-state signals.

It is a protocol/design artifact only. It does not claim that a simulator or signal generator has been implemented or executed. No dataset has been generated, downloaded, or approved; no model has been installed, trained, or tested. This document does not establish research novelty.

The benchmark tests whether models can infer observable handling events across held-out luggage contexts and sensor configurations, and abstain when the signal does not support a reliable conclusion.

## 2. Research question (working hypothesis, not approved novelty)

Can compact time-series models reconstruct luggage handling events across unseen contexts and sensor placements from inertial/device-state signals, while controlling false severe-event alerts and explicitly abstaining when the event is unobservable?

Do not frame the contribution as merely applying a new foundation model to IMU data. Prior work already covers courier IMU event recognition, parcel rough-handling detection, and open-set IMU activity recognition. A novelty claim requires full-text comparison and a demonstrably distinct evaluation or method.

## 3. Scope and exclusions

### In scope
- Luggage-mounted accelerometer and gyroscope signals.
- Optional wheel-rotation, load/pressure, and latch/open-close state channels.
- Synthetic event generation with deterministic event-state ground truth.
- Context, orientation, sampling, sensor-fault, and signal-quality shifts.
- Event classification, temporal localization, uncertainty, and abstention.

### Out of scope
- Face, identity, voice, or passenger recognition.
- Camera/video input in the primary benchmark.
- Claims about theft intent or identifying a perpetrator.
- Human-activity inference beyond the physical luggage signal.
- Physical-world safety claims from simulation-only evidence.
- Human annotation, pseudo-labels, or model-generated ground truth.

## 4. Observable event ontology

Use event labels only when they are physically represented in the simulator/signal generator. Include a separate UNKNOWN / INSUFFICIENT_EVIDENCE output for the model; it is not a forced ground-truth class for every generated segment.

| ID | Event | Deterministic state definition | Important ambiguity |
|---|---|---|---|
| E00 | STATIONARY | Linear and angular motion remain within configured rest bounds for a minimum duration | Low-amplitude vibration may be indistinguishable from rest |
| E01 | CARRY | Luggage is transported while supported/held; motion follows a configured carried trajectory profile | Must not infer who carries it |
| E02 | ROLL | Wheels rotate while luggage translates with ground contact | Rough ground can resemble impact |
| E03 | LIFT | Support/load state transitions from supported to unsupported/raised, followed by a lift trajectory | Without load/contact channel, lift may be unobservable |
| E04 | SET_DOWN | Raised/unsupported state transitions to supported rest/contact with bounded impact | Soft placement may have little inertial signature |
| E05 | TILT | Orientation changes beyond a defined angle/rate threshold without a full lift event | Tilt and carry orientation changes can overlap |
| E06 | IMPACT | A bounded impulse/jerk event is applied to the luggage body | Impact source/intent is not inferred |
| E07 | DRAG | Translation occurs without wheel rotation, with a configured contact/friction signature | Surface and mounting variation can mask it |
| E08 | STAIRS | Repeated step-like vertical/angular excitation with a configured trajectory | May overlap carry/roll; context is latent unless encoded physically |
| E09 | CONVEYOR_TRANSFER | Support/velocity regime transitions to or from a moving belt profile | Can resemble rolling or stationary vibration |
| E10 | TRUNK_LOAD_UNLOAD | Luggage passes through a constrained load/unload trajectory and contact sequence | No vehicle/person identity inference |
| E11 | COMPOUND_EVENT | Two or more events overlap in a defined sequence (e.g., lift then impact) | Must preserve event boundaries and ordering |

The generator must support an explicit NO_EVENT/background state for windows without an event. Model abstention (UNKNOWN) is a prediction action, not a label to be silently mixed with physical event classes.

## 5. Sensor schema and units

All generated channels must carry units, coordinate-frame definitions, sampling rate, timestamps, and calibration metadata.

| Channel | Symbol | Unit | Required? | Notes |
|---|---|---|---|---|
| Accelerometer | ax, ay, az | m/s² | Yes | Specific-force convention must be declared consistently |
| Gyroscope | gx, gy, gz | rad/s | Yes | Sensor-frame angular velocity |
| Wheel encoder | omega_w | rad/s or ticks/s | Optional | Only for wheeled configurations |
| Load/contact | F or load_state | N or categorical | Optional | Use deterministic support/load state |
| Latch state | latch | categorical | Optional | Open/closed/unknown; no identity data |

The benchmark must define whether gravity is included in acceleration, the sensor-to-body transform, axis handedness, timestamp origin, and sign conventions. Do not combine incompatible IMU conventions.

## 6. Deterministic signal-generation model

The generator must be a deterministic, parameterized pipeline:

1. Sample an episode configuration from a versioned scenario manifest.
2. Create a ground-truth event timeline with start/end times, event IDs, event parameters, and context.
3. Generate a continuous luggage-body trajectory: position, velocity, acceleration, orientation, and angular velocity.
4. Apply the sensor mounting transform and configured calibration parameters.
5. Derive ideal accelerometer and gyroscope signals from the trajectory using a documented rigid-body convention.
6. Apply sensor sampling, quantization, bias, scale, noise, clipping, dropouts, and clock effects.
7. Optionally generate wheel, load/contact, and latch channels from simulator state.
8. Write model inputs and evaluator-only ground truth to physically separate files.
9. Hash each output and record generator version, configuration, seed, and provenance.

The physical relationship for an ideal accelerometer must be documented explicitly. Under a specific-force convention, the sensor measures the body-frame projection of translational acceleration minus gravity, plus rotational lever-arm terms when the sensor is not at the body origin. Fix the exact equation and frame convention before implementation.

For a gyroscope, generate body-frame angular velocity transformed into the sensor frame, then apply bias, scale, noise, quantization, and faults.

No model prediction, pseudo-label, or human judgment may be used to construct ground truth.

## 7. Controlled variation factors

Use a factorial or carefully balanced design; do not vary every factor randomly without recording its value.

### Context
- Carry, smooth rolling, rough rolling, stairs, conveyor transfer, trunk load/unload, stationary storage.
- Context labels are evaluator metadata, not automatically model inputs.

### Mounting and device
- Sensor location on luggage body.
- Sensor orientation and rotation relative to body.
- Luggage mass/inertia profile and wheel configuration.
- Sampling rates and timestamp jitter.
- Calibration bias and scale.

### Environmental/mechanical perturbations
- Surface roughness and vibration.
- Incline and step geometry.
- Contact compliance and damping.
- Controlled impacts and impulse duration.
- Motion speed and trajectory variation.

### Sensor faults
- Constant bias and slowly varying bias.
- Scale-factor error.
- Axis misalignment.
- Saturation/clipping.
- Random and burst missing samples.
- Packet delay and timestamp jitter.
- Channel dropout.
- Asynchronous channel clocks.
- Quantization and increased noise.

Fault parameters must be generated independently from event labels so the model cannot exploit accidental shortcuts.

## 8. Ground truth and leakage prevention

Create three separate artifacts per episode:

1. model_input: only sensor channels available to the model, with no event labels, simulator state, future trajectory, context ID, fault ID, or privileged variables.
2. evaluator_ground_truth: event classes and boundaries, physical state, context, sensor configuration, fault type/severity, and seed.
3. provenance_manifest: generator version, schema version, parameters, units, seed, hashes, and creation timestamp.

The evaluator-only state must never be joined into model features. Use a separate process or access boundary for scoring if feasible.

Ground truth is deterministic because it is generated from the known event state and sensor simulation parameters. It is not a claim that synthetic traces fully represent real luggage.

## 9. Dataset split protocol

Split by complete episode and scenario configuration, never by overlapping windows from the same episode.

Recommended initial split:
- Train: 60% of episode seeds/configurations.
- Validation: 20%.
- Test: 20%.

In addition, reserve explicit out-of-distribution test suites:
- Held-out contexts (e.g., train carry/rolling/lift; test stairs/conveyor/trunk).
- Held-out sensor mounting positions/orientations.
- Held-out sampling rates.
- Held-out compound events.
- Held-out fault combinations and severities.
- Held-out luggage mass/inertia and surface parameters.

Do not tune on final OOD test suites. Record all split IDs and hashes before model training.

## 10. Baseline and model comparison

### Stage A — transparent low-compute baselines
- Rule/threshold detector using peaks, jerk, orientation rate, and wheel/load state.
- Isolation Forest on fixed-window signal statistics.
- XGBoost or Random Forest on deterministic time/frequency features.

### Stage B — compact temporal models
- 1D CNN.
- GRU or LSTM (choose one initially to limit compute).

### Stage C — pretrained time-series encoders
- TSPulse tiny.
- HART compact.
- MOMENT-small.
- LIMU-BERT-X only after exact checkpoint license, data provenance, and reproducibility checks.

HALO is a literature comparator until the authors provide a reproducible public checkpoint and code under terms acceptable to PUI89. Tartan IMU is optional and only relevant if its output/task can be mapped to the benchmark without changing the research question.

Use frozen encoders plus linear probes first. Do not fine-tune all models by default. Compare parameter count, checkpoint size, CPU latency, peak RAM, throughput, and accuracy at a fixed compute budget.

## 11. Evaluation metrics

Report all metrics by event class, context, sensor placement, sampling rate, and fault condition.

- Event-level macro-F1 and balanced accuracy.
- Per-class precision and recall.
- Event boundary onset/offset error (milliseconds and normalized duration).
- Confusion matrix, especially E03/E04/E06/E07/E09.
- Cross-context generalization score and worst-context performance.
- False severe-impact alerts per episode/hour and missed severe impacts.
- Calibration: Brier score and ECE where sample size and binning support interpretation.
- Abstention coverage and selective risk; compare at matched coverage.
- UNKNOWN precision/recall for deliberately unobservable or insufficient-signal cases.
- CPU latency, peak memory, model size, and reproducibility across seeds.

Do not use accuracy alone. Do not claim calibrated uncertainty without a defined calibration split and method.

## 12. Observability and ambiguity tests

Construct paired episodes whose sensor traces are intentionally similar but whose underlying event states differ. These test whether an event is identifiable from available channels.

Examples:
- Soft set-down vs stationary placement with little impulse.
- Lift vs tilt when no load/contact channel is present.
- Rolling on a rough surface vs being carried with periodic motion.
- Impact vs a short external vibration burst.
- Conveyor transfer vs rolling with similar wheel speed.
- Drag vs wheel failure when wheel encoder is unavailable.

For each pair, define whether the event is:
- OBSERVABLE: available channels contain sufficient distinguishing evidence under declared assumptions.
- CONDITIONALLY_OBSERVABLE: distinguishable only when a named optional sensor or context condition is available.
- UNOBSERVABLE: physically distinct states produce indistinguishable available observations within the declared noise/tolerance envelope.

For unobservable cases, the correct behavior is abstention or a coarser event grouping, not forced fine-grained classification. Observability labels come from known simulator equations and paired-signal tolerance rules, not model confidence.

## 13. Reproducibility and zero-cost execution

- Use local CPU-first scripts and free notebook resources only if available; no paid APIs, paid cloud, paid GPU, or purchased datasets.
- Pin Python/package versions and exact model revisions.
- Record hardware/runtime environment; do not assume a free GPU is available.
- Start with a tiny smoke-test episode set and profile memory/time before scaling.
- Store seeds, configs, split manifests, code revision, hashes, and metric outputs.
- No Kaggle.
- Do not enable GitHub Actions or other paid/billable automation without explicit approval.
- Stop if a model requires paid hosted inference, inaccessible gated weights, prohibited dependencies, or excessive resources.

## 14. Acceptance gates before implementation

| Gate | Required evidence | Current status |
|---|---|---|
| G0 Scope and ontology | Event definitions and exclusions reviewed | DOCUMENTED; REVIEW REQUIRED |
| G1 Signal physics | Equations, coordinate frames, units, and conventions fixed | NOT IMPLEMENTED |
| G2 Generator | Deterministic generator with tests and versioned configs | NOT IMPLEMENTED |
| G3 GT isolation | Separate model input and evaluator-only files; leakage tests | NOT IMPLEMENTED |
| G4 Split integrity | Episode/configuration split manifests and leakage audit | NOT IMPLEMENTED |
| G5 Rights | Exact checkpoint/code/dependency licenses and provenance | NOT COMPLETE |
| G6 Runtime | CPU/memory profiling on a small approved sample | NOT RUN |
| G7 Benchmark | Frozen protocol, baselines, metrics, and reproducible outputs | NOT RUN |
| G8 External validity | Independent physical data or clearly bounded simulation-only claims | NOT AVAILABLE |

## 15. Current status and next action

- Specification: DOCUMENTED.
- Generator code: NOT IMPLEMENTED.
- Synthetic dataset: NOT GENERATED.
- Rights approval: NOT COMPLETE.
- Model downloads/installation: NOT DONE.
- Training/experiments: NOT DONE.
- Validation: NOT DONE.
- Novelty: NO PASS.

Next action: review and freeze the ontology, sensor conventions, and observability pairs; then implement a deterministic CPU-only signal generator with unit tests. Only after G1–G4 pass should any model checkpoint be downloaded or benchmarked.
