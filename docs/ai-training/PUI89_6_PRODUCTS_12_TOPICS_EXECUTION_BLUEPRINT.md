# PUI89 — Six Products × Twelve Research Topics: Execution Blueprint
Updated: 2026-12-13
Repository: Pui89/PUI89-Research
Branch: feature/global-real-media-intake-policy-v2

## Executive decision

Run one Shared AI Core with 12 independently measurable workstreams. Reuse common ingestion, provenance, annotation, splits, model registry, inference, evaluation, and reporting. Do not force one model to solve all tasks. Start with reproducible CPU baselines and synthetic/interface tests; promote a workstream to real-data training only after asset-level rights, provenance, privacy, control/jurisdiction, split, and Founder approval gates pass.

Current verified baseline from CI: 24 synthetic smoke experiments passed. This is engineering verification only, not real-data model performance. Approved real assets: 0; approved model binaries: 0; real-data training runs: 0; field validations: 0.

## Portfolio execution map

| Product | Workstreams | First demonstrator | Key modalities |
|---|---|---|---|
| Coconut Harvest AI | P01, P02 | Four-stage bunch-state classification + 3D bunch localization simulation | RGB/video, depth, LiDAR |
| AI HOME | P03, P04 | Identity-free hazard alerts + indoor traversability state | RGB/depth, temporal |
| PUI89 Sentinel | P05, P06 | Terrain class map + stability/recovery event detector | RGB/video, LiDAR, IMU |
| AI NOMAD | P07, P08 | Surface traversability + wheel slip/stall event detection | RGB/depth, wheel odometry, IMU |
| PUI89 AI Global SUV | P09, P10 | Road hazard timeline + evidence-linked risk estimate | RGB/video, LiDAR, vehicle sensors |
| PUI89 AI Step-Through Scooter | P11, P12 | Flood-depth estimate + safe/unsafe action-conditioned state | RGB/video, depth, wheel/vehicle sensors |

## Twelve workstream specifications

### P01 — Coconut maturity and bunch-state perception
- Output: four maturity classes (Young Green, Mature Green, Yellow, Brown), plus Mixed/uncertain state where bunch-level appearance is mixed; confidence and abstention.
- Inputs: orchard images/video; optional temporal frames.
- Baselines: colour/texture feature baseline; compact image classifier only after model-origin and license gates.
- Labels: bunch-level maturity, per-fruit stage when visible, occlusion, lighting, cultivar/region metadata only when known.
- Metrics: macro-F1, per-class precision/recall, confusion matrix, calibration error, abstention coverage, performance by lighting and distance.
- Safety: classifier advises; it does not actuate a cutting mechanism.

### P02 — Coconut bunch localization
- Output: 2D bounding geometry and calibrated 3D position/uncertainty for a visible bunch.
- Inputs: RGB plus calibrated depth or LiDAR; camera intrinsics/extrinsics.
- Baselines: geometric depth projection; detector plus depth fusion after rights-cleared data.
- Labels: box/mask, keypoints or center, depth reference, calibration metadata.
- Metrics: AP50/AP75, center error in cm, 3D position error, valid-depth rate, uncertainty coverage.
- Safety: localization must be validated against measured orchard references before any harvest motion.

### P03 — AI HOME identity-free indoor hazard perception
- Output: hazard classes and regions without face recognition or identity inference.
- Inputs: RGB/depth/thermal if lawfully collected.
- Baselines: rule-based depth/geometry hazard baseline; segmentation/detection after clearance.
- Labels: spill, obstacle, smoke/fire indicator where appropriate, open-edge/blocked-path, hazard mask and severity.
- Metrics: per-class precision/recall, mAP or mIoU, false alerts per hour, missed-hazard rate, latency.
- Privacy: no face ID, identity tracking, private-room surveillance, or enforcement.

### P04 — AI HOME indoor navigation state
- Output: free/blocked/uncertain traversability map and local navigation state.
- Inputs: depth, RGB, odometry/IMU where available.
- Baselines: occupancy-grid and depth-threshold baseline.
- Labels: free space, obstacle, slope/step, doorway, temporary blockage.
- Metrics: traversability IoU, obstacle recall, map consistency, localization drift, route completion in simulation.
- Safety: stop/ask for help on low confidence; do not claim safe navigation from synthetic tests.

