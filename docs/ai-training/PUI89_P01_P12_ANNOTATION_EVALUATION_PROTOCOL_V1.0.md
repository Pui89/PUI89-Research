# PUI89 P01–P12 Annotation and Evaluation Protocols v1.0

**Status:** Proposed technical protocol. Not a claim of dataset availability, completed annotation, model training, or validated performance.

## Common annotation rules
- Preserve original asset identifiers and immutable source references; never overwrite originals.
- Every annotation must link to source asset, capture group, annotation version, annotator pseudonym, review status and rights record.
- Use `unknown` / `not_visible` / `insufficient_evidence` rather than guessing.
- Keep maturity distinct from harvest readiness; keep hazard detection distinct from risk/action recommendation.
- For video, annotate temporal intervals and tracks, not isolated sampled frames only.
- For 3D data, record coordinate frame, units, calibration reference and uncertainty.
- Use double annotation on safety-critical or ambiguous samples and adjudicate disagreements.
- Do not collect identity labels for AI HOME. Avoid unnecessary faces, plates, audio and personal identifiers; redact where appropriate.
- Split by independent capture group (orchard/site, building/site, robot mission, vehicle/day/route, rider/vehicle/session), not random frame split.
- Freeze the test set before model selection. Report class imbalance and missing-condition coverage.

## Workstream protocols

| ID | Annotation target | Primary metrics | Critical stress tests |
|---|---|---|---|
| P01 | Four-stage coconut maturity; fruit instance, visibility, expert confidence | Macro-F1, per-class recall, ECE, risk–coverage | Mixed bunches, shade, backlight, distance, occlusion, cultivar/season shift |
| P02 | Fruit/bunch instances, count visibility, 3D target position and uncertainty | AP50:95, count MAE, 3D position error | Dense bunches, overlap, partial visibility, camera/depth calibration drift |
| P03 | Identity-free indoor hazards and spatial regions | mAP/mIoU, hazard recall, false alarms, privacy audit | Glass/reflections, low light, crowds, narrow corridors, unusual obstacles |
| P04 | Free space, dynamic obstacles, route and safe-hold events | Navigation success, clearance, safe-hold precision/recall, intervention | Doorways, moving people, blocked exits, sensor dropout, ambiguous space |
| P05 | Terrain classes, obstacles, slip events from RGB-D/LiDAR/IMU | mIoU, obstacle recall, slip AUPRC, calibration | Wet grass, mud, gravel, slope, steps, loose surfaces, sensor contamination |
| P06 | Stability state, disturbance, balance-loss risk and recovery outcome | AUROC/AUPRC, false alarms/hour, lead time, recovery success | Payload shift, uneven contact, slope transitions, sensor latency/dropout |
| P07 | Free-space and four-wheel traversability, slope/step/clearance | mIoU, macro-F1, obstacle recall, calibration | Thresholds, ramps, rough floors, wet ground, tight turns, low-clearance passages |
| P08 | Wheel slip/blockage/traction loss/stuck events with temporal context | Event AUPRC, failure lead time, false alarms/hour | Surface transitions, wheel obstruction, load variation, wheel odometry faults |
| P09 | Road hazard objects/tracks, evidence and future hazard state | mAP, IDF1, ADE/FDE, Brier, ECE, risk recall | Rain/night/glare, standing water, potholes, occlusion, roadworks, sensor disagreement |
| P10 | Claims, supporting/counter evidence, missing evidence, abstention | Selective risk, coverage, contradiction F1, calibration, false-safe rate | Conflicting sensors, stale evidence, missing modalities, OOD and adversarial ambiguity |
| P11 | Water/road masks, water-depth estimate, unsafe hazard class | mIoU, depth MAE, unsafe-hazard recall, calibration | Rain splash, reflections, night, unknown road geometry, moving water, depth reference error |
| P12 | Past state + action context → future two-wheeler state and uncertainty | ADE/FDE, state RMSE, risk AUPRC, calibration, OOD abstention | Wet/dry transitions, braking/turning, load changes, low friction, sensor delay |

## Minimum reporting package per experiment
1. Dataset manifest hash, rights register IDs and split/group counts.
2. Label guide version, inter-annotator agreement and adjudication log.
3. Baseline definition, model/code/config hashes, seed and compute environment.
4. Overall and per-class metrics with confidence intervals where feasible.
5. Calibration, uncertainty, abstention, OOD and failure-case analysis.
6. Ablations and comparison against relevant simple/strong baselines.
7. Limitations, known dataset bias, safety boundary and model card.
8. Reproduction command and exact permitted data/model/tool licences.

## Release gates
- G1 rights + provenance + origin/control: PASS required.
- G2 privacy/consent + data governance: PASS required.
- G3 annotation quality + leakage audit: PASS required.
- G4 baseline + evaluation protocol preregistered: PASS required.
- G5 model performance and safety review: independent evidence required.
- G6 commercial deployment rights and product validation: separate approval required.

A model score alone never establishes product readiness or safety.
