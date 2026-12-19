# PUI89 12-topic parallel novelty screen — Wave 01

**Date:** 20 December 2026  
**Status:** PRELIMINARY DESK SCREEN ONLY — NOT A NOVELTY OPINION, NOT LEGAL ADVICE, NOT PATENT CLEARANCE  
**Scope:** Targeted scholarly/web/patent discovery using canonical topic titles and adjacent technical terms. This is a triage report, not a comprehensive systematic review. Search absence is not evidence of novelty. Patent claims, families, priority dates, legal status, prosecution history and jurisdictional coverage still require claim-level review.

## Executive result

- No topic is cleared as novel by this wave.
- C02 has the clearest direct prior-art pressure: recent dual-view fruit localization under occlusion, calibration-enhanced multi-view RGB-D localization, and orchard reconstruction under weak co-visibility are already published. Generic multi-view geometry + occlusion handling is not a defensible novelty claim.
- C01 is also crowded: coconut maturity classification/detection has multiple published papers and publicly indexed datasets/models. Keep C01's four observable appearance groups separate from biological maturity claims, but the mere use of a four-class coconut appearance classifier is not novel.
- S01 has adjacent patent disclosure for uncertainty-aware robot traversability using point clouds and synthetic data, plus broad literature defining robot-conditioned traversability. A narrower physical/robot-envelope contribution is needed.
- H01's identity-free depth-based occupancy concept has long-standing prior literature; privacy-by-omission alone is not novel.
- N02's generic fan degradation prediction and thermal residual monitoring are crowded adjacent areas; the exact luggage/edge-AI application is not enough.
- V02 has adjacent patent disclosures for asynchronous multimodal vehicle data, time synchronization, sensor health/fault checks and risk estimation. Claim-level comparison is required.
- S02, H02, N01, V01, M01 and M02 remain INSUFFICIENTLY SCREENED in this wave; no novelty conclusion is permitted.

## Topic-by-topic triage

| Topic | Wave-01 evidence found | Preliminary risk | Required next novelty work |
|---|---|---|---|
| C01 | Coconut maturity classification and detection are established, including a 2021 Biosystems Engineering study, a 2023 deep-learning paper, 2024/2025 public model/dataset projects and a 2026 IEEE paper. | HIGH for generic coconut classification; four appearance groups do not by themselves establish novelty. | Define operational visual groups without maturity/harvest-readiness inference; search claim-level appearance taxonomy, robustness under illumination/viewpoint/background shift, UNKNOWN abstention and deterministic synthetic GT. |
| C02 | 2025 dual-view occlusion-avoidance fruit localization; 2026 calibration-enhanced multi-view RGB-D strawberry localization under occlusion; 2026 orchard reconstruction under weak co-visibility; earlier frustum/point-cloud fruit localization. | VERY HIGH for generic multi-view/occlusion geometry. | Compare exact claims and methods. Candidate differentiation must be more than pinhole projection: e.g. calibrated uncertainty propagation under controlled camera/occluder geometry, explicit observability limits, reproducible counterfactual visibility/geometry evaluation. Do not call Novelty PASS before claim-level review. |
| S01 | Review literature describes traversability as jointly dependent on terrain and robot kinematic/mechanical capability. US patent US20250252306A1 discloses uncertainty-aware robot traversability from point clouds and synthetic data. | HIGH for generic robot-conditioned uncertainty-aware traversability. | Read full patent claims/family; identify a genuinely distinct robot-envelope/terrain interaction model and calibration/coverage contribution. |
| S02 | Search wave did not return enough topic-specific primary sources. | UNKNOWN — NOT SCREENED ENOUGH. | Search vibration source separation, order tracking, terrain excitation models, structural health monitoring, transfer-path analysis and robot fault diagnosis patents/papers. |
| H01 | 2015 Energy and Buildings paper demonstrates occupancy detection using depth data and notes depth is unsuitable for revealing identity. | HIGH for generic identity-free depth occupancy. | Threat-model the actual privacy guarantee; compare privacy leakage, occupancy utility, sensor modalities, re-identification attack surfaces and abstention. Avoid claiming privacy solely because face images are absent. |
| H02 | No sufficiently specific primary source retrieved in this wave. | UNKNOWN — NOT SCREENED ENOUGH. | Search sensor-fault-aware household hazard detection, leak/fire/electrical hazard fusion, false-safe risk, evidence sufficiency and fault-tolerant alarm patents. |
| N01 | No sufficiently specific primary source retrieved in this wave. | UNKNOWN — NOT SCREENED ENOUGH. | Search baggage handling-event recognition, suitcase IMU event segmentation, contact/acoustic sensing, orientation/contact reconstruction and transport damage monitoring patents. |
| N02 | A 2025 Chinese patent record surfaced for cooling-fan performance degradation prediction using a hierarchical residual network. Generic thermal RC residual and fan-control concepts are established engineering methods. | HIGH for generic cooling degradation/residual/fan control. | Review the full patent family/claims; test identifiability against ambient temperature, workload, fan command, blocked airflow, sensor bias and thermal interface changes. Find a distinctive measurement/diagnostic contribution rather than a luggage-specific repackaging. |
| V01 | This wave did not retrieve a sufficiently specific vehicle water-depth perception primary study or patent. | UNKNOWN — NOT SCREENED ENOUGH. | Search road inundation/flood depth estimation, vehicle-mounted camera/radar, tire-water interaction, adverse visibility and automotive hazard datasets/patents. |
| V02 | A patent record surfaced describing multimodal vehicle risk assessment with asynchronous sensor data, time synchronization, sensor-health/fault checks and trajectory risk estimation. | HIGH for generic asynchronous sensor fusion + fault-aware vehicle risk. | Review claims/families; differentiate by calibrated risk/coverage under explicit asynchronous missingness and principled UNKNOWN/abstention, not timestamp sorting alone. |
| M01 | This wave did not retrieve enough rider-view motorcycle/scooter flood-depth measurement sources. | UNKNOWN — NOT SCREENED ENOUGH. | Search rider-view floodwater depth measurement, monocular scale recovery, two-wheel stability/water current hazards and vehicle-specific validation. |
| M02 | Bosch Motorcycle Stability Control publicly describes IMU, front/rear wheel-speed sensing and stability support under braking/cornering. This is strong evidence that two-wheel sensor-based stability estimation/control is established, but not a full novelty comparison for fault-aware anomaly detection. | MEDIUM–HIGH adjacent prior art; exact topic remains insufficiently screened. | Search fault diagnosis under IMU bias/dropout, bicycle/motorcycle dynamics residuals, robust state estimation and fault-aware abstention patents/papers. |

