# PUI89 Evaluation and Robustness Engine

**Status:** Source committed; execution not verified.

## Evaluation contract
- Deterministic synthetic ground truth remains immutable and separate from model predictions.
- Prediction input is JSONL with `record_id`, `prediction`, and numeric `confidence` in [0, 1].
- Metrics: coverage, accuracy, per-class precision/recall/F1, macro-F1, confusion matrix and expected calibration error (ECE).
- Missing, duplicate, unknown-record, malformed and out-of-range prediction rows fail closed.
- UNKNOWN ground-truth rows are excluded from supervised metrics; they are not converted into guessed labels.

## Robustness contract
- Numeric perturbations create a copied counterfactual record and retain a parent record reference.
- Label stability is reported as a descriptive synthetic sensitivity statistic.
- It is not physical robustness, safety certification or evidence of real-world performance.

## Example
```powershell
pui89-core generate --topic S01 --count 100 --seed 89
# Create predictions.jsonl from an independently evaluated model.
pui89-core evaluate artifacts/S01_synthetic_seed89.jsonl predictions.jsonl
```

No model is bundled, downloaded, trained or treated as ground truth by this engine.
