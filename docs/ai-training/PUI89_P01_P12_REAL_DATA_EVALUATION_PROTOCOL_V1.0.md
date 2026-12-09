# PUI89 P01-P12 Validation & Evaluation Protocol v1.0

**Scope: acceptance criteria for real-data evaluation. Synthetic smoke tests are plumbing tests only.**

| ID | Product | Primary real-data metrics | Required stress / slice evaluation |
|---|---|---|---|
| P01 | Coconut Harvest AI | Macro-F1, per-class precision/recall, balanced accuracy, calibration (ECE), abstention risk-coverage | Four maturity classes, cultivar/site/season/lighting/distance, occlusion, mixed bunches; expert agreement |
| P02 | Coconut Harvest AI | Detection mAP50:95, count MAE, 3D localisation error (cm), harvest-target precision/recall | Occlusion, overlapping fruit, bunch density, camera pose, range/depth uncertainty |
| P03 | AI HOME | Hazard detection mAP, class-wise recall, false alarms/hour, privacy leakage audit | Corridor/lobby/doorway, lighting, reflective surfaces, mobility aids, no identity inference |
| P04 | AI HOME | Navigation success, collision/near-miss rate, intervention rate, safe-hold precision/recall, time-to-goal | Human density, crossing/occlusion, blocked routes, sensor dropout, emergency stop |
| P05 | Sentinel | Terrain class macro-F1, traversability AUROC, slip-event F1, calibration | Mud/grass/gravel/slope/wet terrain, payload, lighting, sensor contamination |
| P06 | Sentinel | Instability-event PR-AUC/F1, prediction lead time, false alarms/hour, recovery success | Slopes, turning, impacts, payload shift, actuator/sensor faults; simulation and physical tests separate |
| P07 | NOMAD | Free-space IoU, traversability IoU/AUROC, obstacle recall, clearance error | Indoor/outdoor transitions, ramps, thresholds, clutter, low obstacles, floor reflections |
| P08 | NOMAD | Slip-event F1, mobility-failure recall, wheel-speed residual, intervention rate | Floor materials, ramp grade, payload, wheel wear, wet/loose surfaces |
| P09 | Global SUV | Hazard mAP/F1, temporal anticipation lead time, risk calibration, false alerts/hour | Rain/night/flood/glare, road types, sensor dropout, vehicle/platform/domain shift |
| P10 | Global SUV | Risk AUROC/PR-AUC, evidence-grounding accuracy, abstention precision/recall, calibration | Missing/conflicting evidence, out-of-distribution cases, adversarial/weather degradation |
| P11 | Scooter | Water-depth MAE/RMSE, flood-hazard recall, calibration, risk false-negative rate | Water colour/turbidity, reflections, rain/night, road camber, calibrated depth references |
| P12 | Scooter | Future-state MAE/RMSE by horizon, trajectory error, calibration, intervention lead time | Speed/load/tyre/road variation, braking/turning, wet road, sensor latency and dropout |

## Mandatory evaluation design
1. Freeze data and licence evidence before feature extraction or training; no train use while any rights, provenance, privacy, control or processing field is HOLD.
2. Split by independent orchard/site, home/building, route, robot session, vehicle, rider and capture date as appropriate. Never split adjacent frames from one capture across train/test.
3. Maintain a locked test set. Use validation for model selection; never tune against test results.
4. Report class counts, missingness, label agreement, duplicate/hash checks, confidence intervals and per-domain slices.
5. Compare simple baseline, task-specific baseline and strongest legally cleared baseline. Record exact versions, seeds, parameters and hardware/software environment.
6. Include ablations for modalities, uncertainty, temporal context and safety gates. Report latency, memory and CPU/GPU/NPU requirements separately.
7. For robotics/mobility, report simulation, bench, controlled physical and field results as separate evidence tiers. Never infer field safety from offline metrics.
8. Record failures, abstentions, unsafe false negatives, subgroup/domain gaps and limitations. No single aggregate score may hide critical failure modes.

## Current evaluation evidence
The synthetic smoke harness can verify that P01-P12 routes execute and emit generic train/validation/test metrics. It cannot validate any metric listed in the table against product reality. Real-data evaluation remains NOT STARTED until rights-cleared, annotated, group-split datasets exist.

## Reproducible synthetic route smoke
From the repository root:
```bash
python tools/training/run_all_synthetic_smoke.py --output reports/ai-training/local-smoke.json
python -m unittest tools.training.test_all_workstream_smoke -v
```
This generates 32 artificial feature-vector records per workstream (20 train / 6 validation / 6 test), checks the sample-level gates and runs the generic classification/regression baseline. It is only a software wiring test. The checked-in reference report is `reports/ai-training/PUI89_P01_P12_SYNTHETIC_SMOKE_REPORT_V1.0.json`. Do not use its scores in product claims, investor claims, safety cases or research conclusions.
