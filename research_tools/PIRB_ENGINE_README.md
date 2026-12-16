# PIRB Benchmark Engine (local/offline)

A dependency-free Python metrics calculator for the PUI89 Physical Intelligence Reliability Benchmark. It computes available P1–P7 metrics from an evidence JSON bundle. A companion deterministic analytical scenario generator creates clearly marked software fixtures for all 12 topics. It does **not** train models, run a physics simulator, set universal thresholds, or certify PASS.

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

## Generate deterministic synthetic fixtures

Generate all 12 topic bundles (default 120 cases per topic):

```bash
python -m pui89_core.pirb_scenarios --topic all --samples 120 --seed 89 --output reports/pirb_synthetic
```

Generate one topic and compute its metrics:

```bash
python -m pui89_core.pirb_scenarios --topic S01 --samples 120 --seed 89 --output reports/pirb_synthetic/s01.json
python -m pui89_core.pirb reports/pirb_synthetic/s01.json --output reports/pirb_synthetic/s01_metrics.json
```

A fixed seed produces reproducible fixtures. Ground truth comes from an explicit synthetic class schedule and generated coordinate geometry. Predictions are a deliberately simple toy baseline, not an AI model. The generator is not a physics simulator; generated files are not research evidence.

## Evidence input
The JSON bundle contains:
- `records`: unique `record_id`, independent `ground_truth`, model `prediction`, optional `confidence` and class `probabilities`; optional fault, OOD, abstention, unsafe-decision and recovery fields.
- `physical_checks`: `valid`, `violated`, optional `violation_magnitude`.
- `counterfactual_pairs`: base/counterfactual output, expected/intervention delta, optional physically justified monotonic direction.
- `segmentation_pairs`: binary ground-truth and prediction masks for IoU.
- `geometric_pairs`: equal-length numeric coordinate vectors for Euclidean position error. Coordinate units must be consistent within a bundle.
- Fault records may include `fault_onset_time` and `detection_time`; provide `time_unit` at bundle level (for example, `seconds`). Negative detection delays are rejected.
- `fault_performance`: nominal/faulty metric values and metric direction for degradation.
- optional `domain` per record for cross-domain accuracy.

Ground truth is never inferred from predictions. A null ground truth remains UNKNOWN. No human annotation or pseudo-labels are used by this engine. Supply only evidence generated under the PIRB protocols.

## Interpretation
Output status is always `METRICS_COMPUTED_NOT_VALIDATED`; `pass_declared` is always false. Null means evidence was not supplied or a metric could not be computed. A real PASS requires pre-registered topic-specific thresholds, complete required evidence, retained artifacts and independent review. The included C01 JSON is a software smoke-test fixture, not research evidence or a model result.

## Current metric coverage
P1 classification accuracy/macro-F1/precision/recall, supplied-mask IoU, numeric MAE and geometric Euclidean error (mean/median/max); P2 physical constraint violation rate/magnitude; P3 counterfactual error/sensitivity/optional monotonicity; P4 ECE/Brier; P5 injected-fault detection, false alarms, supplied nominal-vs-faulty performance degradation and measured detection delay (mean/median/max); P6 per-domain accuracy and OOD AUROC; P7 coverage/selective error/unsafe-decision, simulated recovery success and a confidence-ranked risk–coverage curve with AURC. Risk–coverage includes only records with known ground truth, a prediction and confidence. Depth-specific metrics, production-grade statistical confidence intervals, physically faithful simulators and topic-specific scientific scenarios remain future extensions. The current 12-topic generator creates analytical software fixtures only.
