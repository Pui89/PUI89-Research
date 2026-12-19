# PUI89 Shared 4D Spatiotemporal Physical Intelligence Methodology

**Date:** 2026-12-19  
**Status:** DOCUMENTED / PROPOSED — implementation, experiments and independent validation NOT YET VERIFIED.  
**Scope:** Shared methodology for the 12-topic Q1 working scope in the companion novelty register. This document does not create a new product, research topic or novelty claim.

## 1. Definition and boundary

For this programme, **4D means spatial state (2D or 3D, as appropriate) evolving over time**. It is a spatiotemporal representation, not a claim of a fourth physical spatial dimension.

A generic state is:

\[
\mathcal{X}_{t} = \{G_t, O_t, M_t, S_t, U_t, Q_t\}
\]

where the terms represent geometry, objects/events, motion, sensor evidence, uncertainty and evidence-quality/fault state at time \(t\). Each topic must use only the components required by its research question. A task that does not require 3D geometry must not add 3D merely for branding.

4D is a **shared research method and evaluation lens**, not automatically a novel contribution. Novelty must be established separately for each topic through claim-level literature and patent review.

## 2. Shared processing pipeline

1. **Acquire and preserve evidence:** retain original timestamps, sensor identifiers, calibration versions, coordinate-frame definitions, provenance and file hashes.
2. **Validate time:** distinguish event time from arrival/processing time; detect clock offset, drift, duplicate, stale and out-of-order samples.
3. **Calibrate and transform:** apply documented intrinsics/extrinsics and coordinate transforms. Unknown or expired calibration must be surfaced, not silently assumed.
4. **Align modalities:** synchronize RGB/video, depth/RGB-D, LiDAR, IMU, contact/force, odometry/joints and product-specific telemetry where available. Do not require every modality for every topic.
5. **Construct temporal windows:** define window length, stride, sampling policy, event-boundary rules and missing-data policy before evaluation.
6. **Estimate spatial-temporal state:** track relevant geometry, occupancy, motion, contact, hazards or events using a topic-specific method.
7. **Propagate uncertainty:** carry measurement, calibration, timing and model uncertainty into downstream estimates; avoid presenting unsupported point estimates as certain.
8. **Handle faults and abstain:** identify missing, stale, contradictory, saturated or implausible sensor evidence. Emit **UNKNOWN / ABSTAIN** when evidence is insufficient.
9. **Evaluate and preserve traceability:** connect each prediction to source samples, transformations, configuration, deterministic ground truth and reproducible run records.

## 3. Topic-specific 4D mapping

| Topic | Spatial-temporal state / output | Suitable deterministic or simulator ground truth | Core evaluation |
|---|---|---|---|
| C01 | Appearance-group evidence across views/frames; temporal consistency under viewpoint and illumination changes. 3D reconstruction is not mandatory. | Rendered appearance parameters, object identity in the synthetic scene and deterministic four-group rules. | Group accuracy, per-group precision/recall, sequence consistency, calibration and UNKNOWN quality under visual degradation. |
| C02 | Coconut target position, visible geometry and range evolving across camera poses and occlusion. | Known object geometry, scene transforms, camera calibration and rendered depth. | 3D position/range error, uncertainty coverage, performance by occlusion and calibration perturbation. |
| S01 | Terrain geometry and robot-conditioned support/traversability state over robot motion and gait phases. | Terrain mesh/height map, robot configuration, contact/support state and simulator state. | Traversability error, calibration, risk–coverage, false-safe rate and performance by terrain/gait. |
| S02 | Time-aligned robot vibration, contact/dynamics and fault-event sequence; separate terrain excitation from system anomaly. | Simulator dynamics, terrain excitation, contact forces and deterministic injected faults/events. | Event precision/recall, detection lead time, false alarms, attribution accuracy and fault robustness. |
| H01 | Identity-free occupancy and environmental geometry over time; avoid persistent identity tracking. | Simulator occupancy geometry, agent positions, obstacles and sensor state. | Occupancy accuracy, temporal consistency, privacy-leakage tests and utility under sensor degradation. |
| H02 | Indoor spatial occupancy, hazard evidence and navigation/safe-hold state over time. | Simulator hazard/event state, geometry, sensor response and deterministic fault injection. | Hazard precision/recall, false-release rate, safe-hold decision quality, latency and risk–coverage. |
| N01 | Luggage pose, inertial/contact evidence and handling-event sequence with uncertain event boundaries. | Rigid-body simulator state, contact events/impulses, sensor transforms and deterministic event rules. | Event classification, boundary error, impact-exposure estimation, cross-condition generalization and UNKNOWN quality. |
| N02* | Motion-compensated attribution of environmental hazards around moving luggage under an energy-constrained sensing budget; track hazard evidence relative to luggage motion over time. | Simulated luggage trajectory, environmental hazard geometry/state, sensor pose, timestamped observations and deterministic motion-compensation transforms. | Hazard attribution accuracy, relative-pose error, temporal alignment error, energy/latency trade-off, false attribution and UNKNOWN quality. |
| V01 | Vehicle-relative road/water geometry and hazard extent evolving along the vehicle trajectory. | Road elevation, water-surface geometry, camera calibration and simulator hazard state. | Geometry/depth error, hazard recall, range-stratified false-safe rate and adverse-condition robustness. |
| V02 | Asynchronous vehicle sensor evidence aligned by event time; risk state with explicit stale/fault/contradiction status. | Simulator world/vehicle state, event timestamps, calibration and deterministic sensor-fault injection. | Risk calibration, event-time alignment error, fault detection, stale-data abstention and risk–coverage. |
| M01 | Rider-view road/water geometry and changing water-depth estimate along the two-wheel trajectory. | Road profile/elevation, water-surface geometry and calibrated rider-view camera pose. | Depth error, hazard-boundary accuracy, pitch/mount sensitivity and range-stratified false-safe rate. |
| M02 | Two-wheel motion, lean/roll/yaw, contact and stability-event trajectory under road excitation and sensor faults. | Simulator vehicle/rider state, contact state, inputs, dynamics parameters and deterministic instability rules. | Event lead time, detection/false-alarm rates, disturbance-vs-fault attribution and fault robustness. |

