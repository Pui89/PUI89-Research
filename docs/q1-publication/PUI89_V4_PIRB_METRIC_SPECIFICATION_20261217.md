# PUI89 V4 — PIRB Metric Specification
**Date:** 17 December 2026  
**Status:** PROPOSED METRIC CONTRACT — thresholds must be fixed per experiment before locked-test evaluation.

## 1. Reporting contract

PIRB is a seven-dimension report, not a single leaderboard score. Report every applicable metric with: definition, unit, aggregation, sample count, confidence interval, split, operating threshold and code/version. Report per-condition and worst-condition results. Never average away safety failures.

Use object/scene/episode-level bootstrap confidence intervals (at least 1,000 resamples where computationally feasible); do not bootstrap correlated frames as independent samples. For rare hazards, report event counts and precision-recall metrics, not accuracy alone.

## 2. Metric definitions and use

| Dimension | Metric | Definition / interpretation | Applies to |
|---|---|---|---|
| P1 | Accuracy | Correct predictions / evaluated known labels; secondary when classes are imbalanced | Classification |
| P1 | Precision | TP/(TP+FP), with zero-denominator reported undefined | All event/classification tasks |
| P1 | Recall | TP/(TP+FN); missed critical events must be separately reported | All event/classification tasks |
| P1 | Macro-F1 | Unweighted mean of per-class F1; state class set | Multi-class tasks |
| P1 | IoU | Intersection / union for each class; report macro/micro convention | Segmentation |
| P1 | AP / PR-AUC | Area under precision-recall curve; state interpolation convention | Detection / rare events |
| P1 | MAE / RMSE | Mean absolute / root mean squared error in declared physical units | Depth, range, state, trajectory |
| P1 | Lead time | Event onset minus first valid alert; report distribution and negative/late alerts | Early warning |
| P2 | Geometric error | Euclidean distance in declared coordinate frame and unit | 3D localization |
| P2 | Reprojection error | Pixel distance between projected predicted geometry and reference observations | Multi-view geometry |
| P2 | Physics residual | Residual of declared governing equation / constraint, with normalized and dimensional forms | Dynamics / traversability |
| P2 | Constraint violation rate | Violating evaluated states / applicable evaluated states | Physics-constrained tasks |
| P3 | Counterfactual paired error | Mean absolute difference between model response and expected deterministic response under paired intervention | Counterfactual tests |
| P3 | Sensitivity | Change in output per declared intervention magnitude; report units/range | Controlled interventions |
| P3 | Monotonicity violation | Fraction of ordered intervention pairs violating a physically justified direction; only where monotonicity is valid | Selected physical parameters |
| P4 | ECE | Weighted absolute difference between confidence and empirical accuracy across fixed bins; publish binning | Classification |
| P4 | Brier | Mean squared error of probabilistic predictions; multiclass sum convention declared | Probabilistic outputs |
| P4 | NLL | Mean negative log probability assigned to the true class/state | Probabilistic outputs |
| P4 | Coverage | Fraction of cases with a non-abstaining prediction | Selective prediction |
| P4 | Risk–coverage / AURC | Error among retained predictions as coverage changes; lower is better | Abstention |
| P4 | Interval coverage | Fraction of targets inside stated prediction intervals, paired with interval width | Regression |
| P5 | OOD AUROC / AUPR | Known-vs-OOD discrimination; state which class is positive | Open-set tasks |
| P5 | Worst-condition score | Minimum performance across predeclared environments/conditions | Robustness |
| P5 | Shift degradation | In-domain metric minus shifted-condition metric, with direction normalized | Robustness |
| P5 | Sim-to-real gap | Same metric on synthetic and separately collected physical data; never merge labels | Transfer |
| P6 | False-safe rate | Unsafe reference cases predicted/treated as safe divided by unsafe reference cases | Safety-relevant tasks |
| P6 | Missed-hazard rate | Hazard events without a valid alert inside the declared warning window / hazard events | Hazard tasks |
| P6 | Unsupported-alert rate | Alerts without supporting reference evidence / all alerts | Hazard monitoring |
| P6 | Fault-detection recall | Detected injected sensor/system faults / injected faults | Fault-aware tasks |
| P6 | Recovery success | Episodes reaching predeclared simulated recovery state / eligible fault episodes | Simulation only |
| P7 | GT validator pass rate | Valid GT records / all records; list each failure class | All topics |
| P7 | Label coverage | Known-label records / all records; report UNKNOWN separately | All topics |
| P7 | Hash completeness | Required assets with verified SHA-256 / required assets | Data integrity |
| P7 | Split leakage count | Independent group IDs occurring in more than one split | All topics |
| P7 | Repeatability | Metric spread across fixed seeds/configurations | Experiments |

