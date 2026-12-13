# PUI89 P01–P12 Real-Data Capture and Automatic Label Generation Protocol

**Founder directive:** 2026-12-13 — ZERO HUMAN LABELING across all six products × 12 topics.  
**Status:** Protocol specification only; no data captured, approved, trained or validated by this document.

> **Supersession notice:** This protocol replaces the previous manual annotation, double-annotation, adjudication and annotator-agreement requirements. PUI89 must not create human image/video annotation tasks or require people to label individual samples. Follow the [Zero Human Labeling Research Standard](PUI89_ZERO_HUMAN_LABELING_STANDARD_6X12_V1.0.md).

## 1. Data capture and intake controls

1. Record source URL or field-session evidence, capture date/time/time zone, country, rights holder, sensor/camera make/model and origin, firmware/software, operator, processing/storage country, consent/notice basis, licence/permission evidence and SHA-256 for every original file.
2. Store raw files outside Git in restricted quarantine. Never commit images, video, telemetry, credentials, faces, plates, addresses or private location metadata.
3. Keep source-level screening separate from asset/subset-level rights, privacy, provenance, security and technical-fit review. No training until all mandatory PUI89 gates pass.
4. Preserve immutable originals. Every derivative must record parent asset ID, transformation code/version, parameters, timestamp and output hash.
5. Split by independent acquisition group, not adjacent random frames: orchard/tree/season; building/site/day; robot/platform/terrain/site; road trip/vehicle/route/day; flood site/event/day. Keep near-duplicates and frames from one sequence in one split.
6. Every dataset record must state permitted product/topic scope and whether its labels are externally supplied, machine-generated, sensor-derived or synthetic.

## 2. Automatic label generation

Use task-appropriate pretrained models, self-/unsupervised learning, weak supervision, programmatic rules, pseudo-labeling, temporal consistency, geometry, calibrated sensors, simulation and synthetic data. Model, weights, software, dependencies and capture hardware must pass PUI89 rights, security and origin/control screening before use.

Every machine-generated label must retain asset hash, topic ID, generator and version, configuration, timestamp, confidence, uncertainty, label state and lineage. Do not silently convert model predictions into ground truth.

## 3. Independent evaluation

Use rights-cleared pre-labeled reference data, calibrated instruments, independently measured sensor data, synthetic test cases with known truth, physical/geometric constraints and grouped holdouts. Never evaluate only against the same model's pseudo-labels. If no independent reference is available, report NOT_EVALUABLE and do not invent metrics.

## 4. Topic-level input and reference requirements

| Topic | Input / automatic method | Independent reference needed for evaluation |
|---|---|---|
| P01 | RGB/video; automatic visual-stage classification and temporal consistency | Existing rights-cleared reference labels or independently measured harvest-stage records; visual colour alone does not prove biological maturity |
| P02 | RGB-D/stereo/LiDAR; calibrated 3D geometry | Calibrated targets/measurements and documented coordinate frames |
| P03 | Common-area RGB/depth/thermal; automatic detection/segmentation | Rights-cleared reference set or synthetic scenes with known object/zone geometry |
| P04 | Sensor/runtime streams; programmatic privacy transforms and synthetic attack cases | Reproducible privacy attack outcomes and measured latency/memory/energy |
| P05 | RGB/depth/LiDAR/IMU; open-set terrain and anomaly models | Instrumented terrain geometry and controlled sensor-health/fault conditions |
| P06 | Joint/contact/force/IMU/pose; physics and simulation | Calibrated force/pose measurements and known simulation ground truth |
| P07 | RGB/depth/LiDAR/odometry; free-space and obstacle geometry | Calibrated maps, measured obstacle geometry and trajectory outcomes |
| P08 | Wheel speed/torque/current, IMU and odometry; derived slip/traction | Calibrated wheel/body speed and surface measurements |
| P09 | Time-synchronized road video and optional depth/LiDAR/radar; detection/tracking | Measured distance/time references and independently timestamped events |
| P10 | Evidence bundles and challenge scenarios; programmatic sufficiency/abstention | Predefined deterministic challenge outcomes and evidence provenance |
| P11 | Rider-view video plus calibrated depth/range/gauge; water-region detection | Independent water-depth and road-profile measurements |
| P12 | Synchronized speed/steering/lean/throttle/brake/IMU; state estimation | Calibrated vehicle telemetry and simulation with known state/action truth |

## 5. Safety and evidence boundary

No manual labeling is permitted even when an automated label is uncertain; use UNKNOWN, abstain or exclude the sample from the relevant supervised task. Human safety and release governance remains separate from annotation. No product safety, physical performance, training or validation claim may be made without corresponding evidence.
