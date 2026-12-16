# PUI89 Shared AI Core — Unified 11-Stage Research & Engineering Methodology

**Document status:** DOCUMENTED / PARTIALLY IMPLEMENTED (Stages 01–03 prototype only)  
**Implementation status:** Stages 01–03 prototype implemented; Stages 04–11 NOT YET IMPLEMENTED  
**Scope:** Six products × twelve research topics  
**Branch:** `research/shared-ai-core-11-stage-20261216`

> This specification defines a reusable research and engineering workflow. It does not claim that datasets have been acquired, models trained, hardware deployed, or physical systems validated.

## 1. Purpose and architecture

PUI89 Shared AI Core is common research infrastructure for the six PUI89 products. It is not a seventh product. Each research topic retains its own research question, data rights review, dataset, ground-truth definition, model configuration, metrics, experiments and validation evidence.

The core provides reusable contracts and tools for:
- synthetic data and deterministic ground-truth generation;
- data provenance, rights and quality validation;
- model registry, training and optional adaptation;
- multimodal and temporal processing where justified;
- uncertainty and out-of-distribution (OOD) assessment;
- edge inference and independent safety control;
- reproducible evaluation and evidence records.

## 2. Unified 11-stage workflow

### Stage 01 — Synthetic Data Generation
Generate images, video, 3D scenes, geometry, trajectories and sensor signals using documented procedural generators, simulators and physics models. Record generator version, configuration, random seed, coordinate frame, units, simulator version and source assets. Synthetic samples must be distinguishable from physical observations.

### Stage 02 — Automatic Ground-Truth Generation
Generate labels only from traceable deterministic sources: scene geometry, calibrated measurements, simulator states, physics, sensor states, metadata and explicitly versioned deterministic rules. Human annotation and pseudo-labels are prohibited under the current PUI89 research policy. Model predictions must never be treated as ground truth. Unsupported or ambiguous targets must be `UNKNOWN` / abstained, not guessed. Preserve synthetic GT and physical GT as separate evidence classes.

### Stage 03 — Data Validation
Validate schema, file integrity, SHA-256, provenance, rights, privacy, label validity, coordinate frames, units, timestamps, sensor calibration, duplicate content, missing values, class distribution and train/validation/test leakage. Rights approval is file-level and must explicitly cover commercial use and AI training. Quarantine unreviewed data; do not train on HOLD or REJECT assets.


### Stage 01–03 prototype implementation record

A standard-library-only prototype now exists at `tools/shared_ai_core/synthetic_vertical_slice.py`.

Implemented capabilities:
- Stage 01: seeded procedural scene sequence; PPM RGB frames, PGM depth maps, JSON 3D scene/simulator states, CSV geometry-sampled LiDAR-like points and JSONL idealized IMU signals.
- Stage 02: JSONL labels derived directly from scene geometry and projection rules; records explicitly state `human_annotation: false` and `pseudo_label: false`.
- Stage 03: manifest SHA-256 and byte-size verification, safe relative-path checks, modality presence, timestamp ordering and label-to-scene geometry consistency checks.
- Five standard-library unit tests cover generation, reproducibility, tamper detection, pseudo-label policy and no-overwrite behavior.

Run from repository root:

```bash
python -m tools.shared_ai_core.synthetic_vertical_slice generate --out ./artifacts/pui89_synth_demo --frames 5 --seed 89
python -m tools.shared_ai_core.synthetic_vertical_slice validate --dataset ./artifacts/pui89_synth_demo
python -m unittest tools.shared_ai_core.test_synthetic_vertical_slice -v
```

Prototype limitations: orthographic toy scene; no photorealism; LiDAR-like points and IMU are idealized deterministic data, not calibrated sensor simulation; frames are not encoded as MP4; no physical validity, sim-to-real transfer, model training or training authorization is claimed. A validation PASS is an internal consistency/integrity check against the manifest, not a signed authenticity proof or external rights approval.

