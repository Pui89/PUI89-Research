# PUI89 — Preliminary Literature Triage for the Canonical 12 Topics

**Date:** 29 December 2026  
**Status:** DISCOVERY LEADS ONLY — NOT A SYSTEMATIC REVIEW OR NOVELTY DECISION  
**Branch:** `q1-12-topic-implementation-sprint-2026-12-29`  
**Authority:** [Canonical 12-Topic Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md)

## Scope and method

This note records a first-pass web discovery of potentially relevant work for the 12 canonical topics. Search results are leads, not verified full-text reviews. No novelty claim, priority claim, Q1 status, freedom-to-operate opinion, or claim of exhaustive coverage is made. Before WP-A can advance, each topic needs reproducible search strings, search date/database, duplicate removal, inclusion/exclusion criteria, full-text inspection, patent-family/claim review, and a claim-by-claim comparison of task, context, inputs, ground truth, method, evaluation and limitations.

## Topic-level triage

| Topic | Search leads / closest overlap | Implication for PUI89 differentiation | Status |
|---|---|---|---|
| C01 | Mandava et al., “Identifying the maturity level of coconuts using deep learning algorithms,” Materials Today: Proceedings (2024), DOI: 10.1016/j.matpr.2023.09.071. Luthfie & Alamsyah, “Identifying Coconut Maturity Levels Using CNN and YOLOv8 Deep Learning Algorithms” (2025), DOI: 10.52465/joiser.v3i2.595. Sattar (2024) explores acoustic maturity prediction, DOI: 10.3390/IOCAG2023-16880. | Strong overlap exists for coconut maturity classification. PUI89 must preserve the canonical boundary: observable external appearance groups only, not biological maturity or harvest readiness. Novelty must be framed around controlled nuisance/occlusion robustness and deterministic appearance labels, if supported by experiments—not relabel maturity detection. | HOLD; claim-level review required. |
| C02 | Liu et al., “A new occlusion-avoidance and dual-view fruit localization method with a 6-DoF manipulator for orchard harvesting,” Computers and Electronics in Agriculture 237B (2025), DOI: 10.1016/j.compag.2025.110634. Hu et al., “Calibration-enhanced multi-view RGB-D vision for robust recognition and 3D localization of strawberries under occlusions,” Computers and Electronics in Agriculture 241 (2026), DOI: 10.1016/j.compag.2025.111221. | Very close overlap in dual-view localization, calibration, occlusion-aware matching and RGB-D fusion. PUI89 needs a narrower defensible claim, such as calibrated uncertainty/automatic geometry GT under declared occlusion regimes; no claim to be first at occlusion-aware fruit localization. | HOLD; high overlap risk. |
| S01 | Oh et al., “TRIP: Terrain Traversability Mapping With Risk-Aware Prediction for Enhanced Online Quadrupedal Robot Navigation” (arXiv:2411.17134, 2024). “Robust Traversability Prediction Using Multiple Costs for Quadruped Robot in Random Terrains,” IEEE Access (2024), DOI: 10.1109/ACCESS.2024.3371579. Wan et al., Sensors 24(22), 7290 (2024), DOI: 10.3390/s24227290. | Robot/policy-conditioned traversability and uncertainty are active areas. Must compare robot configuration, gait/policy, terrain GT, contact state, OOD and uncertainty—not merely geometry thresholds. | HOLD; differentiation not established. |
| S02 | Search returned related state-estimation and fault-detection leads, including Wan et al. (2024) on quadruped state estimation on non-stationary terrain, DOI: 10.3390/s24227290. | The exact separation of terrain-induced vibration from robot anomalies needs a dedicated search on vibration source attribution, synchronized legged-robot dynamics, and injected mechanical/electrical faults. Do not treat general state estimation as direct novelty support. | HOLD; targeted review missing. |
| H01 | “Privacy-preserving, labeling-free occupancy counting sensor based on ToF camera and clustering,” ETRI Journal 47(5), 841–854 (2025), DOI: 10.4218/etrij.2025-0022. | Privacy-preserving occupancy sensing is established. PUI89 must distinguish identity-free occupancy state estimation, privacy leakage threat model, no persistent identifiers, and robust UNKNOWN handling; clustering-based methods are prior art, not a novelty gap by themselves. | HOLD; threat-model comparison needed. |
| H02 | Desikan et al., “Hybrid Machine Learning-Based Fault-Tolerant Sensor Data Fusion and Anomaly Detection for Fire Risk Mitigation in IIoT Environment,” Sensors 25(7), 2146 (2025), DOI: 10.3390/s25072146. Landi et al., “Reliability and Performance Evaluation of IoT-Based Gas Leakage Detection Systems for Residential Environments,” Electronics 14(19), 3798 (2025), DOI: 10.3390/electronics14193798. | Multi-sensor fire/gas fault tolerance is established. PUI89 must demonstrate the specific three-way evidence state (supported hazard / supported no-hazard / insufficient evidence), contradiction handling and fault-aware abstention across multiple hazard families. | HOLD; exact claim comparison needed. |
| N01 | Search surfaced luggage dimension sensing rather than handling-event reconstruction: “Detecting airport luggage dimensions through low-cost depth sensors,” Journal of Air Transport Management 119 (2024), DOI: 10.1016/j.jairtraman.2024.102649. | This is adjacent, not direct. Dedicated search is still required for suitcase drop/impact detection, baggage handling classification, IMU/contact event reconstruction, synchronized sensor fusion and impact exposure. Do not cite dimension sensing as direct evidence of handling-event reconstruction. | HOLD; direct prior-art search missing. |
| N02 | Existing broad adjacent areas include thermal RC observers, residual-based fault diagnosis, fan/airflow degradation monitoring and energy-aware thermal control; this initial discovery pass did not identify a sufficiently verified closest-paper set. | Novelty HOLD is appropriate. Search must identify exact thermal network, observer/residual method, cooling fault, control objective, mobile/portable constraints and energy metric. If no defensible distinction exists, reject or redesign rather than preserve the topic count. | NOVELTY HOLD; targeted claim-level search required. |
| V01 | Alavi et al., “Quantifying Automotive Lidar System Uncertainty in Adverse Weather: Mathematical Models and Validation,” Applied Sciences 15(15), 8191 (2025), DOI: 10.3390/app15158191. Aloufi et al., “Enhancing Autonomous Vehicle Perception in Adverse Weather,” Electronics 13(15), 3063 (2024), DOI: 10.3390/electronics13153063. | Adverse-weather perception and sensor uncertainty are established. PUI89 must focus on calibrated road/water geometry and hazard state under explicit adverse conditions, with camera/sensor physics and geometry GT; generic weather robustness is insufficient. | HOLD; flood/water-specific comparison needed. |
| V02 | Fan et al., “Robust sensor fusion against on-vehicle sensor staleness,” arXiv:2506.05780 (2025). Ahmed et al., “Temporal Multimodal Probabilistic Transformers for Safety Monitoring in Autonomous Driving Systems,” PMLR 266 (2025), pp. 535–554. “Uncertainty-Aware LiDAR-Camera Autonomy via Conformal Prediction and Principled Abstention,” IEEE COINS (2025). | Timestamp staleness, multimodal temporal uncertainty and abstention are already active research areas. PUI89 must define asynchronous alignment, sensor contradiction/fault state, vehicle-risk target and selective-risk trade-off precisely; reproduce the repository's warning-rate concern before claiming benefit. | HOLD; high overlap risk. |
| M01 | Zamanizadeh et al., “Depth estimation in urban flooding using surveillance cameras and high-resolution LiDAR data,” Environmental Modelling & Software 192 (2025), DOI: 10.1016/j.envsoft.2025.106572. | Camera calibration + DEM/LiDAR projection and flood-depth estimation are established. PUI89's defensible scope must be rider-view geometry, two-wheel mobility hazard envelope and uncertainty; scalar threshold proxies alone do not implement image-based depth estimation. | HOLD; calibration/vehicle-specific gap needs proof. |
| M02 | “Simultaneous Estimation of Sensor Faults and Road Parameters in Production Vehicles,” 2025 IEEE CCTA, DOI: 10.1109/CCTA53793.2025.11151313, is adjacent vehicle-dynamics/IMU fault-estimation work. | A simplified yaw residual is not sufficient evidence of two-wheel instability detection. Search must cover motorcycle/bicycle roll-yaw dynamics, stability observers, road disturbance separation and IMU/wheel-speed faults. | HOLD; direct two-wheel prior-art review missing. |

