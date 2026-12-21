# PUI89 Section 1 — Rapid Prior-Art Signal Scan (12 topics)

**Date:** 21 December 2026  
**Status:** PRELIMINARY DISCOVERY ONLY — NOT a systematic review, novelty clearance, patent search, or submission decision.  
**Search scope:** Rapid web discovery of selected 2023–2026 public literature. Search coverage is incomplete and must be expanded through Scopus/Web of Science/Crossref/Google Scholar and patent databases before any G1 decision.

## Findings that materially affect topic positioning

| Topic | Relevant prior-art signal | Consequence for PUI89 |
|---|---|---|
| C01 | Coconut maturity classification using fuzzy/deep learning and image features is established; 2024 work reports Mask R-CNN and 10,000 images. Recent 2025 work reports transfer-learning maturity classes. | Keep the canonical target strictly as four externally observable appearance groups, not maturity/quality. Novelty cannot be “automatic coconut classification” alone. Need a defensible task definition, controlled nuisance factors, abstention near deterministic class boundaries, and evidence that this is not relabelled maturity grading. |
| C02 | A 2025 review of fruit 3D reconstruction identifies occlusion, illumination, real-time orchard perception, and efficiency as continuing challenges. | Generic multi-view fruit reconstruction is not novel. Need a precise contribution such as calibrated uncertainty/visibility-aware reconstruction under controlled occlusion, with strong geometry baselines and a clear orchard-operational gap. |
| S01 | 2023 quadruped research already fuses IMU, LiDAR, camera and leg odometry, models slope/roughness/height/stiffness, and validates traversability mapping in simulation and experiments. 2025 work addresses high-slope adaptation. | Generic robot-conditioned traversability with slope/roughness is crowded. A contribution must go beyond thresholding terrain features: e.g. uncertainty-calibrated, robot-configuration-conditioned risk with friction/clearance and explicit false-safe analysis. |
| S02 | 2024 vibration SHM research already addresses sensor fault diagnosis under ambient excitation and raw vibration responses; 2025 work explores vibration source sensing on quadruped legs. | Generic vibration anomaly detection or sensor-fault detection is insufficient. Must demonstrate source attribution between terrain excitation and robot-origin faults under synchronized dynamics, with controlled counterfactuals and sensor-fault abstention. |
| H01 | Wi-Fi CSI room-level occupancy in multi-zone residential settings was experimentally studied in 2025; radar occupancy estimation also exists. Privacy-preserving wireless sensing and privacy risks are active topics. | Identity-free occupancy alone is not novel. Avoid any persistent device/user identity features. Need a rigorous privacy threat model plus room/zone transfer, sensor-fault abstention, and explicit leakage tests; compare Wi-Fi/radar/motion/thermal alternatives. |
| H02 | No sufficiently focused result was captured in this rapid scan. | G1 remains unassessed. Search home smoke, water-leak, electrical, gas and temperature sensor fusion, fault diagnosis, stale-data handling, and evidence/abstention literature separately. |
| N01 | No sufficiently focused result was captured in this rapid scan. | G1 remains unassessed. Search luggage/suitcase IMU event recognition, impact exposure, package handling, wearable activity recognition, and temporal event reconstruction. |
| N02 | 2025 work compares RC and reduced-order learned thermal models for CPU thermal-aware scheduling; embedded thermal soft-sensor and fan-control work is also established. | Thermal RC residuals and energy-aware fan control are not novel by themselves. The luggage/mobile-edge-AI context alone is not enough. Need a clear new method or operating regime, such as online parameter drift/identifiability under variable payload/ambient and fault-aware residual separation, with rigorous baselines. Novelty HOLD. |
| V01 | 2025 work estimates urban flood depth from surveillance cameras, LiDAR-derived DEM projection and synthetic flood extents, reporting centimetre-scale errors for deeper water. Adverse-weather radar-camera fusion is also established. | Road/water hazard perception is crowded. Must distinguish vehicle-centric road-water geometry, motion/ego-state effects, visibility, friction and uncertainty; avoid claiming flood depth estimation alone is novel. |
| V02 | 2025 probabilistic temporal multimodal transformers already address calibrated uncertainty for autonomous-driving safety monitoring. Recent reviews emphasize timestamp drift, sensor corruption, graceful degradation and uncertainty. | Asynchronous fusion and uncertainty alone are not novel. Need a narrower measurable gap: calibrated risk under realistic sensor-age/skew faults, false-confidence control and explicit abstention compared with temporal fusion baselines. |
| M01 | 2025 research estimates urban flood depth using camera calibration and LiDAR DEM projection. | Rider-view flood depth alone is not novel. The two-wheel mobility hazard envelope must be explicit and scientifically justified; no safe-riding claims from synthetic thresholds. |
| M02 | This rapid scan did not identify the closest motorcycle stability/fault-diagnosis literature. | G1 remains unassessed. Search motorcycle lean/yaw dynamics, friction estimation, IMU/wheel-speed fault diagnosis, stability-control observers and anomaly detection before selecting a contribution. |

## Selected references discovered

