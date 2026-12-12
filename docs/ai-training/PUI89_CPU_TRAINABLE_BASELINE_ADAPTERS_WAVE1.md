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


## Wave 1A — Raw-media feature preparation added

The follow-on implementation adds `tools/shared_ai_core/media_preprocessing.py`:

- Optional OpenCV local video decoding and frame sampling, preserving sampled timestamps.
- Deterministic CPU frame descriptors: normalized channel means/standard deviations, luminance, edge summaries and frame dimensions.
- Clip aggregation with reviewed time-interval labels; ambiguous or unlabeled clips are dropped rather than guessed.
- Optional local image + integer-mask reading, streamed SHA-256 hashing, and image-pixel/mask-label pairing. Mask annotation QC and class-map version are required.
- Causal temporal windows with future labels joined only from a separately supplied timestamped annotation sidecar. It never uses future frame pixels as input features.
- Deterministic group-level train/validation/test assignment and a leakage audit. Whole video IDs, scenes or sequences remain in one split.

### Raw-media dependency and limitations

- OpenCV is optional and must be present in the runtime for MP4/MOV and common image decoding. The repository does not install it or download any binary. The feature math and annotation/split logic remain standard-library Python.
- The descriptors are simple handcrafted statistics, not learned visual embeddings. The segmentation baseline classifies sampled pixel colors; it does not generate masks. A human-reviewed integer mask is required.
- Temporal future-state labels must be supplied by a reviewed annotation sidecar; no label is inferred from the future observation.
- The video decoder's metadata properties are read through OpenCV. Container/codec support depends on the local OpenCV build.
- These functions operate only on local paths. They do not acquire or upload datasets, implement secure quarantine, or clear rights. Run only on files already admitted under PUI89 intake policy.
- Tests were added for frame descriptors, video sampling, annotation alignment, mask pairing, temporal target isolation, SHA-256 and group split leakage. They have **NOT YET BEEN EXECUTED** in the repository runtime.


## Real-data split gate integration

The existing `train_and_evaluate` dispatcher now runs a group-leakage audit before any real-data adapter training:
- Video groups by `video_id`.
- Segmentation groups by `scene_id` when provided; otherwise by `image_sha256`.
- Temporal groups by `sequence_id`.

Every group must appear in exactly one of train/validation/test, and all three splits must be populated. This supplements (does not replace) the file-level Founder/legal/privacy/provenance training manifest gate. Synthetic-only tests remain isolated from the real-data gate.


## Command-line experiment entry point

A standard-library JSON CLI is now available at `tools/shared_ai_core/cpu_experiment_cli.py`:

```bash
python -m tools.shared_ai_core.cpu_experiment_cli --input experiment.json --output report.json
```

The input JSON must include `workstream_id`, `family_records` keyed by family, and `training_manifest`. For synthetic-only smoke runs it must additionally set `real_data: false` and use the explicit synthetic-only manifest with an empty `files` array. Real runs default to `real_data: true` and remain blocked unless the complete real-data manifest passes. The CLI only runs locally in the repository's Python environment; no hosted execution has been started.
