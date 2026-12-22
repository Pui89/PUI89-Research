# PIRB Seven-Dimension Test Protocol
**Version 0.1 | Proposed; execution not verified**

## Common preconditions
Record topic/product, ODD, generator and validator versions, data/model hashes, seed, split, environment, units, coordinate frames, thresholds and exclusions. Use a locked test set. GT must derive from simulator state, geometry, physics, direct measurements or deterministic rules—not model predictions, human labels or pseudo-labels.

## P1 — Perception accuracy
Choose task-appropriate measures: classification precision/recall/F1/accuracy; segmentation IoU; regression MAE/RMSE; event precision/recall and detection lead time. Report classwise and per-condition results, support, confusion matrix and confidence intervals. Keep UNKNOWN cases explicit.

## P2 — Physical consistency
Predefine equations, units, frames, tolerances and valid range. Measure constraint violation rate and magnitude, plus geometric/reprojection/kinematic error as appropriate. Include boundary and physically invalid inputs. Simulator parameters are not real-world measurements.

## P3 — Counterfactual consistency
Create paired scenes differing in one declared intervention while nuisance factors remain fixed. Record intervention, expected direction/range and causal assumptions. Measure counterfactual error and sensitivity. Test monotonicity only where physics justifies it; otherwise mark NOT APPLICABLE. Also measure invariance under nuisance-only changes.

## P4 — Uncertainty calibration
Calibrate on validation data only. Classification: ECE, Brier score, reliability diagrams and classwise calibration. Regression: prediction-interval coverage and width. Report risk–coverage where abstention exists. Include OOD/fault conditions; confidence is not a safety certificate.

## P5 — Fault tolerance
Inject applicable dropout, delay, noise, drift, saturation, stuck-at, calibration error, corrupted metadata and sensor disagreement. Measure fault detection rate/recall, false alarms, detection delay and performance degradation against nominal. Report fault type and severity separately. Invalid/stale data must not be silently accepted.

## P6 — Generalization
Use scene/episode/site/environment/entity-disjoint splits. Hold out domains such as lighting, terrain, room layout, payload, weather, road geometry or sensor configuration. Report cross-domain metrics and OOD AUROC/AUPRC/FPR or detection rate. Avoid frame-level leakage. Separate synthetic generalization from real-data evaluation.

## P7 — Recovery and abstention
Define supported, unsupported and UNKNOWN states. Measure abstention coverage, selective risk, risk–coverage, UNKNOWN detection recall, false acceptance and unsafe decision rate. Define recovery start/end state, allowed action, timeout and success condition before simulation. Recovery success is NOT APPLICABLE without an explicit recovery mechanism and valid simulator.

## Per-dimension report
Record protocol ID, applicability, hypothesis, scenarios, GT source, formula, threshold, sample count, confidence interval, result, artifact hashes, limitations, reviewer and status (NOT TESTED / PASS / HOLD / REJECT).
