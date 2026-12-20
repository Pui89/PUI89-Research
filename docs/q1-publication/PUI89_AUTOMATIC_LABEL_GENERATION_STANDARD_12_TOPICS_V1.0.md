# PUI89 Automatic Label Generation Standard — 12 Research Topics

**Version:** 1.0 | **Scope:** C01–M02 | **Status:** Founder-approved policy; implementation and empirical validation remain separate evidence states.

## 1. Mandatory rules
- Automatic label generation only.
- No human annotation, manual correction, expert-created labels or manual box/mask drawing.
- No model-generated, clustering-derived, self-training or prediction-recycled pseudo-labels.
- No invented ground truth.
- Use UNKNOWN / abstain when evidence, calibration or modality equivalence is insufficient.
- Keep automatically derived operational labels separate from independent evaluation references.
- Record provenance, rights, calibration, synchronization, rule/formula version, timestamp, uncertainty and generation logs.
- Without an independent reference, report repeatability/consistency only—not accuracy or physical validity.

## 2. Five permitted methods
1. **Sensor-derived:** direct instrument measurements and synchronized telemetry (IMU, LiDAR, depth, joint/foot force, wheel encoder, motor current, vehicle telemetry, water-level gauge).
2. **Geometry-based:** calibrated distance, pose, slope, roughness, step height, obstacle geometry, clearance and waterline calculations.
3. **Rule-based:** deterministic, versioned thresholds and logical conditions with documented units and unknown/boundary cases.
4. **Physics-based:** equations, kinematic/dynamic constraints and physics models with stated assumptions. Simulation outputs must be tagged SIMULATED and kept separate from hardware outcomes.
5. **Metadata-based:** traceable timestamps, calibration records, route/site/session identifiers, instrument logs, official measurements and documented references with verified rights and semantics.

## 3. Topic-by-topic matrix
| ID | Automatic label targets | Permitted sources | Independent validation and limits |
|---|---|---|---|
| C01 | Four operational external-appearance groups, image quality, visibility, UNKNOWN | Synthetic material/appearance parameters; deterministic appearance-group rules; calibrated colour references for separate physical checks; capture metadata | Appearance groups are not biological maturity, internal quality, cultivar or harvest readiness. Without an independent reference, report repeatability/consistency only. |
| C02 | Coconut candidate location, range, 3D pose, visibility, occlusion, uncertainty | Calibrated RGB-D/LiDAR geometry, multi-view triangulation, camera/arm calibration, measured range/pose records, CAD geometry | Validate against separately measured reference targets. Detection does not prove safe arm reachability. |
| S01 | Terrain geometry/descriptors, slope, roughness, step/obstacle geometry, traversability outcome, uncertainty, UNKNOWN | Calibrated depth/LiDAR; IMU/joint/foot telemetry; deterministic terrain rules; physics constraints; controlled-trial logs | Traversability outcome requires independently recorded instrumented hardware trials or separately tagged simulation. Simulation does not prove physical traversal. |
| S02 | Terrain-induced vibration, robot/system anomaly, mixed/unknown source, event timing and confidence | Simulator excitation source, contact forces, joint/motor state, injected faults and deterministic event rules; separate calibrated IMU/joint/force telemetry | Separate external terrain excitation from robot/system anomalies. Use UNKNOWN when sources cannot be distinguished; no certified fault-diagnosis or autonomous-recovery claim. |
| H01 | Occupancy, identity-free person-present, obstacle, privacy-processing state, UNKNOWN | Depth geometry, thermal/range sensors, privacy-safe occupancy counters, consent/session metadata, synthetic fixtures tagged synthetic | Measure identity leakage separately with controlled privacy tests. No identity inference or resident profiling. |
| H02 | Supported hazard, supported no-hazard, insufficient evidence/UNKNOWN, sensor-fault and modality-conflict states | Simulator hazard/event state, physical-source parameters, deterministic sensor response, sensor-health telemetry and injected drift/dropout/stuck-at faults | Independent calibrated references are required for physical hazard claims. Not a substitute for certified safety detectors or emergency response. |
| N01 | Lift, tilt, pull/roll, set-down and impact handling events; contact/impulse and orientation changes | Rigid-body simulator state, contact events/impulses, sensor transforms, synchronized IMU/contact telemetry and deterministic event rules | Impact exposure is not proof of physical damage; damage diagnosis requires separate independent physical damage GT. |
| N02 | Thermal degradation/fault class, thermal-model residual state, injected cooling-fault state, thermal-limit event, energy/throughput measures, UNKNOWN | Deterministic thermal-network state, known heat inputs and boundary conditions, declared fan/airflow assumptions, injected faults; physical references only from independent calibrated temperature, fan RPM/current and power telemetry | PROPOSED / DOCUMENTED; NOVELTY HOLD. Residuals and AI predictions are not GT. Keep simulated and physical evidence separate; no physical-control claim before instrumented validation. |\n| V01 | Road/water geometry, road hazards, visibility context, hazard timing, uncertainty | Road elevation and water-surface geometry, camera calibration, simulator hazard state; separate measured road/water references | No wading capability, roadworthiness or safe-crossing-depth claim. |
| V02 | Evidence completeness/conflict, rule-supported warning eligibility, abstain/withhold state, warning event | Sensor-health/coverage telemetry, deterministic evidence rules, source provenance, vehicle/event logs | Evaluate unsupported/missed alerts against independent instrumented event records. Self-challenge cannot manufacture labels or certify itself. |
| M01 | Water presence, waterline geometry, measured depth, flood-hazard state, uncertainty, UNKNOWN | Calibrated camera geometry plus gauge/ultrasonic/laser measurements; official measured water-level records; deterministic thresholds | Images alone cannot establish true water depth. Validate against independent gauges; no dangerous rider exposure for data collection. |
| M02 | Incipient instability, road-disturbance event, sensor-fault state, stability residual and UNKNOWN | Simulator vehicle/rider state, wheel/contact state, inputs, physical parameters and deterministic instability/fault rules; separate calibrated physical telemetry | Keep simulation and physical trials separate. No autonomous actuation or riding-safety certification. |

## 4. Minimum label-record schema
Each record: sample_id, topic_id, label_name/value, method_type, source_asset_ids, source_measurements, units, sensor_calibration_id, time_sync_status, rule_or_formula_id/version, timestamp, uncertainty_or_confidence, unknown_reason, reference_type, reference_independence, rights_status and generation_software_version. Confidence is not a substitute for independent correctness.

## 5. Q1 evaluation safeguards
- Freeze label-generation rules before final test-set evaluation.
- Split by independent groups (tree/orchard/session; robot/site/mission; building/session; route/drive; vehicle/rider/session).
- Report label coverage, UNKNOWN rate, sensor failure, calibration, uncertainty, error against independent references and failure cases.
- Use task metrics only when required independent references exist; otherwise mark the metric not estimable.
- Ablate sensor modalities and label sources.
- Keep simulation, synthetic fixtures, third-party datasets and hardware measurements in separate evidence strata.
- Verify asset-level commercial-use/training rights, provenance, privacy and publication rights before admission.

## 6. Status boundary
This is a policy specification only. It does not claim dataset admission, label generation, model training, completed experiments, confirmed novelty or Q1 readiness.

## Canonical protocol reference

Use [PUI89 Canonical 12-Topic Research Protocols v1.1](PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md) and the [Canonical 12-Topic Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md) as authorities for topic scope. Matrix entries are label-target summaries, not evidence that labels have been generated.
