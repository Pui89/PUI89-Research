# PUI89 NOMAD Model Comparison and Prior-Art Collision Screen — 2026-12-18

## Purpose

Add candidate models for a future privacy-preserving, multimodal luggage handling-event reconstruction study. This is a model-comparison plan and early literature screen, not a novelty approval or implementation report.

Working task (not a new canonical topic title):
Reconstruct observable luggage handling events from non-identifying inertial and device-state signals across carry, rolling, lifting, set-down, tilt, impact, stairs, conveyor, and vehicle-trunk contexts, with an explicit UNKNOWN / insufficient-evidence output when events are not identifiable.

## Important prior-art warning

The general problem is not new:
- LIMU-BERT-X reports large-scale courier IMU pretraining and operational event/trajectory segmentation, including delivery events; GitHub reports 1.43 million hours of data and deployment at scale.
- A 2026 paper, "Detecting Rough Handling Events in Parcel Transportation using Unsupervised Learning", directly studies parcel rough-handling detection from low-cost smartphone inertial data, with Isolation Forest and LSTM autoencoder.
- DeMo (IEEE Transactions on Mobile Computing, Dec 2025) uses trolley-mounted IMU and BLE to monitor indoor delivery violations.
- HALO (Aug 2026 preprint) is an IMU foundation model for heterogeneous sensor configurations and open-set activity recognition.
Therefore, generic IMU activity recognition, generic parcel impact/anomaly detection, and generic open-set IMU recognition are collision-heavy. No novelty pass is justified. The potential residual question is cross-context event observability and calibrated abstention for luggage-specific handling events, but this remains an unproven hypothesis.

## Candidate model comparison

### Primary time-series / IMU encoders

| Candidate | Proposed role | Evidence / license status | Resource priority | Decision |
|---|---|---|---|---|
| TSPulse / IBM Granite TSPulse-R1 | Tiny pretrained time-series representation; classification, anomaly detection, retrieval | IBM Granite model page and repository provide model/code information; verify exact checkpoint license and intended use before download | Very high: TSPulse paper describes ~1M-parameter models | PRIORITIZE after exact license check |
| HART (TSPulse-based) | Lightweight HAR pretrained baseline; cross-device / cross-session activity representation | Official repository provides code/checkpoint; FMSys'26 workshop paper; verify exact checkpoint and dependency terms | Very high: reported compact configuration ~206,860 parameters | PRIORITIZE after license check |
| MOMENT-1-small | General time-series foundation-model baseline for embedding/classification/anomaly tasks | Official model card states MIT; model family is general time-series, not luggage-specific | Medium: small variant is preferable; avoid Large initially | PRIORITIZE |
| LIMU-BERT / LIMU-BERT-X | IMU-specific self-supervised representation; strong delivery-domain comparator | LIMU-BERT public repo exists; LIMU-BERT-X experience repo provides pretrained checkpoint, but exact weights/data/commercial-use terms need separate verification | Medium; checkpoint size/runtime to inspect | CONDITIONAL — RIGHTS REVIEW |
| HALO | Open-set IMU recognition under varying sampling rates, channel sets, placements; important comparison for UNKNOWN | 2026 preprint; authors state code and pretrained models will be released upon publication, so not presently a dependable runnable baseline | No current reproducible checkpoint | PAPER-ONLY COMPARATOR / HOLD |
| Tartan IMU | Cross-platform inertial representation / motion-state auxiliary baseline | CVPR 2025 paper; target is inertial positioning/state estimation, not discrete luggage event classification; verify repository/checkpoint license | Medium/high; only if code/weights and task fit | OPTIONAL AUXILIARY |
| MOMENT-base / Large | Capacity ablation only | Official model cards state MIT, but large model card reports cluster-scale training environment; inference is not proof of free practicality | Low | DEFER |

### Non-foundation baselines (mandatory)

