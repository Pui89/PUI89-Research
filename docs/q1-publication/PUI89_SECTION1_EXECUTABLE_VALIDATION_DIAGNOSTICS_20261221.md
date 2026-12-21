# Section 1 — Executable synthetic validation diagnostics

**Implementation status:** source, CLI, and regression tests added on the Section 1 feature branch.
**Execution status:** NOT YET TESTED until the commands below are actually run.
**Evidence boundary:** deterministic software diagnostics over procedural synthetic proxies only.

## Added methods

1. **Ground-truth invariance audit:** generates paired runs with identical topic seeds but different sensor noise/dropout settings, then compares SHA-256 digests of the independent ground-truth records. A mismatch fails the audit.
2. **Noise × dropout robustness sweep:** runs every canonical topic across a configurable grid of noise scales and dropout rates; records schema audit outcomes, fixed-rule proxy metrics, range MAE where directly comparable, and false-negative/false-positive counts where a binary proxy target exists.
3. **Sensor-availability ablation:** masks one candidate modality at a time at the availability-reporting layer and records valid/missing record counts. It does not claim model-performance degradation because no trained model exists.
4. **Combined validation suite:** packages the above outputs and keeps training and hardware adoption explicitly unauthorized.

## Run

```bash
pip install -e .
pui89-section1-validate --samples 100 --seed 8901 --max-workers 12 --output section1_validation
pytest -q
```

The default suite evaluates 12 topics over 16 noise/dropout conditions (4 × 4), plus the ground-truth invariance audit and availability-ablation report. With 100 records per topic per condition, the stress grid produces 19,200 procedural records. Use smaller `--samples` for an initial smoke test.

## Interpretation restrictions

- Fixed thresholds remain synthetic diagnostic rules, not trained or calibrated AI.
- GT invariance demonstrates code-level separation from noise/dropout parameters, not correctness of the scenario's physical assumptions.
- Noise/dropout sweeps do not simulate RF propagation, multipath, interference, radar chirps, channel impulse responses, or calibrated transducers.
- Availability ablation is not predictive-performance ablation.
- OOD distribution testing, physics-based sensor simulation, simulator-fidelity studies, real sensor calibration, training, and physical/product validation remain separate future gates.
- No human annotation, manual label correction, AI pseudo-labels, or prediction-as-GT are introduced.

## Expanded evaluation reporting

Binary fixed-rule proxy outputs now report TP/TN/FP/FN, confusion matrix, positive/negative support, accuracy, balanced accuracy, precision, recall, specificity, F1, false-positive rate and false-negative rate. Range proxies retain MAE and maximum absolute error in metres. These metrics are only computed where the current deterministic rule has a directly matched synthetic target; unsupported modality/topic pairs remain availability-only.

Regression tests assert that the binary metric fields are internally consistent. Tests are authored but have not been executed in this environment.

5. **Synthetic feature-distribution shift:** compares clean and higher-noise procedural runs with matched topic seeds; reports per-channel means, standardized mean differences and standard-deviation ratios across all 12 topics. This is a synthetic distribution diagnostic, not a physical out-of-distribution detector.
