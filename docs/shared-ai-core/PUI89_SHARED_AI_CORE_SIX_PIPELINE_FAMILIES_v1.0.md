# PUI89 Shared AI Core — Six Reusable Pipeline Families
**Version:** 1.0  
**Date:** 2026-12-12  
**Scope:** Six products × P01–P12 = 72 workstreams

## Decision
Shared AI Core owns one reusable, modality-oriented pipeline platform. Product projects provide configuration, adapters, task ontologies, approved datasets and evaluation profiles; they do not fork six independent training systems.

## Pipeline families and delivery order
| Family ID | Pipeline | First delivery | Core input | Reusable outputs |
|---|---|---:|---|---|
| PF-01 | Video ingest & integrity | Wave 1 | original video + sidecar metadata | verified decode, timestamps, frame index, clip manifest |
| PF-02 | Segmentation | Wave 1 | images/video frames + task ontology | masks, polygons, boundary metrics, overlay artifacts |
| PF-03 | Temporal perception & tracking | Wave 1 | ordered frames + timestamps | tracks, events, temporal metrics, sequence-level splits |
| PF-04 | Depth & RGB-D geometry | Wave 2 | depth maps, stereo/RGB-D + calibration | metric depth, point projection, geometry metrics |
| PF-05 | LiDAR & point-cloud | Wave 2 | point clouds + calibration/time | point-cloud integrity, registration, detection/segmentation metrics |
| PF-06 | ROS Bag & robotics telemetry | Wave 2 | ROS1/ROS2 bag + topic metadata | topic inventory, timestamps, synchronized sensor streams |
| PF-07 | Sensor Fusion Orchestrator | Wave 3 | outputs of PF-01–06 | calibrated, time-aligned multimodal state with uncertainty and missing-sensor flags |

PF-07 is the integration/orchestration layer, not a seventh modality family. The six named families remain the reusable acquisition and processing building blocks.

## Shared architecture
1. **Source & rights registry:** source owner, exact asset IDs, licence/permission evidence, commercial AI training/evaluation scope, privacy and retention.
2. **Asset intake:** immutable original, SHA-256, media type, byte size, capture metadata, provenance and parent/derived relationships.
3. **Quarantine:** private, access-controlled, no execution or archive extraction; D2/D3/D4 screening before annotation.
4. **Canonical manifest:** stable asset ID, product/topic mapping, modality, sensor/calibration/timebase, annotation version, split group, gate state and evidence references.
5. **Adapters:** format-specific readers emit canonical samples; adapters never grant rights or alter gate decisions.
6. **Pipeline family runners:** deterministic preprocessing/inference/training/evaluation interfaces; task-specific implementations plug into family contracts.
7. **Experiment registry:** code commit, config, model/version, dataset manifest hash, split hash, seed, hardware/runtime, metrics and artifacts.
8. **Evaluation & reporting:** per-task metrics, confidence intervals, subgroup/adverse-condition analysis, OOD/failure cases and reproducibility report.

## Common adapter contract
Every adapter declares: `adapter_id`, `family_id`, supported formats, required metadata, calibration/time requirements, output schema/version, deterministic test fixtures, dependency/licence inventory, and known limitations. A new dataset/model is registered by adding an adapter/config and tests; do not modify the shared core unless the canonical contract itself needs a reviewed version change.

## Product × family routing
| Product | Video | Segmentation | Temporal | Depth | LiDAR | ROS Bag | Fusion priority |
|---|---|---|---|---|---|---|---|
| Coconut Harvest AI | bunch/tree clips | bunch/canopy/peduncle masks | growth/arm/harvest events | RGB-D/metric reach | orchard/arm point clouds | arm, camera, IMU, actuator logs | RGB + depth + arm state |
| PUI89 Sentinel | terrain/obstacle clips | terrain/obstacle masks | gait, slip, recovery tracks | obstacle clearance | terrain mapping | joint, IMU, force, LiDAR, camera | camera + LiDAR + IMU + proprioception |
| AI HOME | consented common-area clips | room/object/obstacle masks | event and occupancy sequences | room geometry | optional indoor point clouds | robot state and sensor topics | RGB-D + thermal + robot state |
| AI NOMAD | suitcase POV and navigation clips | obstacle/curb/door masks | person/obstacle tracks, route events | curb/ramp geometry | optional outdoor point clouds | wheel odometry, IMU, camera | RGB-D + odometry + IMU |
| PUI89 AI Global SUV | road-scene clips | lane/road-user masks | multi-object tracks and hazards | road/wading geometry | road/obstacle clouds | vehicle and sensor topics | camera + depth/LiDAR/radar + IMU/GNSS |
| PUI89 AI Step-Through Scooter | rider/road clips | road-user/surface masks | interaction and hazard tracks | pothole/water geometry | optional road point clouds | IMU/speed/brake/steering topics | video + IMU + vehicle telemetry |

