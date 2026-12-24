# PUI89 — 6 Products × 12 Research Topics × 12D Coverage Matrix

**Date:** 24 December 2026  
**Authority:** [Canonical 12-Topic Research Registry](../q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md)  
**Framework:** [PUI89 Multi-Dimensional Engineering 12D Standard](PUI89_MULTIDIMENSIONAL_ENGINEERING_12D_STANDARD_V1_2026-12-24.md)  
**Status:** DOCUMENTED / COVERAGE MAP; not implementation or validation evidence.

## 1. Portfolio map

| Product | Product engineering profile | Canonical research topics |
|---|---|---|
| Coconut Harvest AI | [Profile](PUI89_12D_COCONUT_HARVEST_AI_PROFILE_2026-12-24.md) | C01, C02 |
| Sentinel All-Terrain Inspection Robot Dog | [Profile](PUI89_12D_SENTINEL_ROBOT_DOG_PROFILE_2026-12-24.md) | S01, S02 |
| AI HOME | [Profile](PUI89_12D_AI_HOME_PROFILE_2026-12-24.md) | H01, H02 |
| AI NOMAD | [Profile](PUI89_12D_AI_NOMAD_PROFILE_2026-12-24.md) | N01, N02 |
| PUI89 AI Global SUV | [Profile](PUI89_12D_GLOBAL_SUV_PROFILE_2026-12-24.md) | V01, V02 |
| AI Step-Through Scooter | [Profile](PUI89_12D_STEP_THROUGH_SCOOTER_PROFILE_2026-12-24.md) | M01, M02 |

Exactly six products and twelve research topics. Shared AI Core is infrastructure, not a seventh product. Do not create additional topics to fill a matrix.

## 2. Topic-by-topic dimension applicability

Legend: **P** = primary dimension to address; **S** = supporting dimension; **C** = conditional / address when relevant; **—** = not a default requirement (document rationale if a claim depends on it).

| Topic | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | D11 | D12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C01 Coconut appearance groups | S | C | P | S | — | C | — | P | S | C | S | C |
| C02 3D coconut localization | P | S | P | S | C | — | C | P | S | C | S | C |
| S01 Robot-conditioned traversability | P | C | P | P | P | C | S | P | P | C | P | S |
| S02 Terrain vibration vs robot anomalies | C | S | C | P | P | C | P | P | P | C | P | S |
| H01 Identity-free occupancy | C | C | S | P | — | — | P | P | P | C | P | S |
| H02 Fault-aware home hazard evidence | C | S | C | P | S | P | P | P | P | C | P | S |
| N01 Luggage handling-event reconstruction | S | C | P | P | P | C | P | P | S | C | P | P |
| N02 Thermal residual cooling degradation | S | S | P | P | P | P | P | P | S | C | P | P |
| V01 Road/water hazard perception | P | S | P | P | C | C | S | P | P | C | P | S |
| V02 Asynchronous multimodal vehicle risk | C | S | C | P | S | C | P | P | P | C | P | P |
| M01 Rider-view floodwater depth | P | S | P | P | C | C | S | P | P | C | P | S |
| M02 Two-wheel stability anomaly | S | S | P | P | P | C | P | P | P | C | P | P |

Applicability is a planning map. It does not establish that a dimension has been implemented, tested or validated. Topic-specific research scope and GT authority are defined only by the canonical registry and protocols.

## 3. Shared tool candidates by engineering dimension

| Dimension | Candidate free/open-source sources |
|---|---|
| D1–D3 | FreeCAD, Blender, Open3D |
| D2 / D7 | KiCad |
| D3–D4 / D8–D9 | Blender, BlenderProc, Kubric, OpenCV, FFmpeg |
| D4–D5 | Project Chrono, MuJoCo, Gazebo |
| D5–D6 | OpenFOAM; Project Chrono for supported mechanical/thermal use cases |
| D7–D8 | KiCad, ROS 2, Gazebo, OpenCV |
| D9 | Blender/BlenderProc, Gazebo, OpenFOAM, OpenCV |
| D10 | FreeCAD, KiCad; versioned CSV/JSON BOM and inspection records |
| D11 | Deterministic test harnesses, static analysis, fault-injection scripts and threat/hazard registers |
| D12 | Versioned digital-thread records, maintenance schemas, CSV/JSON and reproducible local reports |

Tool choice is conditional on the physical model and question. Do not force CFD, robotics middleware or a complex simulator into topics that do not need it.

## 4. Topic identity, scope and automatic GT

| ID | Canonical scope shorthand | Automatic GT authority (summary only) |
|---|---|---|
| C01 | Automatic coconut observable appearance-group classification | Generator appearance parameters and deterministic appearance-group rules |
| C02 | Occlusion-aware 3D coconut localization and reconstruction | Known 3D geometry/transforms, camera calibration and rendered depth |
| S01 | Robot-conditioned terrain traversability with uncertainty | Terrain mesh/height map, robot configuration and simulator contact/support state |
| S02 | Physics-guided separation of terrain vibration and robot anomalies | Simulator dynamics, contact forces, injected faults and deterministic event rules |
| H01 | Privacy-preserving identity-free occupancy estimation | Simulator occupancy geometry, anonymous agent position and sensor state |
| H02 | Sensor-fault-aware multimodal home hazard evidence | Simulator hazard/event state, physical-source parameters and injected faults |
| N01 | Luggage handling-event reconstruction from multimodal sensors | Rigid-body state, contact events/impulses, sensor transforms and deterministic rules |
| N02 | Thermal-model residual detection of cooling degradation and energy-aware luggage control | Deterministic thermal-network state, heat inputs, boundary conditions and injected cooling faults |
| V01 | Vehicle-centric road and water-hazard perception | Road elevation, water-surface geometry, camera calibration and simulator hazard state |
| V02 | Asynchronous multimodal vehicle risk with fault-aware abstention | Simulator world/vehicle state, timestamps, calibration and injected sensor faults |
| M01 | Rider-view floodwater depth and two-wheel hazard assessment | Road profile/elevation, water-surface geometry and calibrated rider-view camera pose |
| M02 | Physics-guided two-wheel stability anomaly detection under sensor faults | Simulator vehicle/rider state, contact state, inputs, parameters and deterministic instability rules |

N02 remains PROPOSED / DOCUMENTED and NOVELTY HOLD. No topic is cleared for novelty by this matrix.

## 5. Parallel execution contract

- Six product engineering profiles can progress in parallel at the requirements, architecture, CAD and evidence-planning levels.
- Twelve research topics can progress in parallel as separate synthetic/evaluation workstreams after G1/G2 gates.
- Shared tool installation and shared schemas may be reused; topic GT, data splits, test sets, metrics and paper claims remain independent.
- Keep simulator oracle state outside model inputs; audit leakage.
- Record seed, configuration, simulator/tool version, units, coordinate frames, timestamps, hashes and resource use.
- Run CPU-first vertical slices. Do not claim parallel runtime execution unless logs prove it.
- A synthetic pass is not physical validation, safety certification or manufacturing approval.

## 6. Release status

This matrix and the six companion profiles are documentation deliverables. Tool installation, CAD generation, simulation, training, benchmarking, physical validation and factory handoff remain NOT YET VERIFIED until their own evidence is recorded.
