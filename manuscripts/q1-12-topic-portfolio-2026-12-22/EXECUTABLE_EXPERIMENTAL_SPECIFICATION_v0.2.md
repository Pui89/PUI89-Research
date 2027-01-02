# PUI89 12-Topic Executable Experimental Specification v0.2

**Status:** PROTOCOL SPECIFICATION — NOT EXECUTED. This supplement operationalizes the experiments in the twelve manuscript drafts. It reports no generated samples, model training, measurements or results.

## Common protocol applying to all 12 topics

1. **Freeze the study before confirmatory evaluation.** Record simulator/version, parameter provenance and units, scenario-generation distributions, seeds, split manifests, baseline implementations, model-selection budget, primary endpoints, practical-effect thresholds, statistical methods and exclusions.
2. **Ground truth.** Use only deterministic simulator state, analytic geometry, physics, sensor measurements or metadata. Store raw state, validity, label-rule version, scenario/group ID, seed and configuration hash. Independently recompute labels and assert invariants. Human annotation, manual label correction and AI pseudo-labels are prohibited. Out-of-envelope or unobservable states are UNKNOWN, not guessed.
3. **Leakage-resistant split.** Split by independent groups (base object, complete scene, trajectory, room, robot/terrain combination, run or thermal episode as appropriate), never random adjacent frames/windows. No common base mesh, seed-derived scene, overlapping temporal segment or repeated physical setup across partitions. Publish split IDs and hashes.
4. **Fair comparison.** All baselines use identical input availability, partitions and tuning budget. Tune and calibrate on development data only. Freeze model and thresholds before the final test. Distinguish causal online evaluation from offline methods with future context.
5. **Robustness.** Include prespecified nuisance sweeps, OOD group holdouts, sensor dropout/noise/drift/latency and compound failures. Report performance-severity curves, worst-group results and recovery after input restoration.
6. **Uncertainty.** Report calibration and risk-coverage/abstention, not accuracy alone. Evaluate UNKNOWN/invalid pathways and false-confident predictions.
7. **Statistics.** Use paired group-level comparisons, effect sizes and confidence intervals; correct for multiple primary comparisons. Determine sample size using simulation-based power/precision analysis and a stated smallest effect of practical interest. Do not choose arbitrary sample counts.
8. **Negative controls.** Label permutation, nuisance/metadata-only shortcut checks, group-ID/seed leakage audit, independent ground-truth recomputation, and deliberate invalid-input tests.
9. **Reproducibility.** Immutable raw outputs, data/config hashes, code revision, software versions, commands, seeds, hardware, failed runs and analysis scripts. Independent clean rerun required.
10. **Claim boundary.** Synthetic results support conclusions only within the declared simulator envelope. Physical-world claims require separate authorized physical data/experiments and transfer evaluation. Never fill result tables with expected or illustrative numbers.

## Topic-specific experimental matrices

### C01 — Automatic Coconut Appearance-Group Classification
- **Unit/factors:** coconut instance within generated scene; four appearance groups, fruit geometry/surface parameters, illumination spectrum/direction, exposure/white balance, viewpoint, blur, occlusion, background clutter, compression and sensor noise.
- **Ground truth:** four observable external appearance groups from explicit appearance parameters and frozen deterministic rules. No biological maturity, cultivar, quality or harvest-readiness inference.
- **Baselines:** class prior; colour histogram + linear classifier; texture descriptors + SVM; geometry/colour features; image CNN; proposed representation.
- **Primary endpoints:** macro-F1, balanced accuracy; per-group precision/recall, view consistency, calibration, abstention-risk and worst-condition performance.
- **Ablations/OOD:** remove geometry/colour/texture/nuisance augmentation/view-consistency; single vs multi-view; hold out base fruit, scene seeds, lighting, camera response, orchard backgrounds, occlusion and blur regimes.

### C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction
- **Unit/factors:** target and multi-view trajectory; camera calibration and perturbation, baseline/overlap, range, occlusion topology, cluster density, depth quantization/missingness, blur and synchronization offset.
- **Ground truth:** analytic target centre/surface from simulator coordinates and camera poses; independently recompute projections/transforms; unobservable targets are UNKNOWN.
- **Baselines:** single-view 2D+depth, RGB-D centroid, calibrated triangulation, bundle adjustment without proposed uncertainty, weighted geometric fusion.
- **Primary endpoints:** metric 3D centre RMSE/median/tail error, valid-localization coverage, interval coverage/width, error by range and occlusion.
- **Ablations/OOD:** single vs multi-view, calibration refinement, visibility reasoning, uncertainty weighting, modality ablation; hold out camera baselines/poses, range, layouts, occlusion and depth faults.

