# PIRB Benchmark Engine (local/offline)

A dependency-free Python metrics calculator for the PUI89 Physical Intelligence Reliability Benchmark. It computes available P1–P7 metrics from an evidence JSON bundle. It does **not** train models, generate physical simulations, set universal thresholds, or certify PASS.

## Requirements
- Python 3.10+
- Python standard library only
- No GitHub Actions, paid API, cloud runtime or Kaggle required

## Run
From repository root:

```bash
python -m pui89_core.pirb examples/pirb/c01_demo.json --output reports/pirb/c01_demo_report.json
```

For tests:

```bash
python -m unittest discover -s tests -p 'test_pirb*.py'
```

## Evidence input
The JSON bundle contains:
- `records`: unique `record_id`, independent `ground_truth`, model `prediction`, optional `confidence` and class `probabilities`; optional fault, OOD, abstention, unsafe-decision and recovery fields.
- `physical_checks`: `valid`, `violated`, optional `violation_magnitude`.
- `counterfactual_pairs`: base/counterfactual output, expected/intervention delta, optional physically justified monotonic direction.
- `segmentation_pairs`: binary ground-truth and prediction masks for IoU.
- `fault_performance`: nominal/faulty metric values and metric direction for degradation.
- optional `domain` per record for cross-domain accuracy.

Ground truth is never inferred from predictions. A null ground truth remains UNKNOWN. No human annotation or pseudo-labels are used by this engine. Supply only evidence generated under the PIRB protocols.

## Interpretation
Output status is always `METRICS_COMPUTED_NOT_VALIDATED`; `pass_declared` is always false. Null means evidence was not supplied or a metric could not be computed. A real PASS requires pre-registered topic-specific thresholds, complete required evidence, retained artifacts and independent review. The included C01 JSON is a software smoke-test fixture, not research evidence or a model result.

## Current metric coverage
P1 classification accuracy/macro-F1/precision/recall, supplied-mask IoU and numeric MAE; P2 physical constraint violation rate/magnitude; P3 counterfactual error/sensitivity/optional monotonicity; P4 ECE/Brier; P5 injected-fault detection, false alarms and supplied nominal-vs-faulty performance degradation; P6 per-domain accuracy and OOD AUROC; P7 coverage/selective error/unsafe-decision and simulated recovery success. IoU, depth-specific metrics, fault detection delay, and production-grade statistical confidence intervals are future extensions.
