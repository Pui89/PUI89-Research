# PUI89 AI NOMAD N01 — Temporal Model Selection and Experiment Plan
**Date:** 18 December 2026  
**Canonical topic:** N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data  
**Status:** DOCUMENTED / PROPOSED. No model has been downloaded, implemented, trained or tested by this document.

## 1. Decision summary

N01 is a multivariate sensor time-series event-reconstruction problem, not an image/VLM problem. The primary inputs are synchronized inertial and contact signals; the primary outputs are event classes, event boundaries and impact-exposure estimates. Start with small models and deterministic baselines. Do not select a large time-series foundation model merely because it is recent or popular on Hugging Face.

**Proposed comparison order**
1. Deterministic physics/rule baseline.
2. Feature-based classical baseline (Random Forest; optionally SVM).
3. Compact 1D CNN or Temporal Convolutional Network (TCN) for frame/window classification and temporal segmentation.
4. GRU as a recurrent temporal baseline.
5. PatchTST-style classifier only if the simpler models leave a measurable temporal-context gap.
6. TIMEE as an optional in-context time-series classification comparator, after verifying task fit and implementation requirements.

The first implementable candidate should be a compact 1D CNN/TCN, not a pretrained VLM or an 8B-parameter foundation model. This is a resource-aware proposal, not a measured winner.

## 2. Inputs and outputs

### Inputs
- 3-axis accelerometer and 3-axis gyroscope streams from a declared luggage coordinate frame.
- Contact/impact indicators or force/impulse channels where simulated and physically defined.
- Sensor timestamps, sampling rate, calibration/transform metadata and sensor-health flags.
- Optional known payload-condition metadata for stratified analysis; do not leak simulator-only state into model inputs unless that state would be available at deployment.

### Outputs
- Temporal event labels: LIFT, TILT, PULL_OR_ROLL, SET_DOWN, IMPACT, and UNKNOWN.
- Event onset/offset boundaries and confidence.
- Impact-exposure estimate in declared physical units, derived against simulator impulse/contact ground truth.
- Explicit abstention/UNKNOWN when sensor streams are missing, contradictory or outside the validated simulation envelope.

Do not infer luggage damage from impact exposure. Damage diagnosis requires separate, independently measured physical damage ground truth.

## 3. Baselines and model candidates

| Candidate | Role | Why include it | Main limitation / control |
|---|---|---|---|
| Deterministic event rules | Mandatory baseline | Transparent mapping from simulator/contact state and signal thresholds | Thresholds may be brittle; freeze on validation data |
| Random Forest on window features | Classical baseline | Low compute; useful check that deep temporal learning adds value | Handcrafted features and windowing may lose boundary detail |
| 1D CNN | First neural baseline | Compact local temporal feature extraction; suitable for CPU-first experiments | Receptive field must cover event duration |
| TCN | Primary proposed neural model | Dilated causal/non-causal temporal convolutions can model multi-scale event context with modest compute | Compare causal vs offline reconstruction explicitly |
| GRU | Recurrent comparator | Tests whether sequential state helps beyond convolution | Sequence length and hidden-state handling affect cost |
| PatchTST classifier | Conditional comparator | Patch-based transformer can model longer context; Hugging Face Transformers documents a classification head | Original use is broad time-series modeling; luggage event fit and compute must be tested |
| TIMEE | Optional research comparator | Hugging Face model card describes in-context time-series classification and lists Apache-2.0 | Classification is not automatically event segmentation; verify data-shape, context limits, inference cost and exact license before adoption |

**Not selected for the first pass**
- Timer-S1: its model card describes an 8.3B-parameter forecasting model and recommends 40GB-class GPU for GPU use. It is not a sensible zero-cost/local-first starting point and is forecasting-oriented rather than event-boundary reconstruction.
- Chronicle: multimodal language/time-series understanding is unnecessary for the initial sensor-only task and adds complexity without a demonstrated need.
- Image/video models and VLMs: out of scope unless a later, separately approved camera modality is added to N01.

## 4. Proposed experimental protocol