### P05 — PUI89 Sentinel all-terrain classification
- Output: terrain classes and obstacle regions for inspection mobility.
- Inputs: RGB/video, depth/LiDAR.
- Baselines: geometric terrain features and classical classifier.
- Labels: firm ground, loose soil, grass, mud, gravel, rock, standing water, ditch/edge, obstacle.
- Metrics: macro-F1, mIoU, obstacle recall, distance-stratified performance, latency.
- Scope: mobility and inspection only; not narcotics detection or X-ray inspection.

### P06 — PUI89 Sentinel stability, disturbance and recovery events
- Output: temporal events such as slip, stumble, tilt, blocked motion, recovery attempt, and stable/unstable state.
- Inputs: IMU, joint/actuator telemetry, wheel/foot contact if available, video as optional context.
- Baselines: threshold/event rules and temporal feature classifier.
- Labels: synchronized event intervals, severity, recovery outcome.
- Metrics: event F1, onset/offset error, false events per operating hour, detection latency, recovery-state accuracy.
- Safety: validate with controlled low-energy tests before field operation.

### P07 — AI NOMAD traversability and path surface classification
- Output: local path surface classes, obstacle map, traversability score.
- Inputs: RGB/depth, wheel odometry and IMU.
- Baselines: depth geometry + occupancy grid.
- Labels: smooth floor, carpet, threshold, ramp, curb, gravel, wet/slippery indicator only where observable, obstacle.
- Metrics: macro-F1, traversability IoU, obstacle recall, path success in simulation, latency.
- Scope: suitcase companion mobility; do not assume stairs or outdoor all-terrain capability.

### P08 — AI NOMAD wheel and terrain failure events
- Output: wheel stall, slip, repeated impact, excessive current/temperature (if instrumented), blocked wheel, tip-risk event.
- Inputs: wheel speed/odometry, motor current/temperature, IMU; video optional.
- Baselines: rule-based anomaly detector; temporal classifier after labelled logs.
- Labels: event start/end, wheel identity, severity, recovery outcome.
- Metrics: event precision/recall, false alarms per hour, detection latency, time-to-stop, recovery success.
- Safety: no remote activation of cameras; local sensing and alerts only.

### P09 — PUI89 AI Global SUV temporal road hazard perception
- Output: tracked road hazards with time-to-collision or distance uncertainty when sensor geometry supports it.
- Inputs: RGB/video, LiDAR/radar/vehicle signals where available.
- Baselines: frame-level detector + temporal association; geometry-based distance baseline.
- Labels: object class, track ID, position, visibility/occlusion, hazard event.
- Metrics: mAP, HOTA/IDF1, distance error, hazard recall, latency, performance by weather/lighting.
- Safety: advisory only; no autonomous control claim.

### P10 — PUI89 AI Global SUV evidence-conditioned risk assessment
- Output: calibrated risk level with explicit supporting sensor observations and uncertainty.
- Inputs: synchronized perception outputs, vehicle state, road/weather observations.
- Baselines: transparent rule-based risk score before learned fusion.
- Labels: risk event, evidence references, severity, outcome, uncertainty.
- Metrics: AUROC/AUPRC, Brier score, calibration error, false-negative rate at selected operating points, evidence completeness.
- Safety: every risk result must link to evidence; advisory only.

### P11 — PUI89 AI Step-Through Scooter flood-depth estimation
- Output: estimated water depth and uncertainty relative to fixed vehicle reference points; out-of-range/unknown state.
- Inputs: camera with known geometry, depth sensor if available, wheel/vehicle reference dimensions.
- Baselines: geometric waterline estimate with calibration.
- Labels: measured water depth, camera pose, surface condition, reference marker, visibility.
- Metrics: MAE/RMSE in cm, error by lighting/turbidity, out-of-range detection, uncertainty coverage.
- Safety: 20 cm is a design target, not a validated safe wading capability. Estimation must not instruct riding through floodwater.

