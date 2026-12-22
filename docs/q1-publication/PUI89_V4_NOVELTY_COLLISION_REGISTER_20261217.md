# PUI89 V4 — Novelty Collision and Literature Gap Register
**Date:** 17 December 2026  
**Status:** INTERNAL DESIGN REVIEW — NOT a completed systematic literature review and NOT proof of novelty.

## 1. Collision review method

A topic is not distinct merely because it uses a different product name, dataset, sensor or model. Compare each pair on:
1. Target variable / operational definition.
2. Research question and falsifiable hypothesis.
3. Automatic ground-truth mechanism.
4. Proposed method or system property.
5. Counterfactual intervention.
6. Primary failure mode and safety/privacy constraint.
7. Evaluation protocol and intended contribution.

A collision is **HIGH** if the same target, method and claimed contribution are substantially duplicated; **MEDIUM** if infrastructure or metrics overlap but the target/contribution differs; **LOW** if the target and primary scientific question are distinct. This is a design-level collision screen only.

## 2. Topic fingerprints

| Topic | Target / unit of analysis | Distinct scientific question | GT anchor | Primary failure studied |
|---|---|---|---|---|
| C01 | Observable coconut appearance group per fruit/view | Invariance to visual nuisance factors without biological claims | Procedural appearance/material state | Confident misclassification under visual shift |
| C02 | 3D fruit location per view/scene | Multi-view geometry under occlusion | Mesh transform + camera/depth geometry | Incorrect 3D position / overconfidence |
| S01 | Robot-configuration-specific traversability per terrain patch | Whether terrain is traversable for a declared robot/gait | Terrain geometry + simulated contacts/configuration | False-safe terrain |
| S02 | Robot anomaly event over time | Separate environmental excitation from robot/system fault | Dynamics/contact/actuator state + injected fault | Missed fault / wrong cause |
| H01 | Identity-free occupancy/environment state per room-time window | Privacy-utility trade-off for occupancy | Simulated occupancy geometry and sensor states | Identity leakage / missed occupancy |
| H02 | Home hazard state per event window | Distinguish hazard evidence from sensor fault/contradiction | Simulated hazard state + sensor fault injection | Missed hazard / unsupported alert |
| N01 | Luggage handling impact event per episode | Infer handling exposure without asserting physical damage | Rigid-body collision/impact state | False damage claim / missed impact |
| N02 | Travel obstacle/free-space state per frame/trajectory | Privacy-minimized context and dynamic obstacle prediction | Scene geometry + obstacle trajectories | Collision / identity leakage |
| V01 | Road-water hazard and depth per road location | Water-road geometry under weather variation | Road elevation + water surface | False-safe water hazard |
| V02 | Vehicle risk state per timestamp | Asynchronous fusion and propagated uncertainty | Synchronized simulator state + injected timing faults | High-confidence risk from misaligned sensors |
| M01 | Flood depth / two-wheel hazard per road sample | Water depth relative to road reference and two-wheel envelope | Road profile + water surface | Incorrect depth / false-safe flood decision |
| M02 | Two-wheel dynamic state/instability per time horizon | Hybrid physics-temporal prediction under parameter shift | Vehicle dynamics state + declared parameters | Missed instability / out-of-envelope acceptance |

## 3. Pairwise collision findings

