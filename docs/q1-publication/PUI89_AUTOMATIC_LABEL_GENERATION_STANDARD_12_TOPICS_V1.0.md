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
| C01 | Four observable external appearance groups (light green/dark green/yellow/brown), image quality, visibility, UNKNOWN | Synthetic material/appearance parameters; calibrated colour references; deterministic colour/texture/shape rules; capture metadata | Groups are visual descriptors only, not biological maturity, cultivar, internal quality or harvest readiness. Without an independent reference, assess repeatability and cross-orchard consistency only. |
| C02 | Coconut candidate location, range, 3D pose, visibility, occlusion, uncertainty | Calibrated RGB-D/LiDAR geometry, multi-view triangulation, camera/arm calibration, measured range/pose records, CAD geometry | Validate against separately measured reference targets. Detection does not prove safe arm reachability. |
| S01 | Terrain geometry/descriptors, slope, roughness, step/obstacle geometry, traversability outcome, uncertainty, UNKNOWN | Calibrated depth/LiDAR; IMU/joint/foot telemetry; deterministic terrain rules; physics constraints; controlled-trial logs | Traversability outcome requires independently recorded instrumented hardware trials or separately tagged simulation. Simulation does not prove physical traversal. |
| S02 | Stable/degraded-balance/balance-loss/recovery-attempt/recovered/safe-stop/failed-recovery events | Synchronized IMU, joint, foot-contact/force and body-pose measurements; pre-registered thresholds; controlled perturbation and stop logs | Define event truth using independent instrumented references and safe protocols. No manual event annotation. No autonomous-recovery claim before hardware trials. |
| H01 | Occupancy, identity-free person-present, obstacle, privacy-processing state, UNKNOWN | Depth geometry, thermal/range sensors, privacy-safe occupancy counters, consent/session metadata, synthetic fixtures tagged synthetic | Measure identity leakage separately with controlled privacy tests. No identity inference or resident profiling. |
| H02 | Supported hazard, supported no-hazard, insufficient evidence/UNKNOWN, sensor fault and evidence provenance | Simulator physical hazard/event state; water/leak, smoke/air, temperature, electrical and humidity source parameters; sensor response/freshness; injected faults; deterministic evidence sufficiency/conflict rules | A contradictory, stale, faulty or insufficient sensor set must yield UNKNOWN/abstain. Not a substitute for certified home safety detectors or emergency response. |
| N01 | Luggage handling-event type/time, orientation change, impact/contact event, impact-exposure estimate, UNKNOWN | Rigid-body simulator state, contact-event timestamps/impulses, IMU measurements, sensor transforms, deterministic event rules and traceable luggage/load metadata | Impact exposure is not proof of damage. Do not generate damage labels without an independent physical damage reference; unsupported damage state is UNKNOWN. |
| N02 | Travel-scene free-space geometry, obstacle position/velocity, occlusion state, privacy/identity leakage measurements, UNKNOWN | Simulator scene geometry, camera pose/calibration, obstacle state/velocity, depth/geometry and deterministic occlusion/free-space rules | No identity recognition or persistent re-identification. Unsupported motion/identity state is UNKNOWN; synthetic and real-scene evidence remain separate. |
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