1. Kang et al. (2023), “State estimation and traversability map construction method of a quadruped robot on soft uneven terrain,” *Journal of Field Robotics*. DOI: https://doi.org/10.1002/rob.22175
2. “Process, challenges and solutions of fruit 3D reconstruction: A review” (2025), *Computers and Electronics in Agriculture*. https://www.sciencedirect.com/science/article/pii/S0168169925011743
3. “Implementing Wi-Fi CSI-based room-level occupancy Estimation: an experimental study in multi-zone residential environments” (2025), *Journal of Building Engineering*. DOI: https://doi.org/10.1016/j.jobe.2025.113155
4. “Building occupancy estimation using single channel CW radar and deep learning” (2025), *Scientific Reports*. https://www.nature.com/articles/s41598-025-95752-x
5. “Integrated fuzzy and deep learning model for identification of coconut maturity without human intervention” (2024), *Neural Computing and Applications*. https://www.amrita.edu/publication/integrated-fuzzy-and-deep-learning-model-for-identification-of-coconut-maturity-without-human-intervention/
6. “Coconut Maturity Level Classification using Image Preprocessing and Deep Transfer Learning” (2025), RIVF conference. DOI: https://doi.org/10.1109/rivf68649.2025.11365215
7. “Data-driven sensor fault diagnosis for vibration-based structural health monitoring under ambient excitation” (2024), *Measurement*. DOI: https://doi.org/10.1016/j.measurement.2024.115232
8. “Depth estimation in urban flooding using surveillance cameras and high-resolution LiDAR data” (2025), *Environmental Modelling & Software*. DOI: https://doi.org/10.1016/j.envsoft.2025.106572
9. “Temporal Multimodal Probabilistic Transformers for Safety Monitoring in Autonomous Driving Systems” (2025), PMLR 266:535–554. https://proceedings.mlr.press/v266/ahmed25a
10. “Regulating CPU temperature with thermal-aware scheduling using a reduced order learning thermal model” (2025), *Future Generation Computer Systems*. DOI: https://doi.org/10.1016/j.future.2024.107687
11. “A Review of Multi-Sensor Fusion in Autonomous Driving” (2025), *Sensors*. https://www.mdpi.com/1424-8220/25/19/6033

## Immediate decisions

- Do not submit any of the 12 topics on the basis of this scan.
- Do not state novelty for any topic. G1 remains HOLD for all 12.
- Prioritize deeper claim-level reviews for C01, C02, S01, H01, N02, V01, and V02 because direct prior-art signals already exist.
- Complete targeted searches for H02, N01, and M02 before drafting claims.
- For all topics, define the closest 5–10 papers/patents, exact overlap matrix (task, input, GT, method, evaluation, deployment assumptions), and a falsifiable distinction.
- If no defensible gap remains after the full review, reject or redesign the topic rather than manufacture novelty.

## Evidence boundary

This rapid scan is a discovery artifact, not a PRISMA review, exhaustive bibliometric search, patent landscape, independent verification of reported results, or novelty opinion. Search-result snippets may omit methodological detail. Verify each primary paper, its references, corrections, publication venue, data/code availability, and exact claims before using it in a manuscript.


## Targeted follow-up: H02, N01, M02 (21 December 2026)

The following sources narrow the previously unfilled search areas. They increase the prior-art burden; they do not establish novelty.

### H02 — multimodal home hazard evidence and sensor faults
- A 2026 review of multimodal hazard detection and risk assessment discusses the trade-offs between data-, feature- and decision-level fusion, with synchronization, calibration, sensor failure and uncertainty as persistent issues: https://link.springer.com/article/10.1007/s44443-026-01269-2
- A 2023 Bayesian uncertainty method addresses fault diagnosis of intelligent IoT instruments: https://doi.org/10.3390/app13095380
- A 2026 smart-home sensor benchmark/fault-diagnosis study explicitly covers occupancy/sensor faults, calibration and leakage auditing: https://www.mdpi.com/1424-8220/26/16/5025
- Implication: broad "multimodal home hazard detection" or "fault-aware fusion" is too broad to claim. H02 needs hazard-family-specific observability analysis, explicit sensor-age/fault mechanisms, evidence sufficiency/UNKNOWN policy, and tests that distinguish true hazard absence from unavailable evidence. Verify the 2026 source and its publication metadata carefully before relying on it.

### N01 — luggage handling-event reconstruction
- The current targeted search did not identify a sufficiently close, high-confidence luggage-specific primary study. Adjacent work in inertial activity recognition and package/parcel handling must be searched systematically.
- Implication: do not treat the absence of a retrieved luggage-specific paper as a novelty gap. Search suitcase/luggage IMU, package handling, impact monitoring, event segmentation, temporal localization, and human activity recognition; include patents and commercial tracking/condition-monitoring systems.

### M02 — two-wheel stability and sensor faults
- A 2023 IEEE paper estimates motorcycle longitudinal/lateral states using an Unscented Kalman Filter and IMU/wheel encoders under noisy sensors, model mismatch and unknown initial conditions: https://doi.org/10.1109/MetroAutomotive57488.2023.10219133
- Motorcycle roll-angle estimation using inertial measurements and wheel speed is established: https://www.mdpi.com/1424-8220/21/19/6626
- A 2022 two-wheeled single-track vehicle study estimates yaw rate and roll angle with a Kalman filter and IMU measurements: https://www.mdpi.com/1424-8220/22/22/8991
- A 2026 lean-angle estimation study discusses inertial drift and sensor non-idealities: https://doi.org/10.1080/00423114.2026.2682933
- Implication: M02 cannot claim generic IMU/wheel-speed stability estimation or Kalman filtering. A potential gap must be narrowly tested around distinguishing actual stability anomalies from sensor faults under explicit friction/model mismatch, with abstention when observability is insufficient.

## Updated G1 disposition
- H02: prior-art signals found; G1 HOLD pending exact hazard-family and evidence-sufficiency comparison.
- N01: closest-prior-art search incomplete; G1 HOLD (no novelty inference from search absence).
- M02: strong adjacent prior art found; G1 HOLD pending fault-vs-dynamics distinction review.
