# PUI89 Zero Human Labeling Research Standard — 6 Products × 12 Topics

**Founder directive:** 2026-12-13  
**Scope:** Every active product and all 72 product-topic workstreams.  
**Status:** Approved requirement; not evidence of completed data acquisition, training or validation.

## Mandatory prohibition

No human or contractor may manually label or annotate images, video frames, objects, bounding boxes, segmentation masks, keypoints, tracks, classes, events or per-sample records for PUI89. Do not create annotation jobs, annotation task assignments, human label queues, manual review queues for individual image labels, or annotator-agreement targets.

Human governance remains permitted for data rights, privacy, security, safety, project scope and release decisions. Such governance must not turn into manual per-image labeling.

## Automatic alternatives

Select methods appropriate to each topic:
- pretrained detectors, segmenters, classifiers and trackers after rights/origin/security review;
- self-supervised or unsupervised representation learning;
- weak supervision and programmatic labeling functions;
- confidence-gated pseudo-labeling with temporal consistency and model disagreement checks;
- geometry and calibrated RGB-D, stereo, LiDAR, IMU, odometry and physical sensor measurements;
- physics-based rules and simulation/synthetic data with recorded generator settings and known synthetic ground truth;
- pre-existing third-party labels only where exact dataset and asset rights allow commercial AI training.

Each generated label must include source asset ID/hash, product/topic, generator/model/rule and version, configuration, timestamp, confidence/uncertainty, label state and transformation lineage.

## Label state vocabulary

AUTO_GENERATED, PSEUDO_LABEL, WEAK_LABEL, SENSOR_DERIVED, SYNTHETIC_GROUND_TRUTH, EXTERNAL_REFERENCE_LABEL, UNKNOWN, NOT_VISIBLE, NOT_APPLICABLE, AMBIGUOUS.

Use UNKNOWN or abstention when evidence is insufficient, out of distribution, conflicting or below the calibrated threshold. Never force a class or fabricate a metric.

## Independent evaluation

Machine-generated training labels are not independent ground truth. Evaluation must use suitable rights-cleared existing reference labels, calibrated instruments, independent sensor measurements, synthetic test scenes with known ground truth, physical/geometric constraints and leakage-safe grouped holdouts. Never score a model solely against its own generated labels. If no independent reference exists, report NOT_EVALUABLE and state the evidence gap.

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

**Acceptance:** zero manual image/video annotation across all 72 workstreams; traceable automatic labels; no self-evaluation against generated training labels; UNKNOWN/NOT_EVALUABLE when evidence is insufficient.
