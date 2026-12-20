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
| C01 | Observable appearance group (young-green/mature-green/yellow/brown), image quality, visibility, UNKNOWN | Measured colour features against calibrated colour references; deterministic colour/texture rules; temporal measurements; capture metadata | Without an independent horticultural/physical reference, assess repeatability and cross-orchard consistency only. Never claim biological maturity, internal quality or harvest readiness from appearance alone. |
| C02 | Coconut candidate location, range, 3D pose, visibility, occlusion, uncertainty | Calibrated RGB-D/LiDAR geometry, multi-view triangulation, camera/arm calibration, measured range/pose records, CAD geometry | Validate against separately measured reference targets. Detection does not prove safe arm reachability. |
| S01 | Terrain geometry/descriptors, slope, roughness, step/obstacle geometry, traversability outcome, uncertainty, UNKNOWN | Calibrated depth/LiDAR; IMU/joint/foot telemetry; deterministic terrain rules; physics constraints; controlled-trial logs | Traversability outcome requires independently recorded instrumented hardware trials or separately tagged simulation. Simulation does not prove physical traversal. |
| S02 | Stable/degraded-balance/balance-loss/recovery-attempt/recovered/safe-stop/failed-recovery events | Synchronized IMU, joint, foot-contact/force and body-pose measurements; pre-registered thresholds; controlled perturbation and stop logs | Define event truth using independent instrumented references and safe protocols. No manual event annotation. No autonomous-recovery claim before hardware trials. |
| H01 | Occupancy, identity-free person-present, obstacle, privacy-processing state, UNKNOWN | Depth geometry, thermal/range sensors, privacy-safe occupancy counters, consent/session metadata, synthetic fixtures tagged synthetic | Measure identity leakage separately with controlled privacy tests. No identity inference or resident profiling. |
| H02 | Free-space, obstacle geometry, human-occupied zone, clearance, route blockage, safe-hold trigger | Calibrated depth/range, robot pose/odometry, deterministic clearance rules, instrumented navigation logs | Validate clearance/near-miss with measured geometry and controlled trials. No manual trajectory labels. |
| N01 | Luggage handling events (lift, tilt, pull/roll, set-down, impact), contact/impact impulse and orientation changes | IMU acceleration/angular velocity, contact events, rigid-body simulator state, payload and sensor transforms | Derive labels from simulator rigid-body state and deterministic contact/event rules; impact exposure is not damage confirmation. |
| N02 | Cooling degradation/fault state, thermal-model residual, temperature response, fan/airflow state, workload and energy-control state | Declared thermal-network equations, known heat inputs and boundary conditions, simulator thermal state, deterministic fan/airflow fault injections, temperature/power/workload measurements | Derive references from thermal simulator state and injected fault state; use deterministic equations/rules and sensor measurements. AI predictions are not ground truth. UNKNOWN when thermal state or fault cause is not independently observable. Energy savings and safe recovery are targets, not established results. |
| V01 | Road-scene geometry, lane/obstacle relations, hazard timing, vehicle-state context, uncertainty | Calibrated camera/range geometry, synchronized vehicle telemetry, instrumented event logs, rights-cleared official road/weather metadata | Use route/drive-separated independent event records. Never use model predictions as event truth. Advisory only. |
| V02 | Evidence completeness/conflict, rule-supported warning eligibility, abstain/withhold state, warning event | Sensor-health/coverage telemetry, deterministic evidence rules, source provenance, vehicle/event logs | Evaluate unsupported/missed alerts against independent instrumented event records. Self-challenge cannot manufacture labels or certify itself. |
| M01 | Water presence, waterline geometry, measured depth, flood-hazard state, uncertainty, UNKNOWN | Calibrated camera geometry plus gauge/ultrasonic/laser measurements; official measured water-level records; deterministic thresholds | Images alone cannot establish true water depth. Validate against independent gauges; no dangerous rider exposure for data collection. |
| M02 | Action-conditioned state transition, speed/yaw/acceleration response, wheel dynamics, stability/mobility state | Synchronized vehicle telemetry, IMU, wheel speed, engine/motor state, measured physical parameters and physics simulation | Report simulation and measured vehicle trials separately. No real-vehicle claim from simulation alone; no autonomous-control claim. |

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

### Canonical scope note — 2026-12-20
This standard follows the canonical registry dated 2026-12-19. N01 is luggage handling-event reconstruction; N02 is thermal-model-residual cooling-degradation detection and energy-aware control. The N02 row above is a proposed automatic-reference design, not evidence of implementation or validation. No human annotation, manual correction or pseudo-labels are permitted.
