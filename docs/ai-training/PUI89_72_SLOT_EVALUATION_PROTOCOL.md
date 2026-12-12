# PUI89 72-slot evaluation protocol

This pre-registration maps task-appropriate evaluation metrics to all 72 product/topic slots. It defines what should be measured, not what has been achieved.

Run from the repository root:

```bash
python tools/training/build_72_workstream_evaluation_plan.py
```

The generated `pui89_72_evaluation_plan.json` contains metric families, data-split controls, required reporting fields and safety notes. Metric thresholds are deliberately unset until product requirements, safety analysis and Founder approval establish them.

Never report metrics without a frozen test set and approved ground truth. Keep near-duplicate frames and source/subject groups in one split; use temporal holdouts for video and sensor sequences. Synthetic CPU smoke tests are engineering checks, not product validation.

All 60 cross-product transfer candidates remain held pending product adapter, label mapping and safety approval. The 12 native topics also require approved data, labels, model/backend and Founder approval before evaluation.
