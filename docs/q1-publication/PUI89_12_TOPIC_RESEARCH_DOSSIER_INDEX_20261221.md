# PUI89 — Twelve Topic Research Dossiers and Experiment Configurations

**Status:** DOCUMENTED / PROPOSED. This index records research designs only. No datasets, model weights, training runs, benchmarks, independent verification, physical validation or novelty clearance are implied.

| ID | Canonical topic | Dossier | Config |
|---|---|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations | [Dossier](research_dossiers/C01.md) | [YAML](../../config/q1_experiments/C01.yaml) |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | [Dossier](research_dossiers/C02.md) | [YAML](../../config/q1_experiments/C02.yaml) |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | [Dossier](research_dossiers/S01.md) | [YAML](../../config/q1_experiments/S01.yaml) |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | [Dossier](research_dossiers/S02.md) | [YAML](../../config/q1_experiments/S02.yaml) |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation | [Dossier](research_dossiers/H01.md) | [YAML](../../config/q1_experiments/H01.yaml) |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | [Dossier](research_dossiers/H02.md) | [YAML](../../config/q1_experiments/H02.yaml) |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | [Dossier](research_dossiers/N01.md) | [YAML](../../config/q1_experiments/N01.yaml) |
| N02 | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | [Dossier](research_dossiers/N02.md) | [YAML](../../config/q1_experiments/N02.yaml) |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | [Dossier](research_dossiers/V01.md) | [YAML](../../config/q1_experiments/V01.yaml) |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | [Dossier](research_dossiers/V02.md) | [YAML](../../config/q1_experiments/V02.yaml) |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | [Dossier](research_dossiers/M01.md) | [YAML](../../config/q1_experiments/M01.yaml) |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | [Dossier](research_dossiers/M02.md) | [YAML](../../config/q1_experiments/M02.yaml) |

## Common controls
- Exact title, product ownership and scope are governed by the canonical registry and approved protocols.
- No human annotation, manual correction, pseudo-labels or AI predictions as ground truth.
- Synthetic and physical evidence are separate; unobservable targets remain UNKNOWN.
- Every topic has its own RQ, hypotheses, mathematical/sensor model, GT, baselines, ablations, negative controls, split group, OOD plan and statistical plan.
- TBD values, thresholds, split fractions and sample sizes must be justified and frozen before evaluation; none are fabricated here.
- N02 novelty remains HOLD.

## Current maturity
All 12 dossiers/configs are DOCUMENTED specifications. Generator execution, dataset creation, rights approval, model admission, training, benchmarking, independent verification, physical validation and publication readiness remain NOT YET VERIFIED.


## PUI89 360° Engineering integration

The [PUI89 360° Engineering Standard](../../PUI89_360_DEGREE_ENGINEERING_STANDARD_V1_2026-12-22.md) adds a lifecycle-wide, non-regression engineering layer to the six products and overlays relevant tests onto the same twelve canonical topics. Each of the 12 dossiers now includes a topic-specific 360° experiment overlay. No thirteenth topic is created. All overlays are PROPOSED / NOT RUN until executable test evidence is recorded. Safety, cybersecurity, privacy and reliability are hard gates; efficiency improvements cannot compensate for degraded task quality or failed hard constraints.