### S01 — Robot-Conditioned Terrain Traversability
- **Unit/factors:** terrain patch × robot configuration × gait episode; slope, step/gap, roughness, compliance, friction, loose material, obstacle spacing, payload, foot geometry, gait/speed and clearance.
- **Ground truth:** deterministic contact simulation plus analytic constraints, with separate geometric feasibility and contact outcome; UNKNOWN outside declared robot/gait envelope.
- **Baselines:** terrain-only thresholds, slope/roughness classifier, robot-conditioned analytic rule, tabular classifier, proposed risk model.
- **Primary endpoints:** false-safe rate at fixed unsafe sensitivity, AUROC/AUPRC, calibration, abstention coverage and worst-case terrain/gait.
- **Ablations/OOD:** remove robot/gait/compliance/friction/uncertainty; hold out terrain families, robot geometry, payload, gait, compound obstacles and sensor dropouts.

### S02 — Physics-Guided Vibration Source Attribution
- **Unit/factors:** robot run with known terrain excitation and injected fault; terrain profile/compliance, gait/speed, payload, motor/gear/bearing fault, impacts, IMU mounting, jitter, clipping, bias and missing segments.
- **Ground truth:** simulator intervention flags and independently logged excitation/fault channels; factorial counterfactuals change one cause at a time plus combined-cause episodes.
- **Baselines:** time/frequency features + classifier, spectral rules, one-class anomaly detection, IMU-only and IMU+current fusion.
- **Primary endpoints:** source macro-F1/confusion, event delay, false alarms per run/hour, AUROC/AUPRC, calibration and UNKNOWN.
- **Ablations/OOD:** remove physics residual/current/gait/counterfactual training/temporal context; hold out terrain×gait×fault combinations and mounting/timing shifts.

### H01 — Privacy-Preserving Identity-Free Occupancy Estimation
- **Unit/factors:** room-time window; occupancy/count, motion and stationary states, room geometry, doors/windows, thermal/light conditions, PIR view, acoustic/environmental noise, stuck/missing sensors.
- **Ground truth:** simulator occupancy state/count only; no identity, face, biometric or persistent cross-session identifier.
- **Baselines:** single PIR/environmental channel, threshold fusion, logistic regression/boosting, late fusion, proposed health-aware anonymous fusion.
- **Primary endpoints:** occupancy macro-F1, count MAE, false occupied/vacant rates, calibration, latency, fault robustness and retention/privacy audit.
- **Ablations/OOD:** remove modalities/health state, raw vs transient aggregated features; hold out room layouts, stationary occupants, pets/thermal disturbances, placements and modality loss; test identity leakage/linkability.

### H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection
- **Unit/factors:** hazard episode; hazard class/severity/distance, room layout, modality, drift/bias/stuck/dropout, correlated failures, latency, ambient conditions and overlapping events.
- **Ground truth:** separate deterministic hazard state, sensor-health state and evidence-availability state.
- **Baselines:** single-sensor thresholds, rule fusion, late-fusion logistic/boosting, health-unaware fusion, proposed joint hazard/health/evidence model.
- **Primary endpoints:** hazard recall at fixed false-alarm rate, false alarms/exposure hour, detection delay, calibration, missed hazards under faults and abstention.
- **Ablations/OOD:** remove health latent, assume independent errors, remove modality/temporal evidence, disable abstention; hold out correlated failures, rooms, hazard combinations and recovery conditions.

### N01 — Luggage-Mounted Inertial Event Reconstruction
- **Unit/factors:** rigid-body luggage episode; carry/roll/lift/tilt/place/impact states as defined, wheel/handle configuration, surface, speed, orientation, mounting, sampling, bias/noise and vibration.
- **Ground truth:** rigid-body pose/velocity/angular rate/contact and event state from simulator kinematics/physics; no human activity labels or pseudo-labels.
- **Baselines:** threshold state machine, IMU features+SVM, change-point segmentation, IMU temporal model, proposed physics-constrained sequence model.
- **Primary endpoints:** event macro-F1, boundary tolerance, event-time error, sequence edit distance, false events/hour, calibration/UNKNOWN.
- **Ablations/OOD:** remove gravity compensation/angular rate/contact/temporal constraints; hold out luggage geometry, payload, wheel/handle setup, floor and mounting. **Novelty/patent gate remains HOLD.**