### Stage 04 — AI Model Training
Define a task-specific baseline before selecting a more complex model. Record model and weight provenance, exact version/hash, license, allowed use, training configuration, seed, environment, hardware, runtime, dataset split and logs. Use only models whose origin/control and usage rights pass PUI89 policy. Training is complete only when an actual run, checkpoint and logs exist.

### Stage 05 — LoRA / Fine-tuning
Optional, not mandatory. Apply only when the base model supports the method, rights permit adaptation, a baseline exists, and available compute is sufficient. Record adapter configuration (including rank/alpha/target modules where applicable), trainable parameter count, checkpoint hash, training cost/runtime and comparison against the unadapted baseline. Do not fine-tune merely to claim LoRA usage.

### Stage 06 — Multimodal Sensor Fusion
Fuse only modalities required by the research question, such as RGB, video, depth, LiDAR, IMU, joint/force sensors, audio or vehicle telemetry. Before fusion, validate timestamps, calibration, coordinate transforms, units, synchronization, missing-sensor behavior and uncertainty. Establish single-modality baselines before multimodal claims. Sensor fusion is conditional by topic, not mandatory for every model.

### Stage 07 — Temporal AI
For sequence tasks, define sampling rate, time window, sequence boundaries, temporal labels, synchronization and event definitions. Prevent leakage across adjacent frames, repeated scenes, routes, subjects or sessions. Compare temporal models against appropriate frame-wise or non-temporal baselines. Temporal AI is conditional on the research question.

### Stage 08 — Uncertainty & OOD Detection
Measure predictive uncertainty and detect inputs outside the validated training distribution. Evaluate calibration, risk–coverage, abstention, OOD detection and failure cases using independent splits and controlled distribution shifts. Preserve `UNKNOWN` / abstain behavior. Confidence scores are not proof of correctness or safety.

### Stage 09 — Edge AI Deployment
Optimize for the intended target only after model quality is established. Candidate methods include ONNX export, quantization, pruning, distillation and runtime-specific optimization. Measure target-device latency, throughput, peak memory, power/energy where measurable, thermal behavior and accuracy degradation. Exporting a model is not evidence of deployment; deployment requires a real target runtime and recorded tests. Do not assume cloud or wireless connectivity is available.

### Stage 10 — Safety-Critical Control
Keep safety enforcement independent of cloud services and wireless networks. AI may provide perception or proposals, but a separately specified local controller must enforce limits, interlocks, safe-stop and emergency-stop behavior. Define hazard analysis, operating limits, fault detection, watchdogs, degraded modes, manual override and recovery behavior. Test controller faults and sensor/network loss. Simulation-only results must not be represented as physical safety validation. No autonomous actuation claim is allowed without system-specific hazard analysis and hardware evidence.

### Stage 11 — Evaluation & Validation
Use predeclared metrics, baselines, independent test sets, repeated trials where appropriate, confidence intervals/statistical analysis, ablations, robustness tests, OOD tests and documented failure analysis. Separate synthetic evaluation, permitted real-data evaluation, hardware-in-the-loop tests and physical field validation. A result is VALIDATED only against explicit acceptance criteria with reproducible evidence and independent review where required.

## 3. Cross-cutting gates

These gates apply throughout the pipeline, not only at one stage:

1. **Rights and origin gate:** lawful access; commercial-use and AI-training rights; provenance; privacy; PUI89 origin/control restrictions; no paid resources or Kaggle under current policy.
2. **No-human-label / no-pseudo-label gate:** deterministic, measured or simulator-derived GT only; unsupported values become `UNKNOWN`.
3. **Reproducibility gate:** immutable data/model hashes, versioned code/configuration, seeds, environment and logs.
4. **Data separation gate:** leakage-resistant train/validation/test splits; preserve independent external/physical evaluation.
5. **Safety gate:** AI output is not a safety controller; local safety mechanisms must work without wireless/cloud dependencies.
6. **Evidence gate:** never promote a planned activity to implemented, trained, tested or validated without actual evidence.

