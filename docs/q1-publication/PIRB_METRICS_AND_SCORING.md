# PIRB Metrics and Scoring Rules
**Version 0.1 | Proposed definitions**

## Metric selection
Choose metrics appropriate to the task. State positive class, averaging method, units, denominator, UNKNOWN handling and confidence-interval method.

## P1 — Accuracy
Precision = TP/(TP+FP); recall = TP/(TP+FN); F1 = 2·precision·recall/(precision+recall); accuracy = (TP+TN)/(TP+FP+FN+TN). Segmentation IoU = intersection/union. Regression MAE = mean absolute error; RMSE = square root of mean squared error. Event tasks report event precision/recall and detection delay/lead time. Define zero-denominator handling.

## P2 — Physical consistency
Constraint violation rate = violating valid samples / valid evaluated samples. Report mean and high-percentile violation magnitude. Specify geometric error (e.g. 3D Euclidean position error, reprojection pixels, depth metres) and normalization scale before test.

## P3 — Counterfactual consistency
For paired intervention samples, counterfactual error measures the difference between observed model-output change and the pre-registered expected change. Sensitivity is output change per unit intervention. Monotonicity violation rate is the fraction of ordered pairs violating a physically justified relation; otherwise NOT APPLICABLE. Report invariance error for nuisance-only interventions.

## P4 — Calibration
ECE is the weighted absolute gap between mean confidence and empirical accuracy over declared bins. Brier score is mean squared probability error against the outcome vector. Name the calibration estimator; do not use “calibration error” without a definition. Regression reports prediction-interval coverage and width. Calibrate on validation data only.

## P5 — Fault tolerance
Fault detection rate/recall = detected injected faults / injected faults. Define false-alarm denominator and detection delay. For higher-is-better metrics, degradation = (nominal − faulty)/nominal; for lower-is-better metrics, state the reversed convention and report raw values. Stratify by fault type and severity.

## P6 — Generalization and OOD
Report held-out-domain performance and domain gap. OOD measures may include AUROC, AUPRC, false-positive rate at a fixed operating point, detection rate at a fixed false-positive rate and false acceptance rate. Define OOD status from scenario provenance, not model output.

## P7 — Abstention and recovery
Coverage = non-abstained cases / eligible cases. Selective risk is error/risk among non-abstained cases. Report risk–coverage, UNKNOWN detection recall and false acceptance. Unsafe decision rate = unsafe decisions / declared decision opportunities, with unsafe state defined independently. Recovery success = successful simulated recoveries / eligible recovery trials; predefine fault, allowed action, target, timeout and simulator criteria.

## Scoring and statistics
No universal weighted score or cross-topic pass threshold is defined. Pre-register primary/secondary metrics, direction, unit, denominator, aggregation, threshold/rationale, confidence interval, minimum support and subgroup breakdown. Report P1–P7 separately. Optional composite scores must disclose normalization, weights, missing-value policy and sensitivity analysis; critical failures cannot be averaged away. Use scene/episode/entity as independent sampling unit where frames are correlated. Preserve raw per-scenario results.
