# PUI89 task-aligned trainer/evaluator adapters (P01-P12)

This package adds explicit task contracts and CPU-capable PyTorch training loops for
P01-P10 and P12, plus a deterministic P11 integrity audit. It does not download
weights or data, grant licenses, or start any run automatically.

## Trainer contract
```python
from tools.shared_ai_core.task_adapters import train_epoch
report = train_epoch("P02", model, gated_train_loader, optimizer, device="cpu")
```

The caller must provide a model whose output keys/shapes match TRAINER_SPECS,
a TRAIN-only loader, and an approved checkpoint initialization. P06 uses
`batch['modalities']` as a dict of named sensor tensors. P11 is an
audit task, not a learned predictor; use audit_dataset(). P12 learns outcome
class and utility targets. The loop does not certify asset rights or D2-D7 gates.

## Evaluation
```python
from tools.shared_ai_core.task_evaluators import evaluate
metrics = evaluate("P01", "TEST", held_out_predictions)
```

Only TEST or EXTERNAL_TEST accepted. Predictions must be produced by the pinned
model on untouched held-out assets. Evaluators consume predictions; they do not
run inference or verify that a split was honestly held out. Record model/checkpoint
hash, dataset manifest/hash, code commit, environment, and evaluator version in
the run record. P05 reports IDF1 and ID switches, not HOTA; P01 reports box
micro-precision/recall/F1 at a stated IoU threshold, not COCO mAP. These limits
must remain visible in reports.

## Status
IMPLEMENTED IN SOURCE; NOT YET EXECUTED IN A REPOSITORY RUNTIME. No real data,
approved weights, checkpoint, training run, evaluation run, or product validation
is claimed by this change.