## 4. Twelve-topic portfolio mapping

The following topic identities and titles are taken from the current 12-topic research framework. Stage applicability is task-dependent; the table does not imply that every topic requires every modality.

| ID | Canonical research topic | Product |
|---|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations | Coconut Harvest AI |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | Coconut Harvest AI |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | PUI89 Sentinel |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | PUI89 Sentinel |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation | AI HOME |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | AI HOME |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | AI NOMAD |
| N02 | Privacy-Preserving Context-Aware Travel Environment Perception | AI NOMAD |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | PUI89 AI Global SUV |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | PUI89 AI Global SUV |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | AI Step-Through Scooter |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | AI Step-Through Scooter |


**Canonical identity control (17 December 2026):** This mapping is governed by `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`. Topic IDs, product ownership, canonical titles and scientific scope must match that registry. Earlier N01/N02 wheel–terrain definitions (compact four-wheel mobile assistant / four-wheel outdoor robot) are **DEPRECATED LEGACY SCOPE** and are not active AI NOMAD topics. Active AI NOMAD scope is luggage handling-event reconstruction (N01) and privacy-preserving travel environment perception (N02). Do not reuse legacy wheel–terrain datasets, labels, hypotheses or metrics for N01/N02 without a separately approved scope change.

## 5. Stage applicability matrix

Legend: **R** = required as a documented gate; **C** = conditional on task and available evidence; **—** = not presumed necessary.

| Topic | 01 Synthetic | 02 Auto GT | 03 Validate | 04 Train | 05 LoRA | 06 Fusion | 07 Temporal | 08 UQ/OOD | 09 Edge | 10 Safety | 11 Eval |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | R | R | R | R | C | C | R | R | C | C | R |
| C02 | R | R | R | R | C | C | C | R | C | C | R |
| S01 | R | R | R | R | C | C | C | R | C | C | R |
| S02 | R | R | R | R | C | C | R | R | C | R | R |
| H01 | R | R | R | R | C | C | C | R | C | C | R |
| H02 | R | R | R | R | C | C | C | R | C | R | R |
| N01 | R | R | R | R | C | C | R | R | C | C | R |
| N02 | R | R | R | R | C | C | C | R | C | R | R |
| V01 | R | R | R | R | C | R | R | R | C | C | R |
| V02 | R | R | R | R | C | R | C | R | C | C | R |
| M01 | R | R | R | R | C | C | C | R | C | C | R |
| M02 | R | R | R | R | C | C | R | R | C | C | R |

The matrix is a planning baseline. Each topic protocol must justify conditional stages and may mark a stage not applicable with a documented rationale.

## 6. Shared registries and evidence contracts

### Dataset Registry
Required fields: dataset ID, source/owner, source URL or acquisition record, file-level provenance, license, commercial-use permission, AI-training permission, privacy review, origin/control screening, SHA-256, modality, split, status (DISCOVERED / SCREENED / APPROVED / HOLD / REJECT), and restrictions.

### Ground-Truth Registry
Required fields: label schema/version, source type, deterministic rule or simulator version, input hashes, coordinate frame, units, timestamp, generation code version, validation checks, synthetic/physical GT flag, and UNKNOWN/abstention reason.

### Model Registry
Required fields: model ID, developer, origin/control review, version, weights hash, license, permitted commercial/training/adaptation/deployment use, architecture, input/output schema, dependencies, hardware requirements, benchmark results and known limitations.

### Experiment Evidence Passport
Required fields: topic ID, experiment ID, protocol version, dataset/model/code/config hashes, seed, environment, hardware, training/runtime logs, metrics, uncertainty, failure cases, reviewer, acceptance criteria and status.

## 7. Status vocabulary and promotion rules

Use the portfolio lifecycle:
`PROPOSED → DISCOVERED → SCREENED → APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED`

