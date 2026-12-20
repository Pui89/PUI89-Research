# PUI89 Canonical 12-Topic Synthetic Ground-Truth and Evaluation Protocol

**Version:** 2.0 | **Status:** PROPOSED — not implemented, trained, tested or validated.

**Naming authority:** `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`

## Mandatory ground-truth policy

- No human annotation, manual label correction or AI pseudo-labels.
- Permitted ground truth: synthetic scene geometry, simulator states, physics equations, sensor measurements, deterministic rules and metadata.
- AI predictions are never ground truth. Unsupported or unobservable states are `UNKNOWN`.
- Keep synthetic, simulated, bench and physical evidence in separate strata.
- Each generated sample records generator version, configuration hash, seed, source state, GT derivation and split group.
- Check physical plausibility, label consistency, distribution coverage, leakage and reproducibility before using generated samples.

## Topic-specific protocols

| ID | Canonical topic | Automatic ground-truth construction | Primary evaluation | Critical controlled tests |
|---|---|---|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations | synthetic appearance attributes, material properties and controlled illumination | macro_F1, balanced_accuracy, per_group_recall | Counterfactual variations, independent grouped splits, sensor/condition perturbations and UNKNOWN handling |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | synthetic scene geometry, camera calibration and occlusion state | 3d_position_error, orientation_error, AP_by_occlusion | Counterfactual variations, independent grouped splits, sensor/condition perturbations and UNKNOWN handling |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | terrain geometry, robot footprint, gait/capability limits and simulator state | macro_F1, passability_precision_recall, calibration | Counterfactual variations, independent grouped splits, sensor/condition perturbations and UNKNOWN handling |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | known terrain excitation, actuator/structural fault injection and simulated sensor measurements | source_macro_F1, event_AUPRC, false_alarm_per_hour | Counterfactual variations, independent grouped splits, sensor/condition perturbations and UNKNOWN handling |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation | synthetic occupancy state and scene geometry without identity labels | occupancy_IoU, occupancy_F1, privacy_leakage | Counterfactual variations, independent grouped splits, sensor/condition perturbations and UNKNOWN handling |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | simulator hazard state, deterministic rules and injected sensor faults | hazard_recall, false_safe_rate, fault_detection_F1 | Counterfactual variations, independent grouped splits, sensor/condition perturbations and UNKNOWN handling |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | simulated event state, motion/contact geometry and sensor traces | event_macro_F1, temporal_IoU, boundary_error | Counterfactual variations, independent grouped splits, sensor/condition perturbations and UNKNOWN handling |
| N02 | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | thermal-network physics, known heat inputs, ambient/workload state and simulated temperature/power measurements | temperature_MAE_C, residual_detection_AUPRC, fault_diagnosis_macro_F1 | Counterfactual variations, independent grouped splits, sensor/condition perturbations and UNKNOWN handling |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | synthetic road/water geometry, vehicle pose and controlled visibility/weather state | hazard_AP, water_depth_error, unsafe_hazard_recall | Counterfactual variations, independent grouped splits, sensor/condition perturbations and UNKNOWN handling |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | simulator event time, sensor timestamps, injected faults and deterministic risk state | risk_AUPRC, event_time_error, fault_detection_F1 | Counterfactual variations, independent grouped splits, sensor/condition perturbations and UNKNOWN handling |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | synthetic road-reference geometry, water surface/depth and camera pose | depth_MAE_cm, depth_interval_coverage, unsafe_hazard_recall | Counterfactual variations, independent grouped splits, sensor/condition perturbations and UNKNOWN handling |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | two-wheel dynamics, road excitation, simulated vehicle state and injected IMU faults | event_AUPRC, lead_time_s, false_alarm_per_hour | Counterfactual variations, independent grouped splits, sensor/condition perturbations and UNKNOWN handling |

## N02 — dedicated thermal protocol

Model the luggage thermal path using an explicit thermal network. Record ambient boundary conditions, workload and power dissipation, passive heat-sink response, fan command/speed, temperature measurements and energy use. Generate healthy-reference trajectories and independently inject cooling degradation, fan failure, temperature-sensor fault, workload changes and ambient changes. Ground truth comes from the simulator's injected fault/state and physics—not from a model prediction.

Compare at minimum: (1) healthy thermal-model residual threshold, (2) model-based observer or residual detector, and (3) temporal learned residual model where justified. Evaluate temperature prediction error, fault discrimination, detection delay, energy consumption, thermal-constraint violations and uncertainty/abstention. Do not present simulator temperature limits as product safety certification.

## Common evaluation and release gates

1. Validate equations, units, boundary conditions and physical plausibility.
2. Verify deterministic labels against simulator state and injected conditions.
3. Run counterfactual tests that vary one causal factor at a time.
4. Use grouped, leakage-resistant train/validation/test splits; freeze the test set before model selection.
5. Compare simple and strong baselines with matched inputs and compute budgets.
6. Report confidence intervals, calibration, failure cases, UNKNOWN coverage and ablations.
7. Document generator/configuration hashes, seeds, software versions and reproduction commands.
8. Rights/privacy approval is mandatory before any real-data use.

**Current status:** All 12 protocols are specified at design level only. Dataset acquisition, implementation, training, testing, independent validation and physical validation remain NOT YET VERIFIED.
