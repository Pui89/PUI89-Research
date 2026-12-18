# PUI89 next-candidate early collision triage — 2026-12-18

Status: **No replacement first-paper candidate is cleared. No Novelty PASS.**

Purpose: implement the quality-over-count policy after H02 was held. This is an early, targeted collision screen of the most plausible remaining canonical candidates, not a systematic review and not a final rejection of every topic.

## Decision rule
A topic may advance to a full G1 appraisal only if its research question can be stated as a testable scientific contribution, the closest prior work can be compared at full-text level, lawful zero-cost data/ground truth is plausible, and the proposed contribution is more than a new application domain, dataset, sensor combination, or model swap.

## Early screen

| Canonical topic | Early collision evidence | Preliminary disposition |
|---|---|---|
| N02 — Privacy-Preserving Context-Aware Travel Environment Perception | 2026 privacy-preserving smart-glasses navigation with on-device VLM processing; 2026 multimodal environmental-perception navigation with VLMs and real-world evaluation; 2026 user-controlled privacy-preserving BLE/surveillance-camera navigation; 2026 wearable camera coverage study for travel hazards. | **HIGH COLLISION / HOLD.** The broad combination of travel context, privacy, environmental perception and navigation is already crowded. A narrower task would need a distinct measurable contribution; do not advance the current title as novel. |
| M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | 2025–2026 work already estimates flood depth from street/traffic images, vehicle geometry, waterlines, synthetic/real vehicle imagery, and maps flood depth to route risk. A 2026 paper uses vehicle imagery and retrieval; another uses traffic images and LiDAR/DEM; another assesses vehicle instability in floodwater. | **VERY HIGH COLLISION / HOLD.** Rider-view and two-wheel dynamics may be a narrower angle, but the current topic combines two crowded problem families. Requires full-text comparison and a distinct two-wheel safety endpoint before any advancement. |
| S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | 2026 quadruped work predicts terrain-robot interaction indicators with uncertainty and validates on simulation/hardware; 2026 capability-aware traversability embeds robot embodiment constraints; 2026 online traversability learns from proprioception and visual experience. | **VERY HIGH COLLISION / HOLD.** Robot-conditioned traversability and uncertainty are directly addressed by recent work. A new robot platform or synthetic benchmark alone is insufficient. |
| V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | 2025–2026 work covers adverse-weather vehicle detection, adaptive multimodal road perception, rainy-road friction/risk maps, road inundation depth and flood-risk assessment from vehicle/traffic imagery. | **VERY HIGH COLLISION / HOLD.** The broad adverse-condition road/water perception formulation is crowded. |
| V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | 2026 work covers asynchronous/incomplete multimodal sensing, multisensor fault diagnosis and resilient reconstruction, sensor-health-aware risk-adaptive safety filtering, and uncertainty-aware multimodal safe control. | **VERY HIGH COLLISION / HOLD.** Asynchrony, sensor faults, uncertainty and risk-aware fallback are individually and jointly active topics. The current title is not a defensible novelty claim. |
| H01 — Privacy-Preserving Identity-Free Occupancy Estimation | 2025–2026 work covers PIR + booking-data occupancy, CO2/environmental occupancy forecasting, edge IR occupancy estimation and privacy-preserving ambient sensing. | **HIGH COLLISION / HOLD.** Identity-free sensing and privacy-preserving occupancy estimation are not novel by themselves. |
| C01/C02, S02, N01, M02 | Prior PUI89 audit records already flag substantial prior-art overlap for C01/C02; S02 and M02 were rejected in their current formulations; N01 was rejected in its current formulation. | **Do not reopen by renaming.** Reopen only if a genuinely different research question and contribution are proposed. |

## Current next-step decision

**Do not appoint N02, M01, S01, V01, V02 or H01 as the first Q1 paper on this evidence.** N02 is not the “winner”; it is simply the next topic screened. All six show substantial early collision risk.

The correct next action is a bounded **research-question discovery pass**, not immediate implementation:
1. Extract the unresolved scientific limitations from the strongest primary papers above.
2. Identify a measurable problem not already solved by their methods or evaluations.
3. Formulate at most three genuinely distinct candidate questions, each with a falsifiable hypothesis and deterministic/physics/simulator ground truth compatible with the no-human-annotation/no-pseudo-label policy.
4. Run full-text G1 collision appraisal only on the strongest candidate.
5. If none survives, report **NO QUALIFIED FIRST-PAPER CANDIDATE** and stop; do not force a topic count.