### N02 — Embedded Thermal Degradation Disentanglement
- **Unit/factors:** thermal transient episode; workload/power trace, ambient temperature, airflow, fan speed, heatsink/contact resistance, blockage, thermal mass, sensor lag/noise and throttling.
- **Ground truth:** RC/energy-balance simulator state and injected cooling-path parameter changes; workload/ambient inputs separately observed; distinguish parameter truth from estimates.
- **Baselines:** first-order RC, multi-node RC, workload/ambient regression, residual threshold, proposed degradation-aware parameter estimator.
- **Primary endpoints:** temperature MAE/RMSE, degradation parameter error, detection delay, false degradation alarms, interval coverage, energy/thermal constraint violations.
- **Ablations/OOD:** remove ambient/workload, fixed vs adaptive parameters, single vs multi-node, disable residual diagnostics; hold out workload cycles, ambient ramps, degradation rates, airflow blockage and sensor lag. **Novelty/patent gate remains HOLD.**

### V01 — Dynamic-Viewpoint Vehicle Flood-Depth Perception
- **Unit/factors:** road segment along moving vehicle trajectory; water depth/flow, road cross-section/camber, ego-pose pitch/roll, camera calibration, speed, reflection/rain/light, depth sensor availability and occlusion.
- **Ground truth:** water depth relative to road surface from simulated road/water geometry and synchronized ego-pose; UNKNOWN if road datum/water boundary is unobservable.
- **Baselines:** static-camera geometry, monocular plane/scale, calibrated depth/ToF, LiDAR/DEM projection, proposed dynamic-pose estimator.
- **Primary endpoints:** metric depth MAE/RMSE/tail error, interval coverage, valid coverage, risk recall, false-safe and abstention.
- **Ablations/OOD:** static vs dynamic pose, camera vs depth, remove road geometry/temporal smoothing/uncertainty; hold out road sections, reflectance, pitch/speed, camera mount, rain and sensor dropout. Patent claim review required.

### V02 — Vehicle Asynchronous Sensor-Health and Risk Fusion
- **Unit/factors:** vehicle event window; clock offset/drift/jitter, latency/stale data, dropped/reordered packets, modality bias/noise, speed/turning, hazard and correlated sensor failures.
- **Ground truth:** separate simulated event state, clock truth, impairment injection and physical state.
- **Baselines:** nearest timestamp, fixed-window late fusion, interpolation/hold-last-sample, health-unaware temporal model, proposed uncertainty-aware asynchronous fusion.
- **Primary endpoints:** risk recall/false alarms, event-time error, calibration, latency, severity curves and recovery after modality returns.
- **Ablations/OOD:** remove clock uncertainty/health state/modality; vary buffer/window; causal online vs future-aware offline; hold out drift profiles, asynchronous rates, packet loss and manoeuvres.

### M01 — Two-Wheel Rider-Viewpoint Flood-Depth Estimation
- **Unit/factors:** road-water cross-section from moving two-wheel platform; camber/crown, wheel-track, water depth/flow, pitch/roll/lean, suspension, camera pose, speed, reflection and sensor loss.
- **Ground truth:** road/water geometry projected from simulated two-wheel trajectory; depth is relative to local road surface and distinct from wheel immersion or flood risk.
- **Baselines:** static plane, monocular scale, depth sensor, road-profile geometry, proposed lean-aware rider-viewpoint estimator.
- **Primary endpoints:** metric depth error, wheel-track error, interval coverage, valid coverage and false-safe/UNKNOWN risk decisions.
- **Ablations/OOD:** remove lean/camber, fixed vs dynamic pose, camera vs depth, disable uncertainty; hold out camber, lean, posture, suspension, reflectance and speed. Compare directly with V01; merge/retire if distinct contribution cannot be demonstrated. Patent review required.

### M02 — Two-Wheel Roll Disturbance and Fault Attribution
- **Unit/factors:** vehicle manoeuvre; speed/steering, road bank/camber, bumps/crosswind, tyre/friction, roll inertia/damping, IMU bias/scale/misalignment, delay and actuator faults.
- **Ground truth:** true roll and disturbance/fault causes from deterministic single-track dynamics and injected impairments; distinguish true roll, estimate and fault labels.
- **Baselines:** complementary filter, Kalman roll estimator, estimator+residual threshold, IMU fault detector, proposed physics-residual attribution.
- **Primary endpoints:** roll MAE/RMSE, fault/source macro-F1, detection delay, false alarms, uncertainty coverage and stability-risk false negatives.
- **Ablations/OOD:** remove dynamics/disturbance/health residual/speed-steering; hold out manoeuvres, road bank, disturbances, sensor faults and parameter mismatch.

## Portfolio-level release gates

No manuscript is submission-ready until its actual experiment outputs and independent rerun exist; citations/DOIs and closest-work tables are verified; data rights and privacy pass at file level; patent/novelty gates are resolved; claims are limited to evidence; and the target journal's current category-specific Q1 status plus exact $0 APC, $0 submission fee and no mandatory page/publication charge route are verified. N01/N02 remain HOLD. V01/M01 must demonstrate distinct contributions or be consolidated. Every result field stays NOT RUN until generated from auditable logs.
