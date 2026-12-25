# PUI89 — Research Portfolio Alignment & Evidence Status

**Date:** 25 December 2026  
**Status:** DOCUMENTED / PROPOSED. This document summarizes the research programme; the canonical registry remains the source of truth for every topic ID, title, product mapping and scientific boundary.

## Portfolio structure

PUI89 has exactly six active product programmes and twelve separate supporting research topics. Research topics are not products. Shared AI Core is common infrastructure, not a seventh product.

The six product mappings are: C01–C02 Coconut Harvest AI; S01–S02 PUI89 Sentinel; H01–H02 AI HOME; N01–N02 AI NOMAD; V01–V02 AI Global SUV; M01–M02 AI Step-Through Scooter.

## Canonical topic register

| ID | Product | Canonical working title |
|---|---|---|
| C01 | Coconut Harvest AI | Automatic Coconut Appearance-Group Classification under Visual Variations |
| C02 | Coconut Harvest AI | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| S01 | PUI89 Sentinel | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| S02 | PUI89 Sentinel | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| H01 | AI HOME | Privacy-Preserving Identity-Free Occupancy Estimation |
| H02 | AI HOME | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| N01 | AI NOMAD | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| N02 | AI NOMAD | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage |
| V01 | AI Global SUV | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| V02 | AI Global SUV | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| M01 | AI Step-Through Scooter | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| M02 | AI Step-Through Scooter | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

**Naming control:** companion documents may use shortened display labels only when necessary, but must preserve the canonical ID, product ownership and scientific scope. N02 is the thermal-model residual and energy-aware cooling topic for existing AI NOMAD; “AI NOMAD 2027” is not a product or research programme.

## Research integrity and automatic ground truth

- Synthetic-first development. Ground truth must come from simulator state, geometry, physics, measurements, metadata or deterministic rules.
- No human annotation, manual label correction or AI pseudo-labels in the synthetic-first programme.
- Separate train/validation/test groups to prevent scene, asset, trajectory, environment or seed leakage.
- Record simulator/version/configuration, source provenance, deterministic seeds where applicable, SHA-256, split manifests, sensor forward models and uncertainty.
- Real-world images, videos and raw datasets from any country may be considered only after per-file lawful access, commercial-use and AI-training rights, provenance, privacy, quality and integrity checks.
- No dataset, model, dependency or hardware item is approved solely because it is publicly downloadable.

## Evidence and publication gates

Use evidence states: **PROPOSED → DISCOVERED → SCREENED → APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED**. Do not advance a topic without traceable artifacts.

| Area | Current status |
|---|---|
| Canonical 12-topic taxonomy | DOCUMENTED |
| Research methods and synthetic-only / automatic-GT policy | DOCUMENTED / APPROVED as policy |
| Generator prototype | IMPLEMENTED; runtime and regression verification NOT YET VERIFIED |
| Dataset acquisition and per-file rights | NOT YET VERIFIED |
| Model training, weights and benchmarks | NOT YET VERIFIED |
| Independent scientific validation and physical validation | NOT YET VERIFIED |
| Claim-level novelty and patent/literature clearance | HOLD for all 12 topics |
| Paper acceptance or publication | NOT CLAIMED |

N02 remains PROPOSED / DOCUMENTED and Novelty HOLD. The existence of a title or experiment plan is not evidence of novelty, implementation, training, testing or validation. If closest prior art cannot be distinguished by defensible claim-level evidence, reject or redesign the topic rather than preserve it solely to maintain the topic count.

## Governing source

[Canonical PUI89 12-Topic Research Registry v1.2](docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md) is authoritative. Any title or scope change requires founder approval, claim-level impact review, a new registry version and synchronized downstream updates.

**Resource constraint:** use free/open-source, commercially compatible and local/offline-first tools. No paid API, subscription, cloud GPU, hosted GPU or purchase is authorized by this document.