### P12 — PUI89 AI Step-Through Scooter action-conditioned future state
- Output: predicted near-future state under explicitly defined actions, with uncertainty and hazard flags.
- Inputs: temporal camera, speed, steering/brake/throttle and IMU signals where available.
- Baselines: kinematic prediction and rule-based state transition.
- Labels: action interval, observed next state, hazard, prediction horizon.
- Metrics: ADE/FDE where trajectory applies, state classification F1, calibration, hazard recall, performance by speed/surface.
- Safety: offline research and advisory evaluation only; no control authority.

## Shared AI Core — common platform contracts

1. **Ingestion:** immutable asset ID, source URL, publisher, capture date, source country, beneficial owner/controller, processing jurisdiction, file hash, media type, and chain-of-custody record.
2. **Rights gate:** commercial use, AI training, adaptation, redistribution/derived-output terms, privacy/consent and evidence references checked per asset and dataset revision.
3. **Quarantine:** downloaded assets remain QUARANTINED_NOT_TRAIN_READY until review. China-origin real media may be reviewed at asset level; China beneficial ownership/control or China processing remains prohibited.
4. **Annotation:** versioned label schema per workstream; annotator/reviewer, disagreement and adjudication records.
5. **Splits:** group by source, subject/site, sequence and time to prevent leakage; freeze train/validation/test manifests and hashes before training.
6. **Model registry:** exact model/revision/file hash, license, owner/controller, code/dependencies, runtime, hardware, training config and provenance.
7. **Training:** zero-cost approved compute only; log seed, code commit, data manifest hash, model hash, config, metrics and artifact hash.
8. **Inference:** versioned input/output schema; save confidence, uncertainty, latency, abstention and traceable model/data IDs.
9. **Evaluation:** held-out test only once for final reporting; include per-class metrics, subgroup/condition slices, calibration, failure cases and limitations.
10. **Promotion:** separate gates for research baseline, lab demonstrator, controlled prototype, and field-validated product. A passed CI is not a product validation.

## Priority order for maximum speed

- **Wave A — quickest shared perception foundation:** P01, P03, P05, P07, P09, P11. Build common image/video ingestion, classification/segmentation, annotation schemas and evaluation reports.
- **Wave B — geometry and localization:** P02, P04, P07, P09, P11. Add camera calibration, depth/LiDAR geometry and uncertainty.
- **Wave C — temporal and sensor fusion:** P06, P08, P10, P12. Add synchronized telemetry, event windows, sequence splits and temporal evaluation.

Waves overlap; all 12 remain active. Do not hold a workstream merely because another needs a different sensor.

## Immediate executable work without external assets

- Keep CI limited to CPU/synthetic/interface verification; do not add unapproved Actions or paid compute.
- Add schema tests for all 12 label formats, split-leakage tests, inference I/O contract tests, metric calculation tests, and model-registry provenance tests.
- Produce per-workstream empty intake manifests and annotation templates so any cleared asset can be processed without redesign.
- Use public documentation/catalogues for discovery only until publisher terms and item-level rights are proven.
- Do not download or train on candidate data/model binaries currently marked HOLD/REJECT.

## Promotion gates and status vocabulary

- **PASS:** evidence satisfies the specific gate.
- **CONDITIONAL:** potentially usable after named evidence is supplied.
- **HOLD:** unresolved legal, provenance, privacy, origin/control, dependency or technical question.
- **REJECT:** conflicts with mandatory policy.
- **IMPLEMENTED:** code or process exists.
- **TESTED:** specified tests ran and passed.
- **VALIDATED:** independent, representative real-world evidence supports the stated performance.

A workstream may be IMPLEMENTED and TESTED while real-data training remains BLOCKED. Never report a synthetic baseline as a trained product model.

## Next decision needed from Founder

No decision is needed to continue non-destructive engineering work on the existing feature branch. Any merge, deployment, paid resource, new external dependency, or training/download approval remains subject to the existing Founder approval policy.
