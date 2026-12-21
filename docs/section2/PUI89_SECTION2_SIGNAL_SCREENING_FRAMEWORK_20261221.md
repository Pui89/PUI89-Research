# PUI89 Section 2 — Signal Research Screening Framework
Date: 2026-12-21
Status: DOCUMENTED / INITIAL ENGINEERING SCREEN ONLY
Branch: research/section2-signal-screening-20261221

## Approved section identity
**PUI89 Camera-Free Physical Intelligence & Material Intelligence**

Purpose: infer physical objects, materials, contact states, occupancy, environmental conditions and equipment/road states from measurable non-camera signals. Every output must carry evidence, uncertainty and an UNKNOWN/abstain state when observability or signal quality is insufficient.

## Operating principles
- Research sensing methods broadly; current product framing and examples are civilian: agriculture, homes, accessibility, mobility, luggage, infrastructure and industrial safety.
- Do not frame the work as military, battlefield, targeting, tactical surveillance or weapon applications.
- A sensor modality is not itself a research contribution. Each topic needs a precise observable, measurable ground truth, baseline, ablation and uncertainty evaluation.
- No human annotation, manual label correction or AI pseudo-labels.
- Permitted ground truth: simulator state, deterministic geometry, physics, calibrated sensor measurements, controlled material properties, instrument metadata and traceable physical measurements. Keep synthetic and physical ground truth separate.
- Predictions are never ground truth. Unsupported states are UNKNOWN.
- No dataset is approved until provenance, privacy, commercial-use rights and AI-training rights are checked at file level.
- This document is a screening plan, not evidence of dataset acquisition, implementation, training, testing, validation or Q1 novelty.

## Canonical 12-topic screening matrix

| ID | Canonical topic | Candidate signal evidence | Measurable target / automatic ground truth | Initial technical risk |
|---|---|---|---|---|
| CH01 | Camera-Free Coconut and Orchard Object Detection | mmWave/FMCW radar, ultrasonic, acoustic, vibration | Radar range-Doppler/point geometry; controlled object position and dimensions; simulator geometry | Radar/ultrasonic resolution and orchard clutter; distinguish detection from biological maturity |
| CH02 | Multimodal Material, Geometry and Contact-State Estimation | acoustic response, vibration, force/contact, capacitive/inductive where suitable | Known material specimens, measured geometry, applied force and contact state, calibrated excitation | Material classes may be confounded by geometry, moisture, mounting and excitation |
| SE01 | Camera-Free Terrain and Obstacle Material Perception | radar, acoustic/ultrasonic, vibration, IMU, depth/LiDAR only as separate non-camera range sensors | Terrain geometry, obstacle dimensions, measured surface properties, robot pose and contact observations | Sensor-to-ground-truth alignment and transfer from synthetic to physical terrain |
| SE02 | Physics-Guided Terrain and Robot Anomaly Separation | chassis/leg IMU, motor current, joint torque, foot force, vibration, acoustic | Simulator dynamics and injected fault parameters; synchronized physical telemetry if available | Separating terrain-induced response from robot faults; confounding and identifiability |
| HM01 | Privacy-Preserving Camera-Free Occupancy and Object Separation | Wi-Fi CSI/RF, UWB, mmWave radar | Controlled occupancy states and instrumented ground-truth zones; no identity labels | Multipath, room dependence, privacy and cross-room generalization |
| HM02 | Multimodal Household Material and Hazard-State Estimation | thermal, acoustic, vibration, humidity, electrical and water-leak sensors | Calibrated temperature/humidity, known leak/electrical test states, controlled material samples | Safety-critical false negatives; modality-specific calibration |
| NM01 | Camera-Free Luggage Handling and Object-State Reconstruction | IMU, force/pressure, acoustic, vibration, UWB | Known packed-object geometry/mass and scripted handling states; instrumented motion | Internal object state may not be observable uniquely; keep UNKNOWN where ambiguous |
| NM02 | Multimodal Luggage Material and Condition Estimation | vibration, acoustic, temperature/humidity, force/pressure | Known material/cushion specimens, controlled impact/vibration profiles and environmental measurements | Material/condition inference confounded by packing, load and boundary conditions |
| SV01 | Camera-Free Road, Obstacle and Material Perception | vehicle radar, ultrasonic, IMU, wheel/road vibration, LiDAR as non-camera ranging | Road/obstacle geometry, controlled surface classes, vehicle pose and measured vibration | Weather, speed, tire and vehicle dynamics create domain shift |
| SV02 | Multimodal Vehicle Environment and Component-State Estimation | vibration, acoustic, thermal, electrical, IMU and vehicle telemetry | Instrumented component states, calibrated temperature/current and controlled fault/simulation parameters | Component diagnosis requires careful fault isolation and safety validation |
| SC01 | Camera-Free Road and Flood-Hazard Perception | ultrasonic, radar, wheel/IMU vibration, water-level/pressure, electrical conductivity where safe | Water depth, road geometry, controlled wet/flood states and wheel-motion measurements | Water depth alone does not establish passability; safety claims require conservative uncertainty |
| SC02 | Physics-Guided Two-Wheel Surface and Stability Anomaly Estimation | IMU, wheel speed, suspension/handlebar vibration, motor telemetry, acoustic | Vehicle dynamics simulation, known surface profiles, lean/slip and stability states from simulator/instrumented tests | Strong coupling among speed, tire, load, rider and surface; avoid unsupported stability guarantees |