## Selected source records for this early screen

### N02 / privacy-preserving travel perception
- Lin et al. (2026), *Multimodal Navigation System for Visually Impaired Users Using Environmental Perception and Vision-Language Models*, Sensors 26(10), 3045. https://doi.org/10.3390/s26103045
- Götzelmann et al. (2026), *Privacy-Preserving Smart Glasses Navigation Through VLM Fine-Tuning for People with Visual Impairments*, Electronics 15(14), 3223. https://doi.org/10.3390/electronics15143223
- Sou & Huang (2026), *BLE and surveillance camera-based navigation system for visually impaired people*, Multimedia Tools and Applications. https://doi.org/10.1007/s11042-026-21198-6
- Li et al. (2026), *Camera Configuration for Wearable Electronic Travel Aids Supporting Urban Mobility of Visually Impaired People*, Sensors 26(18), 5841. https://doi.org/10.3390/s26185841

### M01 / flood depth and two-wheel hazards
- Chen et al. (2026), *Flood depth estimation using images of vehicles: A new image retrieval framework with annotated datasets*. https://doi.org/10.1016/j.ijdrr.2026.106541
- Qin et al. (2026), *Utilization of traffic images for accurate and realtime flood depth measurement in complex urban environments*. https://doi.org/10.1016/j.jhydrol.2026.135553
- Ampofo et al. (2026), *Vehicle Geometry-Aware Flooding Depth Estimation from Traffic Images*. https://doi.org/10.1109/ACCESS.2026.3746267
- Amellah (2026), *A New Semi-Empirical Model to Predict Vehicle Instability in Urban Flooding*. https://doi.org/10.3390/w18010080
- Notarangelo et al. (2025), *STURM-FloodDepth*. https://doi.org/10.1016/j.geomat.2025.100061

### S01 / robot-conditioned traversability
- Bricarello et al. (2026), *Experience-Driven Continual Learning of Terrain Traversability for Quadruped Robots*. https://arxiv.org/abs/2609.39755
- Capezzuto et al. (2026), *Towards Capability-Aware Traversability Navigation for Unstructured Environments*. https://arxiv.org/abs/2607.20679
- Hindel et al. (2026), *Self-Supervised Online Robot-Agnostic Traversability Estimation for Open-World Environments*. https://arxiv.org/abs/2605.28442

### V01 / adverse road and water perception
- Feng et al. (2025), *A review of research on vehicle detection in adverse weather environments*. https://doi.org/10.1016/j.jtte.2025.06.001
- Wei et al. (2026), *Multimodal road perception with illumination adaptation in autonomous vehicles*. https://doi.org/10.1038/s41598-025-31173-0
- Yang et al. (2026), *Multi-factor coupled friction coefficient map spatiotemporal modeling and driving risk fusion for rainy roads*. https://doi.org/10.1016/j.aap.2025.108313

### V02 / sensor fault and asynchronous risk
- Lu et al. (2026), *Distributed State Estimation and Fault-Resilient Strategy for Safe Autonomous Driving under Multisensor Faults*. https://doi.org/10.1109/JSYST.2026.3720665
- Ma et al. (2026), *Sensor-Health- and Belief-Aware Risk-Adaptive High-Order Control Barrier Function Safety Filtering for Dynamic Obstacle Avoidance*. https://doi.org/10.3390/technologies14050310
- *Risk aware safe control with multi-modal sensing for dynamic obstacle avoidance* (2026). https://doi.org/10.1016/j.conengprac.2026.107114

### H01 / privacy-preserving occupancy
- *Non-invasive occupancy estimation and space utilization in smart buildings: Leveraging machine learning with PIR sensors and booking data* (2025). https://doi.org/10.1016/j.iot.2025.101777
- *A privacy-friendly approach for accurate indoor occupancy forecasting through environmental sensing and optimized sensor placement* (2025). https://doi.org/10.1016/j.buildenv.2025.113671
- *Edge-Deployed Infrared-Based Occupancy Estimation for Privacy-Preserving Smart Environments* (2026). https://doi.org/10.1109/ICCECE69715.2026.11492835

## Evidence boundary
- Search-result/abstract-level screening only for the cited candidates; full-text appraisal has not been completed for these new candidates.
- No candidate has Novelty PASS.
- No data have been downloaded or rights-approved.
- No labels, code, models, training, experiments or validation have been implemented.
- This document records a screening decision and next research gate only.