| Baseline | Purpose |
|---|---|
| Threshold / peak and rule-based detector | Transparent physical-event baseline |
| Isolation Forest | Unsupervised rough-handling anomaly baseline; directly relevant prior art |
| XGBoost / Random Forest on window statistics | Strong low-compute tabular baseline |
| 1D CNN | Small supervised temporal baseline |
| LSTM / GRU | Recurrent temporal baseline |
| TSPulse/HART/MOMENT frozen encoder + linear probe | Compare pretrained representations without expensive end-to-end training |

SAM/vision models are not required: the research direction is identity-free sensor-based event reconstruction, not camera-based recognition. Avoid adding video or face/person recognition unless a separately justified study needs it.

## Suggested first benchmark set

1. Rule-based thresholds + Isolation Forest.
2. XGBoost on deterministic window features.
3. 1D CNN or GRU (choose one initially).
4. TSPulse tiny checkpoint.
5. HART compact checkpoint.
6. MOMENT-small.
7. LIMU-BERT-X only after checkpoint rights and reproducibility checks.

Do not run all models at once. Start with CPU/resource profiling and a tiny synthetic smoke test only after approval. Keep each model frozen first; compare embeddings and linear probes before considering fine-tuning.

## Data and ground-truth design

Use a physics/sensor simulator or deterministic signal generator to define event state and sensor outputs:
- event classes: carry, rolling, lift, set-down, tilt, drop/impact, drag, stairs, conveyor transition, trunk loading/unloading, stationary, and UNKNOWN.
- channels: accelerometer, gyroscope, optional wheel encoder, pressure/load, latch/open-close state.
- variations: sensor placement/orientation, sampling rate, bias, scale, noise, clipping, missing segments, asynchronous clocks, and context changes.
- use event state and fault parameters as evaluator-only ground truth; do not leak them into model inputs.
- no human annotation, no pseudo-labels, no model predictions as ground truth.
- distinguish simulated sensor traces from physical measurements; simulation-only results cannot establish real-world validity.

## Evaluation protocol

- Event-level macro-F1, per-class precision/recall, event boundary timing error.
- Cross-context generalization: train on selected contexts and test on held-out contexts (e.g., train carry/rolling/lift; test conveyor/stairs/trunk).
- Cross-device / placement / sampling-rate robustness.
- Unknown-event detection and abstention coverage; selective risk at fixed coverage.
- False impact alerts and missed severe handling events reported separately.
- Calibration (Brier/ECE where statistically appropriate).
- Latency, peak RAM, model size, CPU throughput, and reproducibility.
- Split by complete simulated episodes and scene/configuration seeds to prevent window leakage.

## Rights and provenance gate

Before any download or execution:
1. Record exact repository, checkpoint ID, revision/commit, publisher, URL, and artifact hash.
2. Verify separate licenses for code, pretrained weights, and datasets; do not infer weight rights from repository license.
3. Verify commercial use, redistribution, AI training/fine-tuning rights, and any acceptable-use restrictions.
4. Inspect dependency licenses and remote code; do not execute unreviewed remote code.
5. Apply PUI89 source restrictions to model, weights, platform, compute and infrastructure.
6. Record SHA-256 and provenance for every downloaded artifact.
7. Obtain explicit approval before download or runtime.

## Status

- Model discovery: DOCUMENTED.
- Literature collision screen: PRELIMINARY; abstracts/project pages plus available repo/paper details, not a systematic review.
- Exact checkpoint/license clearance: NOT COMPLETE.
- Dataset rights approval: NOT DONE.
- Data download: NOT DONE.
- Model download/install: NOT DONE.
- Benchmark/code/training: NOT DONE.
- Experiment/validation: NOT DONE.
- Novelty: NO PASS.

## Recommendation

Prioritize TSPulse tiny, HART compact, MOMENT-small, and rule-based / Isolation Forest / XGBoost baselines for a future low-cost comparison. Treat LIMU-BERT-X as a critical delivery-domain prior-art comparator and do not use its weights until rights are checked. HALO is an important paper comparator but its authors have not yet released code/weights according to the preprint. The paper's contribution cannot be "use a new IMU model"; it must establish a distinct, measurable luggage-event observability and cross-context generalization problem beyond existing parcel rough-handling and courier event-recognition systems.