## Screening gates (apply independently to every topic)
1. **Signal observability:** define exactly what the sensor measures, units, bandwidth/sample rate, calibration and failure modes.
2. **Identifiability:** test whether distinct physical states can produce indistinguishable signals. If not separable, output UNKNOWN rather than invent a class.
3. **Automatic ground truth:** specify deterministic synthetic labels and an independent physical measurement path; never derive labels from model predictions.
4. **Synthetic validity:** check physical plausibility, parameter coverage, label consistency, train/test leakage and sim-to-real gaps.
5. **Baselines and ablations:** compare simple signal-processing/statistical baselines and modality ablations before complex models.
6. **Uncertainty:** report calibration, coverage-risk or selective prediction, false-positive/false-negative costs and out-of-distribution behavior.
7. **Civilian product relevance:** state the product benefit and foreseeable safety/privacy risks.
8. **Research novelty:** search recent peer-reviewed work and patents, identify closest methods, and document a specific gap. No novelty claim until this is complete.
9. **Data rights:** file-level provenance, privacy, commercial-use and AI-training permission; hash approved files.
10. **Publication feasibility:** reproducible protocol, sufficient independent samples, baselines, statistical analysis and a verified zero-cost publication route.

## First-pass execution order (priority is provisional, not a novelty ranking)
- Wave A: HM01 (privacy-preserving occupancy), SE02 (terrain/robot anomaly separation), SC02 (two-wheel surface/stability estimation), CH02 (material/contact-state estimation).
- Wave B: SE01, SV01, HM02, SV02.
- Wave C: CH01, NM01, NM02, SC01.

This order prioritizes definable sensor observables and product-linked civilian problems; it does not assert that any topic is novel, data-ready or Q1-ready. Reorder after literature and rights screening.

## Required per-topic evidence record
For each topic record: sensor and raw signal specification; calibration; observable and units; synthetic generator and parameter ranges; deterministic label source; physical reference instrument/protocol; UNKNOWN conditions; baselines; ablations; uncertainty metrics; dataset provenance/rights; closest literature/patents; novelty gap; reproducibility artifacts; status.

## Current status
- Canonical scope: retained (12 topics).
- Initial signal/GT hypotheses: DOCUMENTED.
- Literature novelty audit: NOT YET COMPLETED.
- Dataset discovery and rights approval: NOT YET VERIFIED for this Section 2 screen.
- Synthetic generator implementation: NOT STARTED by this document.
- Training, testing and physical validation: NOT STARTED.
- Q1 readiness: NOT ESTABLISHED.