## Cross-topic findings

1. Synthetic data alone cannot establish field validity. A 2026 agricultural computer-vision study on synthetic-to-real performance reported a material synthetic-only performance gap; any PUI89 synthetic result must be explicitly scoped to its generator and followed by separately rights-approved physical validation before real-world claims.
2. Calibration, uncertainty, fault injection, temporal alignment and abstention are active areas with substantial prior art. These are not novel contributions merely because they are combined in a PUI89 architecture.
3. Several canonical topics have narrow boundaries that existing drafts or generator proxies can accidentally cross. Scope reconciliation must precede model expansion.
4. The literature found in this pass is uneven: C01/C02/S01/H01/H02/V01/V02/M01 have initial leads; S02/N01/N02/M02 still require more targeted primary-source discovery.
5. No source in this note is a verified Q1 journal selection. Indexing, journal quartile, fees and full-text rights must be checked independently.

## Source discovery links

- C01 maturity classification: https://doi.org/10.1016/j.matpr.2023.09.071
- C01 coconut CNN/YOLOv8: https://doi.org/10.52465/joiser.v3i2.595
- C01 acoustic coconut maturity: https://doi.org/10.3390/IOCAG2023-16880
- C02 dual-view occlusion-aware fruit localization: https://doi.org/10.1016/j.compag.2025.110634
- C02 calibration-enhanced multi-view RGB-D localization: https://doi.org/10.1016/j.compag.2025.111221
- S01 risk-aware quadruped traversability: https://arxiv.org/abs/2411.17134
- S01 multiple-cost traversability: https://doi.org/10.1109/ACCESS.2024.3371579
- S01 non-stationary terrain state estimation: https://doi.org/10.3390/s24227290
- H01 privacy-preserving occupancy counting: https://doi.org/10.4218/etrij.2025-0022
- H02 fault-tolerant sensor fusion for fire risk: https://doi.org/10.3390/s25072146
- H02 residential gas sensor reliability: https://doi.org/10.3390/electronics14193798
- N01 low-cost luggage depth sensing (adjacent): https://doi.org/10.1016/j.jairtraman.2024.102649
- V01 adverse-weather automotive LiDAR uncertainty: https://doi.org/10.3390/app15158191
- V01 adverse-weather vehicle perception: https://doi.org/10.3390/electronics13153063
- V02 sensor staleness in vehicle fusion: https://arxiv.org/abs/2506.05780
- V02 probabilistic temporal safety monitoring: https://proceedings.mlr.press/v266/ahmed25a.html
- V02 conformal prediction and abstention: https://ieeexplore.ieee.org/abstract/document/11125785
- M01 street-scale flood depth estimation: https://doi.org/10.1016/j.envsoft.2025.106572
- M02 vehicle IMU fault estimation (adjacent): https://doi.org/10.1109/CCTA53793.2025.11151313

## Next WP-A actions

- Expand targeted primary-source searches for S02, N01, N02 and M02.
- Retrieve and inspect full text for every closest candidate; record exact claims, methods, datasets, ground truth, limitations and citation metadata.
- Search patents by task-specific terms and CPC classes; inspect claims and family/legal status.
- Produce one claim-level comparison matrix per topic and record PASS/HOLD/REJECT with reviewer/date.
- Do not change any topic status until the evidence packet is complete.