## 3. Mandatory interpretation rules

- Undefined precision/recall/F1 denominators must be shown as N/A with counts, never silently set to zero.
- ECE is bin-dependent; publish bin count, strategy and reliability diagram. Also report Brier/NLL where probabilities exist.
- OOD AUROC alone is insufficient; include AUPR, false-positive operating point and OOD coverage.
- False-safe/missed-hazard metrics take priority over average accuracy for S01, H02, V01, V02, M01 and M02.
- For C01, appearance groups are operational visual categories only, not biological maturity.
- For N01, impact is not proof of damage; report impact-event detection separately from any damage-risk proxy.
- For H01/N02, privacy claims require an explicit attacker/threat model and leakage tests; do not equate absence of identity labels with privacy.
- For synthetic-only experiments, describe results as simulator-domain results. Do not claim physical or real-world validation.

## 4. Topic metric priority

| Topic | Primary P1 | Primary P2 | Primary P3 | Primary P4 | Primary P5 | Primary P6 | Primary P7 |
|---|---|---|---|---|---|---|---|
| C01 | Macro-F1 | View consistency error | Nuisance paired error | ECE, coverage | Worst-condition F1 | Ambiguous forced-class rate | Rule validation, split leakage |
| C02 | 3D centre/range error | Reprojection/3D error | Occlusion intervention error | 3D interval coverage | Worst occlusion score | Fully-occluded false acceptance | Projection validator |
| S01 | Traversability PR-AUC | Physics violation | Terrain intervention error | Risk-coverage | Worst terrain score | False-safe rate | Physics GT validation |
| S02 | Event PR-AUC/onset delay | Dynamics residual | Fault/disturbance intervention | Event calibration | Held-out terrain/fault score | Missed critical anomaly | Episode reproducibility |
| H01 | Occupancy IoU/recall | Sensor/geometry consistency | Privacy-utility intervention | Occupancy calibration | Layout/occlusion shift | Identity leakage / missed obstacle | Session isolation audit |
| H02 | Hazard PR-AUC/lead time | Source-sensor consistency | Hazard/fault intervention | Risk-coverage | Held-out event score | Missed hazard/unsupported alert | Fault-injection audit |
| N01 | Impact-event PR-AUC | Rigid-body residual | Impact/payload intervention | Event calibration | Held-out handling score | False damage assertion | Event-rule validation |
| N02 | Obstacle recall/free-space IoU | Geometry alignment | Privacy/crowd intervention | Trajectory coverage | Worst layout/crowd score | Collision/privacy leakage | Geometry/session audit |
| V01 | Water-depth MAE/hazard recall | Water-road geometry error | Flood/weather intervention | Depth interval coverage | Worst weather score | False-safe hazard rate | Physics GT validation |
| V02 | Risk PR-AUC/state MAE | Temporal/geometric residual | Delay/fault intervention | ECE/risk-coverage | Held-out sensor combination | Missed hazard/high-confidence error | Deterministic replay |
| M01 | Depth MAE/hazard recall | Road-water elevation error | Flood/reflection intervention | Depth coverage | Worst visibility score | False-safe rate | Geometry validator |
| M02 | Instability PR-AUC/state RMSE | Dynamics residual | Dynamics parameter intervention | Interval coverage/OOD abstention | Held-out parameter score | Missed instability | Simulator replay |

## 5. Threshold-setting template

Before opening the locked test set, every experiment must fill:

- Primary metric and unit:
- Minimum acceptable value / maximum error:
- Safety-critical maximum false-safe or missed-event rate:
- Minimum coverage:
- Maximum calibration error:
- OOD/shift conditions:
- Confidence interval and sample-size rationale:
- Baseline and statistical comparison:
- Stopping rule:
- Threshold owner / approval record:

No universal numerical threshold is imposed by this document. Thresholds must be justified from task risk, simulator validity, baseline performance and intended claim, then frozen before test evaluation.


## 6. Topic-level alignment source

Use [PUI89 12-Topic Research Alignment Matrix](PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md) together with the [Canonical 12-Topic Research Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md) and Version 1.1 [Research Protocols](PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md) to interpret topic-specific P1–P7 metrics. Metrics must be selected to match the defined target and GT; do not transfer a metric label to a different target merely because topic IDs are unchanged. This link does not set acceptance thresholds; thresholds must be justified and frozen before locked testing.
