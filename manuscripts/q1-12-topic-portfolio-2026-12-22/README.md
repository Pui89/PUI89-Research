# PUI89 — 12-Topic Q1 Manuscript Portfolio

**Date:** 2026-12-22  
**Branch:** `papers/q1-canonical-alignment-parallel-20261221`  
**Status:** 12 substantive manuscript drafts created; none is represented as submission-ready or empirically complete.

| ID | Product | Canonical topic | Draft |
|---|---|---|---|
| C01 | Coconut Harvest AI | Automatic Coconut Appearance-Group Classification under Visual Variations | [C01 manuscript](./C01_manuscript_v0.1.md) |
| C02 | Coconut Harvest AI | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | [C02 manuscript](./C02_manuscript_v0.1.md) |
| S01 | PUI89 Sentinel | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | [S01 manuscript](./S01_manuscript_v0.1.md) |
| S02 | PUI89 Sentinel | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | [S02 manuscript](./S02_manuscript_v0.1.md) |
| H01 | AI HOME | Privacy-Preserving Identity-Free Occupancy Estimation | [H01 manuscript](./H01_manuscript_v0.1.md) |
| H02 | AI HOME | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | [H02 manuscript](./H02_manuscript_v0.1.md) |
| N01 | AI NOMAD | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | [N01 manuscript](./N01_manuscript_v0.1.md) |
| N02 | AI NOMAD | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | [N02 manuscript](./N02_manuscript_v0.1.md) |
| V01 | PUI89 AI Global SUV | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | [V01 manuscript](./V01_manuscript_v0.1.md) |
| V02 | PUI89 AI Global SUV | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | [V02 manuscript](./V02_manuscript_v0.1.md) |
| M01 | AI Step-Through Scooter | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | [M01 manuscript](./M01_manuscript_v0.1.md) |
| M02 | AI Step-Through Scooter | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | [M02 manuscript](./M02_manuscript_v0.1.md) |

## Literature review upgrade — 2026-12-22
A preliminary source-checked literature review and references have now been inserted into all 12 manuscripts. The shared [Literature Evidence Register](./LITERATURE_EVIDENCE_REGISTER_v0.1.md) records the verified seed sources, implications for novelty, and remaining topic-specific review gaps. These are seed references, not a completed systematic review.

**Updated novelty decisions:** C01/C02/S01/S02/H01/H02/V01/V02/M01/M02 = NOT CLEARED; S02 = HIGH OVERLAP; N01/N02 = HOLD. V01/M01 require patent claim review. Do not describe any paper as novelty-cleared or ready to submit.

## What is included in every manuscript
Abstract; introduction and hypotheses; related-work/novelty framework; mathematical formulation; sensor observation model; synthetic data and deterministic automatic ground truth; method and fair baselines; ablations and negative controls; group-disjoint experimental design; OOD/robustness; uncertainty and UNKNOWN; statistical plan; results tables explicitly marked NOT RUN; discussion framework; limitations; reproducibility, ethics and declarations; reference and submission checklists.

## Evidence boundary
These are substantive research drafts, not fabricated completed studies. No experimental metrics, confidence intervals, significance tests, dataset acquisition, rights approval, independent verification, physical validation, or novelty clearance is claimed. Each results table remains NOT RUN until a reproducible run record exists. Literature references must be verified source by source before submission.

## Portfolio-wide blockers
1. Complete and cite topic-specific literature reviews and closest-work/novelty tables.
2. Resolve N01 patent/claim overlap HOLD and N02 novelty HOLD.
3. Freeze sourced parameter ranges, practical-effect thresholds and sample-size/statistical plans.
4. Execute topic-specific synthetic generators and ground-truth audits.
5. Run fair baselines, ablations, negative controls and OOD/fault tests.
6. Populate results only from immutable logs; conduct independent reruns.
7. Verify journal scope, current category-specific Q1 status and genuinely zero-cost publication route.
8. Complete authorship, declarations, formatting and journal-specific cover letters.

**Submission decision:** HOLD for all 12. This is a deliberate evidence-integrity decision, not a claim that the drafts are complete studies.


## Experimental protocol supplement (v0.2)

The portfolio now includes [EXECUTABLE_EXPERIMENTAL_SPECIFICATION_v0.2.md](./EXECUTABLE_EXPERIMENTAL_SPECIFICATION_v0.2.md), a topic-specific experiment matrix for all 12 papers. It defines experimental units, controllable factors, deterministic ground-truth contracts, baseline families, primary endpoints, ablations, OOD/fault tests, leakage controls, statistical requirements and release gates. **It is a protocol, not completed experiments.** No data generation, training, evaluation, physical validation or independent rerun is claimed.

The literature register also contains cross-topic sources on multimodal OOD, sensor-failure robustness, configurable synthetic benchmarks and uncertainty validation. These strengthen evaluation design but do not clear topic novelty.
