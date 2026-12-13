# PUI89 Zero Human Labeling Research Standard — 6 Products × 12 Topics

**Founder directive:** 2026-12-13  
**Scope:** Every active product and all 72 product-topic workstreams.  
**Status:** Approved requirement; not evidence of completed data acquisition, training or validation.

## Mandatory prohibition

No human or contractor may manually label or annotate images, video frames, objects, bounding boxes, segmentation masks, keypoints, tracks, classes, events or per-sample records for PUI89. Do not create annotation jobs, annotation task assignments, human label queues, manual review queues for individual image labels, or annotator-agreement targets.

Human governance remains permitted for data rights, privacy, security, safety, project scope and release decisions. Such governance must not turn into manual per-image labeling.

## Automatic alternatives

Select methods appropriate to each topic:
Only these five sources may create operational training/evaluation labels:
1. **Sensor-derived direct measurements** — calibrated instruments and synchronized physical sensor outputs.
2. **Geometry-based labels** — calibrated camera/depth/stereo/LiDAR geometry and verified coordinate transforms.
3. **Deterministic versioned rules** — explicit, reproducible rules with versioned configuration.
4. **Physics-based equations/constraints** — measured inputs and documented physical equations with uncertainty.
5. **Traceable metadata-based reference records** — pre-existing records whose provenance and exact commercial AI-training rights are verified.

Pretrained models may be used for feature extraction, proposals, representation learning or inference only when independently approved, but their predictions must not be converted into training labels. Self-supervised/unsupervised learning may learn representations without manufacturing sample labels. No weak-label or pseudo-label pipeline is permitted. Simulation may be used only when its known ground truth is produced by one of the five approved mechanisms and is separately identified as synthetic.

Each operational label must include source asset ID/hash, product/topic, one of the five approved source types, source/evidence reference, generator/rule/equation and version where applicable, configuration, timestamp, uncertainty, label state and transformation lineage. Unknown, conflicting or unsupported cases must be UNKNOWN/ABSTAIN.

## Label state vocabulary

SENSOR_DERIVED, GEOMETRY_DERIVED, DETERMINISTIC_RULE, PHYSICS_DERIVED, TRACEABLE_METADATA, SYNTHETIC_GROUND_TRUTH (only when derived through an approved source), UNKNOWN, NOT_VISIBLE, NOT_APPLICABLE, AMBIGUOUS, ABSTAIN. PSEUDO_LABEL and human annotation are prohibited states.

Use UNKNOWN or abstention when evidence is insufficient, out of distribution, conflicting or below the calibrated threshold. Never force a class or fabricate a metric.

## Independent evaluation

Training labels must not be reused as independent evaluation ground truth. Evaluation must use a separate rights-cleared reference record, independent calibrated measurement, independently generated geometry/physics reference, or controlled synthetic test scene with known ground truth and leakage-safe grouped holdouts. A sensor/rule that generated the operational label cannot validate that same label. If no independent reference exists, report NOT_EVALUABLE. Never score a model solely against its own generated labels. If no independent reference exists, report NOT_EVALUABLE and state the evidence gap.

## P01–P12 automatic method map

| Topic | Automatic evidence / label strategy |
|---|---|
| P01 Coconut visual maturity | Visual/temporal appearance classification for Young Green, Mature Green, Yellow and Brown; UNKNOWN allowed. Do not equate colour with biological maturity. |
| P02 Coconut 3D localization | Calibrated RGB-D/stereo/LiDAR, multi-view geometry and measured reference coordinates. |
| P03 HOME indoor perception | Automatic object/zone detection, segmentation and anonymous occupancy geometry. |
| P04 HOME privacy/edge | Programmatic privacy transformations, synthetic attack cases and runtime telemetry. |
| P05 Sentinel terrain/anomaly | Open-set visual perception, terrain geometry and sensor-health rules. |
| P06 Sentinel mobility/stability | Simulation plus synchronized IMU, joint, contact and force telemetry. |
| P07 NOMAD navigation | Free-space and obstacle geometry, depth/LiDAR and anonymous trajectory analytics. |
| P08 NOMAD wheel-terrain | Wheel encoders, motor telemetry, IMU, odometry and calibrated slip/traction calculations. |
| P09 SUV temporal hazards | Automatic detection/tracking, temporal consistency and measured distance references. |
| P10 SUV ECHO-Safe | Programmatic evidence sufficiency, contradiction, uncertainty and abstention tests. |
| P11 Scooter flood hazard/depth | Automatic water-region detection; metric depth requires calibrated gauge/depth/range evidence. |
| P12 Scooter dynamics | Synchronized vehicle telemetry, physics-derived state and simulation ground truth. |

## Rights, privacy and origin

Zero human labeling does not relax zero-cost, lawful-access, commercial AI-training rights, provenance, privacy, security, task-fit, source/asset review, quarantine, checksum or PUI89 origin/control restrictions. An open download or public webpage is not automatic permission to train.

## Reporting and acceptance

Track DOCUMENTED, IMPLEMENTED, TESTED and VALIDATED separately. A policy, schema, registry entry or source candidate is not proof of data acquisition or a successful model run.

**Acceptance:** zero human annotation and zero pseudo-labels across all 72 workstreams; operational labels originate only from the five approved sources; traceable provenance; independent evaluation references; UNKNOWN/ABSTAIN/NOT_EVALUABLE when evidence is insufficient.
