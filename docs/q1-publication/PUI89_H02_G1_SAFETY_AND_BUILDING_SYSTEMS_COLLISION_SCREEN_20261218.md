# PUI89 — H02 G1 Safety and Building Systems Collision Screen

**Date:** 18 December 2026  
**Status:** TARGETED PRIMARY-SOURCE SCREEN — G1 HOLD / VERY HIGH COLLISION RISK  
**Parent:** H02 G1 literature checkpoint, full-text appraisal and secondary collision screen  
**Scope:** Additional primary-source inspection across fire-risk systems, building sensor diagnosis, risk evaluation, common-cause failure analysis and selective decisions. This is not a systematic review or novelty pass.

## 1. Decision update

H02 remains **HOLD** and its broad formulation is now assessed as **VERY HIGH COLLISION RISK**.

The strongest new collision is Desikan et al. (2025): a 28-page open-access paper directly combines faulty multi-sensor data, fire-risk prediction, anomaly detection, dynamic sensor reliability/belief updates, uncertainty handling and Dempster–Shafer evidence fusion. Its application is industrial oil-and-gas IIoT rather than a home, but the proposed H02's broad technical ingredients are already present together in a fire-risk task.

Other primary-source evidence shows:
- multi-sensor fault detection/correction for indoor air-quality monitoring in smart buildings (2024);
- risk evaluation of classification decisions under sensor degradation/failure, including generated fault data and simulated decision-making (2024);
- cost-sensitive accident decisions with explicit abstention as a third action (2026);
- formal common-cause failure treatment for multi-sensor safety-instrumented architectures (2023);
- systematic review of compound/common-cause sensor degradation, sensor health vs task confidence, evidence dependencies and conservative fallback (2026).

The remaining distinction cannot be merely “home instead of industry”, “AI instead of rules”, “common-cause instead of independent faults”, or “add abstention”. Each is either known or too weak alone.

## 2. Primary-source appraisal

| Work | Inspection level | Directly established contribution | H02 consequence |
|---|---|---|---|
| Desikan et al. (2025), “Hybrid Machine Learning-Based Fault-Tolerant Sensor Data Fusion and Anomaly Detection for Fire Risk Mitigation in IIoT Environment,” Sensors 25(7), 2146, DOI 10.3390/s25072146 | Open 28-page publisher full text inspected: abstract, introduction, contribution, related work, architecture and methods sections. | Fire-risk prediction with RGB/IR, smoke, gas and flame sensors; anomaly/fault preprocessing for noise, missing values, outliers and drift; reliability-conditioned probabilistic adjustment; dynamic sensor trust/belief updates; uncertainty and Dempster–Shafer fusion of conflicting inputs. | **Very direct technical collision** with generic fire/hazard + faulty sensors + reliability-aware fusion + uncertainty/evidence assessment. Need inspect all results and limitations before claiming exact performance equivalence; application domain differs. |
| Tariq et al. (2024), “Multi-sensor fault detection and correction for automated IAQ monitoring in smart buildings through attention-aware autoencoders with spatial prediction module,” Journal of Building Engineering 110573, DOI 10.1016/j.jobe.2024.110573 | Publisher abstract and highlights. | Multi-sensor fault detection and correction for smart-building indoor-air-quality monitoring; explicitly addresses multiple sensor failures using attention-based denoising and spatial prediction. | Direct domain collision with smart-building sensor-fault diagnosis; not shown to make hazard decisions. Full text required for exact fault and evaluation details. |
| “A Risk Evaluation Framework in System Control Subject to Sensor Degradation and Failure,” Sensors 24(5), 1550 (2024) | Open full-text abstract and method overview surfaced. | Risk assessment for classification decisions under sensor degradation/failure; workflow includes fault-free and faulty data collection, fault-data generation, simulated decisions, risk identification, quantitative assessment and risk prediction; case study in access control. | Collides with a broad claim that a new contribution is to quantify decision risk under sensor degradation using generated faults and simulated evaluation. Exact multi-sensor/common-cause scope needs full-text appraisal. |
| “Cost-Aware Conformal Learning for Reliable Accident Detection Under Exchangeability Violations,” Sensors 26(22), 7125 (2026) | Open publisher full-text sections surfaced, including cost-sensitive decision and abstention formulation. | Safety-oriented accident detection uses three actions: declare accident, declare normal, or abstain; costs distinguish false positives, false negatives and abstention; also studies cost-sensitive class-conditional miscoverage. | Three-way operational decision / abstention and asymmetric safety costs are not novel by themselves. Need compare its sensor-fault assumptions and dependence model. |
| “Evaluation of the Impact of Diagnostic Coverage and Common Cause Failures on Multi-Sensor Architectures in SIS Design,” IEEE CiSt 2023, DOI 10.1109/CiSt56084.2023.10409966 | IEEE abstract. | Multi-sensor safety-instrumented architectures explicitly evaluate diagnostic coverage, redundancy, interdependency and common-cause failures using IEC 61508-related PFH/fault-tolerance calculations. | Common-cause multi-sensor failure modelling and safety-risk evaluation are established outside ML. H02 cannot claim these concepts as new. |
| Keleti (2026), PRISMA review “From Modality Performance to Graceful Degradation,” Sensors 26(16), 5316, DOI 10.3390/s26165316 | Open 57-page review inspected: abstract, introduction and common-cause / degradation sections. Review reports 65 primary studies from 2,143 records. | Covers compound degradation, common-cause dependencies, health-conditioned fusion, task confidence, residual observability, uncertainty and conservative operation; explicitly recommends dependency matrices and common-cause analysis. | Establishes a mature cross-domain body of work and supplies a citation-chain map. Its primary studies must be mined; the review itself does not prove an equivalent H02 hazard-state policy. |