1. Generate rigid-body luggage episodes with known mass, centre of gravity, orientation, contact geometry, surface interaction and handling trajectories.
2. Derive event labels and boundaries from simulator state, contact events/impulses and versioned deterministic rules. Keep ambiguous transitions UNKNOWN.
3. Generate sensor streams with documented noise, bias, drift, timestamp jitter, dropout, saturation and axis/transform perturbations.
4. Split by complete episode and hold out payload values, trajectories, surface settings and simulator configurations. Never randomly split adjacent windows from the same episode across train/test.
5. Fit normalization and feature transforms on training data only. Tune thresholds and hyperparameters on validation data; lock the test set.
6. Compare all candidates on the same episodes, label definitions, sensor channels and evaluation code.
7. Repeat across declared seeds and report mean, dispersion and confidence intervals where sample size permits.
8. Keep synthetic evaluation separate from any future physical-sensor evaluation.

## 5. Metrics

- Event detection: per-class precision/recall/F1 and Macro-F1.
- Segmentation: onset error, offset error, event intersection-over-union and missed/duplicate event rate.
- Impact exposure: impulse MAE/RMSE in declared units, with calibration/error by impact magnitude.
- Reliability: confidence calibration, UNKNOWN/abstention coverage, selective risk and false-confident rate under sensor faults.
- Robustness: performance under noise, bias/drift, timestamp jitter, dropout, saturation, payload shift, orientation shift and unseen simulator settings.
- Efficiency: parameter count, CPU inference latency, peak memory and reproducible runtime environment.

Do not report only aggregate accuracy. Report each handling event and each fault/shift condition separately.

## 6. Required ablations

- Accelerometer only vs gyroscope only vs inertial fusion.
- Inertial-only vs inertial + contact/impact channel.
- Single-scale window vs multi-scale temporal context.
- No fault injection vs each fault type and combined faults.
- With vs without payload-condition input.
- Rule-only vs feature model vs 1D CNN/TCN.
- With vs without UNKNOWN/abstention logic.

## 7. Ground-truth and rights controls

Permitted GT: rigid-body simulator state, contact state, contact impulses/forces, known sensor transforms, simulator timestamps and deterministic event rules. AI predictions must never create or repair labels. No human annotation, manual correction or pseudo-labels.

For every generated episode retain seed, simulator/generator version, units, coordinate frames, timestamps, payload/configuration, label-rule version, sensor-fault configuration and SHA-256. Keep synthetic GT separate from physical measurements.

Before using any third-party checkpoint or dataset, verify commercial-use rights, AI training/adaptation rights, provenance, origin/control restrictions, dependencies and hardware requirements. A model-card license label is only an initial screen, not final rights approval.

## 8. Hugging Face / technical references for screening

- Hugging Face Transformers — PatchTST architecture and classification support: https://huggingface.co/docs/transformers/model_doc/patchtst
- TIMEE model card (Apache-2.0 shown on card; verify repository terms before use): https://huggingface.co/liamsbhoo/timee
- Timer-S1 model card (large forecasting model; not selected for first pass): https://huggingface.co/bytedance-research/Timer-S1
- Chronicle model card (multimodal time-series/language model; not selected for first pass): https://huggingface.co/InertialAI/Chronicle

## 9. Gate status

| Gate | Status | Evidence needed to advance |
|---|---|---|
| Scope alignment | DOCUMENTED | Confirm against canonical N01 registry and protocol |
| Candidate screening | PROPOSED / preliminary | Full model-card, code, dependency and license audit |
| Simulator and GT implementation | NOT YET IMPLEMENTED | Versioned generator, deterministic labels, tests and hashes |
| Dataset rights | NOT YET APPROVED | File-level provenance and rights evidence for any external assets |
| Model implementation | NOT YET IMPLEMENTED | Reproducible source and environment |
| Training | NOT RUN | Training logs, configuration, checkpoints and hashes |
| Testing | NOT RUN | Locked-test results and reproducible commands |
| Independent validation | NOT RUN | Independent reference and review |
| Physical validation | NOT RUN | Calibrated sensors and independent physical reference measurements |

**Decision:** Proceed first with a deterministic event baseline and compact 1D CNN/TCN comparison on synthetic episodes. Do not claim novelty, model superiority, physical validity or Q1 readiness until the closest-prior-art audit and all required experiments are complete.
