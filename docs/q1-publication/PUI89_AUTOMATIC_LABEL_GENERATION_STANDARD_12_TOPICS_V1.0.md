> **N02 SCOPE SUPERSESSION — 19 December 2026:** This document preserves earlier 12-topic planning content. Any previous N02 mapping, title, method, baseline or product assignment in this file is historical and is superseded. The proposed current AI NOMAD N02 is **Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage**, defined in [the N02 research charter](PUI89_NOMAD_N02_THERMAL_MODEL_RESIDUAL_RESEARCH_CHARTER_20261219.md) and [the proposed 12-topic registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md). N02 remains G1 NOVELTY HOLD / NOT ESTABLISHED; no Novelty PASS is claimed.
>
> **Authority:** use the 19 December 2026 proposed registry and N02 charter for the replacement scope. This notice does not convert historical methods or results into evidence for the new N02.

---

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