## 3. Updated collision map

| H02 idea | Current assessment |
|---|---|
| Fire/hazard detection from multiple sensors | COLLISION |
| Fire/hazard detection with faulty/noisy/missing/drifting sensors | COLLISION |
| Reliability-weighted or trust-weighted evidence fusion | COLLISION |
| Uncertainty-aware / Dempster–Shafer fire evidence fusion | COLLISION |
| Smart-building multi-sensor fault diagnosis/correction | COLLISION |
| Generated sensor faults and quantitative decision-risk evaluation | COLLISION |
| Three-action output including abstention | COLLISION |
| Common-cause failures in redundant multi-sensor safety systems | COLLISION |
| Sensor-health/task-confidence separation and conservative fallback | COLLISION / MATURE CROSS-DOMAIN PRIOR ART |
| Joint hazard-state and sensor-fault-state evaluator with held-out common-cause combinations, operational hazard decisions and jointly reported missed-hazard / unsupported-alert / risk-coverage metrics | UNRESOLVED — not yet a novelty claim |

## 4. What could still be different — narrowly and conditionally

A potentially distinguishable contribution would have to be a **specific benchmark and decision-policy evaluation**, not a new fusion architecture:

1. Separate evaluator-only physical hazard truth from evaluator-only per-sensor fault cause/severity; neither is leaked into model input.
2. Explicitly distinguish common-cause failures from independent faults and encode dependency mechanisms (shared power, timebase, network, environment, sensor placement/aperture, calibration).
3. Compare a fixed operational decision policy and strong existing baselines under held-out combinations of hazard × fault cause × severity × layout.
4. Report missed-hazard risk, unsupported-alert risk, abstention coverage and conditional risk at fixed coverage together, with predeclared asymmetric costs.
5. Demonstrate that this joint evaluation reveals a failure mode or decision trade-off not already reported by the cited primary works.
6. Release reproducible simulator equations, seeds, episode-level splits and evaluator/input separation.

This list is a falsifiable research hypothesis only. Combining known elements, changing the domain, or making a larger synthetic dataset is not sufficient for novelty.

## 5. Stop rule to prevent endless auditing

Before any implementation:
- Read full results/limitations of Desikan et al. and the 2024 building IAQ fault paper.
- Read full method and experiment details of the 2024 risk-evaluation paper and 2026 cost-aware conformal accident paper.
- Mine the 2026 systematic review's appendix/reference matrix for primary studies on common-cause failures, health-conditioned decision policies and minimum-risk fallback.
- Compare the exact H02 joint-evaluation hypothesis against those studies.

**Stop condition:** If the cited primary literature already reports the same separation of hazard truth and sensor-fault truth, common-cause test matrix, three-way decision policy and joint risk/coverage endpoints, **REJECT H02 as the first-paper direction**. Do not keep renaming the same idea. If one material component is absent, only then assess whether the difference is scientifically consequential and reproducible.

## 6. Gate status

| Gate | Status |
|---|---|
| G1 — Novelty | **VERY HIGH COLLISION RISK / HOLD** |
| G2 — Rights | HOLD — no dataset/model approved |
| G3 — Ground truth | PROPOSED — not implemented |
| G4 — Protocol | NOT FROZEN |
| G5 — Experiments | NOT RUN |
| G6 — Independent validation | NOT RUN |
| G7 — Journal fit | NOT ASSESSED |

## 7. Sources

- Desikan et al. (2025), full text: https://www.mdpi.com/1424-8220/25/7/2146
- Tariq et al. (2024), publisher record: https://www.sciencedirect.com/science/article/pii/S2352710224021417
- Risk evaluation under sensor degradation/failure (2024): https://pmc.ncbi.nlm.nih.gov/articles/PMC10934754/
- Cost-aware conformal accident detection (2026): https://www.mdpi.com/1424-8220/26/22/7125
- Common-cause failures in multi-sensor SIS (2023): https://ieeexplore.ieee.org/abstract/document/10409966
- Keleti (2026), systematic review: https://www.mdpi.com/1424-8220/26/16/5316

**Decision:** H02 remains HOLD; broad formulation is VERY HIGH COLLISION RISK. No Novelty PASS. No implementation, download, training, experiment, Actions or merge.
