# PUI89 CPU-trainable baseline adapters — Wave 1

Status: **IMPLEMENTED — NOT YET EXECUTED IN REPOSITORY RUNTIME**

## Scope delivered

The original six-family registry and P01–P12 experiment routing remain the source of truth. This wave adds dependency-light, CPU-only, trainable nearest-class-centroid baselines for:

| Family | Training input contract | Target | Evaluation |
|---|---|---|---|
| Video | `clip_features` numeric vector per clip, plus preserved clip sampling/timestamp/codec metadata | `label` | accuracy, macro-F1, per-class recall, expected calibration error |
| Segmentation | `pixel_features` numeric vectors paired one-to-one with `mask_labels`, plus mask/class-map/annotation-QC metadata | per-pixel class | accuracy, macro-F1, per-class recall, expected calibration error, mean IoU |
| Temporal | `window_features` numeric vector, causal/group split/future-isolation metadata | `future_label` | accuracy, macro-F1, per-class recall, expected calibration error |

No third-party model weights, downloads, GPU, paid service, or external runtime are used. The model artifacts are JSON-serializable centroid tables; they are not opaque pickle files.

## How to call

```python
from tools.shared_ai_core.cpu_baseline_adapters import build_initial_cpu_registry
from tools.shared_ai_core.experiment_runner import run_cpu_experiment

registry = build_initial_cpu_registry()
backend_ids = {
    family: f"pui89.cpu.{family}.centroid.v1"
    for family in ("video", "segmentation", "temporal")
}
report = run_cpu_experiment(
    "P01",
    family_records,                 # train / validation / test rows per family
    registry,
    backend_ids,
    training_manifest={
        "synthetic_only": True,
        "synthetic_data_only_approval": True,
        "files": [],
    },
    real_data=False,
)
```

For real-data runs, use `real_data=True` and the complete file-level manifest. The existing fail-closed training gate remains mandatory; every real asset must be TRAIN-READY, have a verified SHA-256 and commercial AI-training permission, have cleared provenance/privacy/origin-control/split/annotation review, zero-cost compute approval, and explicit Founder approval.

The synthetic-only path is narrowly scoped: it requires the explicit synthetic-only flags and an empty real-file inventory. It cannot authorize a real-data run.

## Important limitations

- These are trainable classical CPU baselines over numeric feature records, not deep neural networks.
- This commit does **not** decode raw MP4/MOV files, create image embeddings, generate segmentation masks, or extract causal temporal features from raw streams. Those feature-generation stages remain to be implemented and tested.
- Video training is clip-level classification; segmentation is pixel-feature classification against supplied masks; temporal is future-state classification, not trajectory regression.
- Dataset-level grouped splits, leakage audits, class balance reports, robustness tests, and production-grade metric suites still need to be added.
- No real dataset has been acquired or admitted. No real-data training has run.
- Depth, LiDAR, ROS Bag, and trainable Sensor Fusion adapters are **NOT IMPLEMENTED in this wave**. Existing family contracts/metadata validators remain in place.

## Gate status

- Development gate: OPEN for CPU adapter implementation and synthetic-only smoke tests.
- Synthetic training gate: OPEN only with explicit synthetic-only manifest and no real assets.
- Real-data training gate: CLOSED pending all existing rights, provenance, privacy, origin/control, quality, annotation, split, zero-cost and Founder approvals.
- Release/deployment gate: CLOSED. PR remains Draft; no merge, deployment, or Actions workflow was triggered.