Use separate document/evidence labels where needed:
- `DOCUMENTED`: specification exists.
- `IMPLEMENTED`: code/system exists and is inspectable.
- `TRAINED`: an actual training run and checkpoint exist.
- `TESTED`: test protocol ran and results/logs exist.
- `VALIDATED`: predeclared criteria passed with reproducible evidence.

A stage can be documented while its execution status remains NOT YET IMPLEMENTED. Do not infer downstream completion from upstream completion.

## 8. Resource and dependency policy

Default to zero-cost, local-first and CPU-capable development. Use free resources only where available and permitted. Do not assume free-tier GPU availability, quota, uptime or suitability. No paid APIs, paid cloud/GPU, paid services, purchases or Kaggle unless the founder explicitly changes the policy. Check licenses and origin/control of every model, simulator, runtime, library and hardware dependency before adoption.

## 9. Recommended implementation order

1. Establish common schemas and registries (dataset, GT, model, experiment).
2. Implement file integrity, provenance, rights-state and leakage checks.
3. Build one deterministic synthetic-to-GT vertical slice for a pilot topic.
4. Add baseline training and reproducible evaluation.
5. Add uncertainty/OOD tests.
6. Add optional LoRA only if justified by baseline results and resources.
7. Add sensor fusion and temporal modules where the topic requires them.
8. Add edge benchmarks on available, approved hardware.
9. Specify and test independent local safety controls for relevant physical systems.
10. Replicate the validated workflow across remaining topics.

## 10. Acceptance checklist for each topic

- [ ] Research question, scope and measurable hypotheses approved.
- [ ] Literature review and novelty gap documented; novelty not assumed.
- [ ] Dataset and model rights/origin/privacy screening passed.
- [ ] Synthetic/physical data provenance recorded and separated.
- [ ] Deterministic GT rules and UNKNOWN behavior documented.
- [ ] Data validation and leakage-resistant splits passed.
- [ ] Baselines, metrics and acceptance criteria predeclared.
- [ ] Training and optional adaptation have reproducible logs/checkpoints.
- [ ] Fusion/temporal applicability justified and synchronized where used.
- [ ] Uncertainty/OOD and failure cases evaluated.
- [ ] Edge claims supported by target-device measurements.
- [ ] Safety claims supported by independent controller and system-specific tests.
- [ ] Independent test and validation evidence archived.

## 11. Current implementation statement — updated 16 December 2026

The repository now contains two complementary implementation slices:

- Stages 01–03: the existing deterministic synthetic vertical-slice prototype.
- Shared runtime tranche: `tools/shared_ai_core/shared_runtime.py` with reusable label-policy validation, training preflight, LoRA planning, timestamp alignment, temporal windowing, robust-distance OOD screening, edge-package preflight, fail-closed safety interlock decision logic and classification metrics with abstention accounting.
- Portfolio registry: `tools/shared_ai_core/portfolio_12x6.json` records all 12 canonical topics and six products (72 portfolio workstreams).
- Tests: `tools/shared_ai_core/test_shared_runtime.py` contains unit tests for the runtime contracts.

**Implementation boundary:** Stage 04 is a gated training plan, not a training run. Stage 05 is a LoRA configuration plan, not an adapter. Stage 06 is timestamp-nearest alignment, not sensor calibration. Stage 07 is sequence windowing, not a temporal model. Stage 08 is a screening score, not calibrated OOD probability. Stage 09 is package preflight, not edge export/deployment. Stage 10 is a pure decision function, not a certified controller or actuator. Stage 11 computes basic metrics but does not constitute independent validation.

The new runtime tests are committed but **NOT YET RUN in this GitHub change**. No training, fine-tuning, model download, edge deployment, hardware actuation, GitHub Actions, paid service or physical validation was performed. Rights/privacy/origin approvals remain file/model-level gates. See `tools/shared_ai_core/SHARED_RUNTIME_IMPLEMENTATION.md` for commands, usage and limitations.