These mappings use the 12-topic Q1 working scope recorded in the companion novelty register. N02 is included as a provisional candidate direction, not as a confirmed canonical title or novelty-cleared topic. Reconcile its final title and scope against the Founder-approved registry before manuscript use.

*N02 is a provisional candidate scope: “Motion-Compensated Environmental Hazard Attribution for Energy-Constrained Smart Luggage.” It remains subject to canonical title/scope approval and independent novelty review.*

## 4. Ground-truth policy

Permitted sources only:
- Synthetic scene geometry and simulator states.
- Physics and deterministic simulation rules.
- Direct sensor measurements and calibrated geometry.
- Robot/vehicle state, contact, force, joint and inertial measurements where available.
- Traceable metadata and controlled fault-injection records.

Prohibited:
- Human annotation or manual correction.
- AI-generated pseudo-labels or treating model predictions as ground truth.
- Filling unsupported values with guessed labels.

Keep synthetic, simulated and physical ground truth separate. Preserve units, coordinate frames, uncertainty, provenance and the exact rule or measurement that produced each label. If the evidence cannot support a label, use **UNKNOWN**.

## 5. Minimum experiment design

For each topic, predeclare:
- Research question, falsifiable hypothesis and primary endpoint.
- Spatial representation (2D/3D), temporal window, sampling rate and event definition.
- Sensor timing/calibration assumptions and missing/stale/fault handling.
- Deterministic GT generation and its independent checks.
- Train/validation/test grouping by scene, environment, session, object or route to prevent temporal and spatial leakage.
- Strong non-4D or single-frame baseline, relevant temporal baseline and modality ablations.
- Stress tests for timing offset/drift, calibration perturbation, occlusion/visibility, sensor dropout, stale data and contradictory evidence as applicable.
- Per-topic metrics, confidence intervals, effect sizes, resource/latency measurements and failure analysis.

A claimed benefit from 4D must be demonstrated against a fair baseline. Report cases where temporal integration makes performance worse, increases latency or propagates errors.

## 6. Cross-topic evaluation dimensions

Use only dimensions relevant to each topic:
- Spatial accuracy: position, range, depth, geometry or occupancy error.
- Temporal accuracy: event-boundary error, delay, lead time and temporal consistency.
- Uncertainty: calibration, coverage and risk–coverage behaviour.
- Reliability: fault detection, stale-data rejection, contradiction handling and UNKNOWN/abstention quality.
- Robustness: controlled shifts in viewpoint, motion, environment, timing, calibration and sensor availability.
- Efficiency: CPU/RAM, model size, throughput, energy estimate and end-to-end latency.

Do not compare unlike tasks using a single aggregate score. Define metric units, direction, aggregation and thresholds before running experiments.

## 7. Novelty and publication controls

- 4D/spatiotemporal processing is an established research area; adding time or multiple sensors alone is not a novelty claim.
- For each topic, identify the precise technical contribution and compare it with the closest papers, preprints, theses, standards, datasets and patent-family independent claims.
- Record search strings, dates, databases, closest-work feature matrix, priority dates, claim text, family/legal status and negative evidence.
- Keep each topic's novelty decision independent. The shared method cannot grant a topic Novelty PASS.
- All current novelty statuses remain **HOLD / NOT CLEARED** until the required claim-level evidence is completed.
- Q1 journal status and fit must be verified against authoritative current-year/category records before submission.

## 8. Resource and evidence constraints

Use a zero-cost-first, reproducible workflow: local CPU, free tools and available free-tier resources only. No paid APIs, paid cloud/GPU, paid datasets or Kaggle. No unapproved GitHub Actions, merges or deployments. Verify dataset commercial-use and AI-training rights, provenance, privacy and file-level SHA-256 before use. Keep non-media technology dependencies within PUI89's origin/control restrictions.

Evidence labels must remain explicit: **DOCUMENTED**, **IMPLEMENTED**, **TESTED**, **VALIDATED**, **NOT YET VERIFIED**. This document is a methodology specification only; it does not establish implementation, training, experiments, physical validation, novelty clearance or Q1 readiness.