## Key sources discovered

1. C02 — Liu et al., “A new occlusion-avoidance and dual-view fruit localization method with a 6-DoF manipulator for orchard harvesting,” Computers and Electronics in Agriculture (2025), DOI: https://doi.org/10.1016/j.compag.2025.110634
2. C02 — “Calibration-enhanced multi-view RGB-D vision for robust recognition and 3D localization of strawberries under occlusions,” Computers and Electronics in Agriculture (2026), DOI: https://doi.org/10.1016/j.compag.2025.111221
3. C02 — “Surface reconstruction of orchard crops under weak covisibility enhanced by iterative semantic cues and geometric priors,” Computers and Electronics in Agriculture (2026), DOI: https://doi.org/10.1016/j.compag.2026.111989
4. C02 — “Occluded Apple Fruit Detection and Localization with a Frustum-Based Point-Cloud-Processing Approach for Robotic Harvesting,” Remote Sensing (2022): https://www.mdpi.com/2072-4292/14/3/482
5. S01 — US patent US20250252306A1, “System and method for uncertainty-aware traversability estimation with optimum-fidelity scan data”: https://patents.google.com/patent/US20250252306A1/en
6. S01 — “A Review on Traversability Risk Assessments for Autonomous Ground Vehicles: Methods and Metrics,” Sensors (2024): https://www.mdpi.com/1424-8220/24/6/1909
7. H01 — “People occupancy detection and profiling with 3D depth sensors for building energy management,” Energy and Buildings (2015), DOI: https://doi.org/10.1016/j.enbuild.2015.01.043
8. N02 — CN120493214B, “Transformer cooling fan performance prediction method based on hierarchical residual network”: https://eureka.patsnap.com/patent/CN120493214B
9. V02 — CN120558249A, “Automatic driving vehicle motion risk assessment system and method based on multimode trajectory prediction”: https://eureka.patsnap.com/patent/CN120558249A
10. M02 — Bosch Motorcycle Stability Control product/technology description: https://www.bosch-mobility.com/en/solutions/braking-systems/motorcycle-stability-control/
11. C01 — “Detection of maturity stages of coconuts in complex background using Faster R-CNN model,” Biosystems Engineering (2021), DOI: https://doi.org/10.1016/j.biosystemseng.2020.12.002
12. C01 — “Identifying the maturity level of coconuts using deep learning algorithms” (2023): https://www.sciencedirect.com/science/article/abs/pii/S2214785323047326
13. C01 — “Coconut Maturity Level Classification using Image Preprocessing and Deep Transfer Learning,” IEEE Xplore: https://ieeexplore.ieee.org/abstract/document/11365215
14. C01 — “Computer-Vision-Based Detection and Monitoring System for Mature Coconut Fruits…” (2024): https://thesai.org/Downloads/Volume15No11/Paper_75-Computer_Vision_Based_Detection_and_Monitoring_System.pdf

## Gate decision

**G1 Novelty: HOLD for all 12 topics.**  
C01, C02, S01, H01, N02 and V02 receive explicit prior-art risk flags from this initial wave. S02, H02, N01, V01, M01 and M02 require additional targeted searches. No novelty claim is approved, and no patent freedom-to-operate conclusion is made.

## Next execution wave

1. Claim-level patent-family review for C02, S01, N02 and V02.
2. Focused primary-literature/patent searches for S02, H02, N01, V01, M01 and M02.
3. Convert each candidate's novelty proposition into a claim chart: PUI89 element, closest prior-art element, difference, evidence, unresolved overlap.
4. Red-team every novelty proposition before a topic is promoted.
5. Preserve all current topic statuses until evidence is reviewed and recorded.