## 72-workstream mapping
All six products route all P01–P12 through the shared family interfaces. Primary family is a default routing hint; cross-family topics can consume multiple families:
- P01 Detection & recognition: Video, Segmentation, Temporal; optionally Depth/LiDAR.
- P02 Segmentation & boundaries: Segmentation; Video supplies frame sampling; Depth/LiDAR supply 3D boundaries.
- P03 Metric geometry & 3D: Depth, LiDAR; Video for stereo/motion context.
- P04 Spatial reasoning & localization: Depth, LiDAR, ROS Bag, Fusion.
- P05 Temporal perception & tracking: Video, Temporal, ROS Bag, Fusion.
- P06 Sensor fusion: all six families + Fusion Orchestrator.
- P07 Uncertainty, OOD & failure detection: all applicable families; preserve modality-specific confidence and missing-data flags.
- P08 Adverse conditions & robustness: Video, Segmentation, Depth, LiDAR, ROS Bag; stratified evaluation.
- P09 Physical interaction & action context: Temporal, ROS Bag, Fusion; product-specific state/action labels.
- P10 Safety, privacy & human-aware operation: Video, Segmentation, Temporal, Fusion; privacy exclusions and human review.
- P11 Generalisation, data integrity & provenance: intake and all family validators; group-level splits and immutable provenance.
- P12 Decision quality & system-level outcomes: Fusion and product-level evaluation; never infer safety from perception metrics alone.

## Execution waves (parallel within each wave)
- **Wave 1 — priority:** PF-01 Video, PF-02 Segmentation, PF-03 Temporal. Build shared canonical clip/frame index, sequence-safe split support, task ontology hooks, tracking and mask evaluation. Parallel workstreams: six products each get adapters/config profiles and sample fixtures.
- **Wave 2:** PF-04 Depth, PF-05 LiDAR, PF-06 ROS Bag. Build calibration/timebase validation, geometry metrics, point-cloud integrity and topic extraction. Do not assume proprietary hardware/SDK or China-controlled technology dependencies.
- **Wave 3:** PF-07 Sensor Fusion Orchestrator. Add timestamp alignment, coordinate-frame transforms, calibration provenance, missing-sensor handling, uncertainty propagation and ablation tests.
- **Wave 4:** task-specific train/evaluate runners, benchmark baselines and product evidence reports. Reuse the same experiment and artifact registry.

## Training and data gates
- D0/D0.5 discovery and metadata only.
- D1-L link-only hold or D1-M/D1-S quarantine/sample only where copying/retention is permitted.
- D2 exact asset/file-level rights for commercial AI training/evaluation and intended derivatives/deployment.
- D3 privacy, consent, safety and permitted-use review.
- D4 byte integrity, hashes, decode, sensor provenance, calibration and quality.
- D5 approved ontology, annotation guide, QA and adjudication.
- D6 leakage-resistant group split, frozen test set and experiment approval.
- D7 explicit asset-level training authorisation for the exact purpose/model/run.
- D8 product/publication/release approvals are separate.
No conditional/hold asset may train. A public link or open-access paper is not a training licence. No raw media or private agreements in Git.

## Required tests per family
- Video: corrupt/truncated files, codec/decode, variable frame rate, monotonic timestamps, duplicate frames, audio policy.
- Segmentation: mask dimensions, class IDs, empty masks, polygon validity, boundary tolerance, annotation version.
- Temporal: timestamp order, dropped frames, ID switches, track fragmentation, sequence-level leakage.
- Depth: units, invalid-value conventions, scale, intrinsics/extrinsics, reprojection and metric error.
- LiDAR: point schema, coordinate frame, units, timestamp, NaN/Inf, calibration and registration.
- ROS Bag: bag integrity, topic/type inventory, clock domains, missing messages, timestamp drift and message decoding.
- Fusion: synchronization tolerance, transforms, stale/missing sensors, confidence calibration, modality ablations and deterministic replay.

## Model and dataset plug-in policy
Register model metadata (source, version, weights hash, licence, commercial-use evidence, runtime/dependencies, supported family/tasks, input/output schema, safety limits). Register dataset metadata at asset level. Model availability never overrides data rights. Exclude China-origin/China-controlled technology dependencies under PUI89 policy; China-origin media remains eligible for review if its commercial rights and privacy gates pass. Prefer no-cost, offline-capable and permissively licensed components. No paid cloud/GPU/API, Kaggle, or unapproved GitHub Actions.

## Honest status at creation
This document specifies the architecture and execution plan. It does not claim that six production pipelines are implemented, that any real media is acquired, or that real-data training/evaluation has run. Implementation and tests must be reported per family with evidence. Synthetic fixtures validate software only, never product performance.
