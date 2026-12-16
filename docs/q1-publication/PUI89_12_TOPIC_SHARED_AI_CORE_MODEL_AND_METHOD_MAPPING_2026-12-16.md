# PUI89 Shared AI Core — Model and Method Mapping for the 12 Research Topics

**Version:** 2.0  
**Date:** 2026-12-17  
**Status:** DOCUMENTED / PROPOSED. Candidate mapping only; not model approval, download, training, testing or validation.

> **CANONICAL-SCOPE UPDATE:** Version 1.0 contained obsolete topic definitions, especially N01/N02 wheel–terrain tasks assigned to AI NOMAD. Those definitions are superseded. Use the canonical registry and alignment matrix below for all active work. Historical text from Version 1.0 must not be used to create datasets, ground truth, experiments or manuscript claims.

## 1. Source of truth and portfolio

- Canonical topic IDs, products, titles, scope boundaries and primary automatic GT: [PUI89 Canonical 12-Topic Research Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md).
- Falsifiable research questions, hypotheses, variables, outcomes and falsification criteria: [PUI89 12-Topic Research Alignment Matrix](PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md).
- Operational experiment protocols: [PUI89 12-Topic Research Protocols](PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md).
- Shared infrastructure architecture: [Shared AI Core 11-Stage Master Specification](SHARED_AI_CORE_11_STAGE_MASTER_SPEC.th.md).

| Product | Topic | Canonical research focus |
|---|---|---|
| Coconut Harvest AI | C01 | Automatic Coconut Appearance-Group Classification under Visual Variations |
| Coconut Harvest AI | C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| PUI89 Sentinel | S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| PUI89 Sentinel | S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| AI HOME | H01 | Privacy-Preserving Identity-Free Occupancy Estimation |
| AI HOME | H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| AI NOMAD | N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| AI NOMAD | N02 | Privacy-Preserving Context-Aware Travel Environment Perception |
| PUI89 AI Global SUV | V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| PUI89 AI Global SUV | V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| AI Step-Through Scooter | M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| AI Step-Through Scooter | M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

Wheel–terrain interaction and four-wheel traversability are not active AI NOMAD N01/N02 research topics. Their previous mapping is deprecated and retained only in the canonical registry migration record.

## 2. Shared research methodology

Each topic uses its own research question, task contract, dataset, GT generator, model configuration, metrics, splits and evidence. Shared code does not transfer scientific claims or validation status between topics.

1. Freeze the research question, operational target, units, hypothesis and exclusions.
2. Generate synthetic scenes/signals and deterministic reference state where appropriate.
3. Validate GT independence, units, coordinate frames, timestamps, seed determinism and UNKNOWN propagation.
4. Establish analytical, geometric or physics baselines before learned models.
5. Screen exact model/checkpoint provenance, license, commercial use, AI-training/adaptation rights, origin/control and dependencies.
6. Train only after data/model approval and resource preflight; retain logs and checkpoint hashes.
7. Evaluate grouped independent splits, counterfactuals, ablations, calibration, OOD, faults and failure cases.
8. Profile edge runtime only on approved hardware after a usable model artifact exists.
9. Preserve evidence passports, hashes, configurations, commands, logs and independent review.

## 3. Non-negotiable ground-truth policy

- No human annotation, manual correction, expert-created labels, AI/VLM-generated labels, pseudo-labels, clustering-derived labels or self-training labels.
- AI predictions are never ground truth.
- Permitted GT sources: deterministic scene geometry, analytic equations, physics, simulator states, direct sensor measurements and traceable metadata.
- Synthetic, simulated-sensor, third-party-real and PUI89-hardware evidence remain separate.
- Unsupported or ambiguous targets are UNKNOWN/ABSTAIN.
- Synthetic-only results cannot establish real-world, biological, hardware-safety or field validation.

## 4. Shared model families — screening candidates only

| Candidate family | Potential role | Required caution |
|---|---|---|
| ResNet / compact CNN | Small visual baseline | Compare against deterministic features and compute limits |
| DINOv2 | Frozen visual feature baseline | Exact checkpoint rights, origin and dependencies must pass |
| DETR / D-FINE | Object detection | Task fit and checkpoint terms must be checked |
| SAM 2 | Segmentation comparison | Predicted masks are not GT |
| Florence-2 / SmolVLM2 | Visual-language comparison | Model output is not evidence or ground truth |
| OpenCV / geometry | Calibration, geometry and deterministic baselines | Calibration and measurement uncertainty must be recorded |
| Kalman / robust filters | State estimation and temporal baseline | State assumptions and noise parameters must be declared |
| GRU / TCN / LSTM | Sequence modelling where justified | Compare against simpler temporal baselines |
| Physics-informed hybrid models | Dynamics and residual modelling | Simulator assumptions and parameter envelope must be explicit |
| Calibration / OOD methods | Uncertainty, selective prediction and abstention | Confidence is not proof of correctness or safety |

Model approval requires exact checkpoint ID/hash, publisher, origin/control review, license, commercial-use and training/adaptation permissions, dependency review, hardware profile and local runtime evidence. Family names alone are not approvals.

## 5. Topic-specific model selection rule

The current registry and alignment matrix determine each topic's input/output contract. Select models only after the target and GT are frozen. Use the smallest interpretable baseline capable of testing the hypothesis first. Add vision, temporal modelling, multimodal fusion, LoRA or larger models only when an ablation demonstrates measurable value and the resource/rights gates pass.

No model architecture is mandatory across all 12 topics. In particular:
- N01 is luggage handling-event reconstruction using inertial/contact telemetry, not wheel–terrain slip estimation.
- N02 is privacy-preserving travel free-space and dynamic-obstacle perception, not outdoor traversability prediction.
- V01 is road/water perception; V02 is asynchronous fault-aware risk estimation.
- M01 is rider-view floodwater depth/hazard assessment; M02 is two-wheel stability anomaly/fault separation.

## 6. LoRA / adaptation policy

LoRA and other parameter-efficient adaptation are optional. Use them only when the selected base model supports the method, exact rights permit adaptation, a baseline exists and free local compute is adequate. Record base/adapter hashes, target modules, rank/alpha, trainable parameters, seed, environment, runtime and comparison with the unadapted baseline. Do not claim adaptation until a real run and checkpoint exist.

## 7. LoRaWAN, edge AI and safety boundary

LoRaWAN is a communication technology, not LoRA or an AI model. It may carry compact telemetry/status/alerts where suitable; it is not appropriate for raw video or high-rate point clouds and must not be a real-time safety-control loop. Safety interlocks, emergency stop and safe-state transitions remain local and independent of wireless/cloud connectivity.

## 8. Evidence status

This document is a model/method selection guide only. It does not assert model downloads, rights approval, dataset acquisition, training, edge deployment or physical validation. Current topic-level gate status must be read from the execution board and evidence registers.