| Pair / cluster | Collision | Reason and required boundary |
|---|---|---|
| C01 vs C02 | LOW | Appearance categorization vs 3D geometric localization; do not claim C01 estimates location or maturity. |
| S01 vs S02 | MEDIUM | Both use terrain and physics; S01 predicts terrain/robot traversability, S02 diagnoses temporal robot-system anomalies. Keep targets and GT separate. |
| H01 vs N02 | MEDIUM | Both require privacy-aware perception; H01 estimates room occupancy, N02 estimates mobile free-space/dynamic obstacles. Threat models and outputs must differ. |
| H01 vs H02 | LOW | Occupancy/privacy state vs hazard/fault evidence. Occupancy must not be presented as a hazard label. |
| H02 vs V02 | MEDIUM | Both fuse sensors and handle faults; H02 is event-centric home hazard reasoning, V02 is timestamp-aware vehicle risk estimation. |
| V01 vs M01 | HIGH | Both estimate road-water hazards. Differentiate V01 as four-wheel all-weather road/water scene perception; M01 as rider-view water depth relative to local road profile and two-wheel-specific hazard envelope. A shared flood benchmark alone is not a separate contribution. |
| V02 vs S02 | MEDIUM | Both use temporal multimodal/fault reasoning; V02 handles cross-modal vehicle risk and timing, S02 separates robot terrain excitation from system faults. |
| M01 vs M02 | LOW | Flood geometry hazard vs vehicle dynamic stability; no claim that depth alone predicts stability. |
| N01 vs N02 | LOW | Luggage impact history vs surrounding travel scene perception. |
| C02 vs N02 | MEDIUM | Both may use geometry/obstacle perception; C02 is object-centric fruit 3D localization, N02 is free-space and moving-obstacle scene understanding. |

## 4. Required de-collision actions

- V01/M01: use different viewpoints, GT targets, intervention factors and primary outcomes. V01 emphasizes road-water/weather perception; M01 emphasizes local depth relative to road geometry and two-wheel-specific hazard envelope. If the experiments cannot demonstrate this separation, merge or narrow one topic rather than claim two independent papers.
- S01/S02: S01 output is traversability conditioned on robot/gait; S02 output is anomaly cause/state over time. Do not reuse the same label as both.
- H01/N02: define separate privacy threat models, data flows, output schemas and attacker tests.
- H02/V02: separate hazard-event semantics from vehicle risk-state estimation; share a fault-injection utility only.
- C02/N02: separate object-level 3D localization from navigable free-space/dynamic obstacles.

## 5. Literature review required before novelty claims

For each topic, collect at least:
- Foundational task papers and recent state-of-the-art papers.
- Closest method papers, including non-AI and physics-based baselines.
- Relevant benchmarks/datasets and their license/label limitations.
- Closest work sharing the exact target and intervention.
- Evidence of what is genuinely missing, not merely what a paper did not mention.

Search terms should combine task + novelty mechanism + evaluation setting. Examples:
- C01: coconut appearance classification; domain generalization; counterfactual illumination; open-set recognition; multi-view consistency.
- C02: fruit 3D localization; occlusion-aware multi-view reconstruction; uncertainty calibration; synthetic geometry supervision.
- S01: quadruped terrain traversability; contact-aware terrain assessment; robot-conditioned traversability; sim-to-real uncertainty.
- S02: legged robot vibration anomaly; terrain disturbance rejection; fault diagnosis; causal intervention.
- H01: privacy-preserving occupancy sensing; identity leakage; sensor minimization; privacy-utility frontier.
- H02: smart-home hazard detection; sensor fault diagnosis; evidence fusion; selective prediction.
- N01: luggage impact monitoring; impact event reconstruction; damage-risk inference; inertial sensing.
- N02: privacy-preserving mobile robot perception; dynamic obstacle prediction; free-space estimation; visual privacy.
- V01: road-water perception; flood depth estimation; all-weather road scene understanding; water-road geometry.
- V02: asynchronous multimodal sensor fusion; uncertainty propagation; fault-aware vehicle risk estimation.
- M01: motorcycle flooded-road depth estimation; water-road geometry; two-wheel flood risk; uncertainty under reflections.
- M02: two-wheeler stability prediction; physics-informed dynamics; parameter uncertainty; sensor fault diagnosis.

## 6. Publication decision

Current outcome: 10 pairs/clusters have LOW or MEDIUM design-level overlap; V01/M01 is HIGH and must be explicitly separated. These ratings are not literature-derived. No topic may be called novel, first, state-of-the-art or publication-ready until a sourced literature matrix and comparative experiments support that wording.

Review record fields: citation/DOI, year, task, input, target, GT, method, dataset/license, metrics, limitations supported by text, similarity to PUI89 topic, and remaining defensible gap.
