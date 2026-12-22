# PUI89 media-to-evaluation baseline pipeline

## Scope
This is a zero-cost, local CPU baseline path for approved image/video assets. It uses deterministic handcrafted RGB/temporal descriptors and a simple CPU classifier/regressor. It is a data-pipeline smoke baseline, **not** a deep-learning vision model and not product validation.

## Requirements
- Python 3.10+
- Pillow for image decoding
- OpenCV Python package (`cv2`) for video decoding
- No network calls are made by the extraction or training commands.

Install dependencies in an approved local/offline environment. Do not use China-origin/control software, hardware, models, or cloud services. No paid services are required.

## Required manifest
The JSON manifest must satisfy `tools/training/training_gate.py` and include top-level approvals:
`rights_reviewed`, `commercial_ml_cleared`, `asset_provenance_reviewed`, `privacy_reviewed`, `training_approved`, `founder_approval`, `annotation_approved`, `split_approved`, `origin_control_passed`, `zero_cost_compute_approved` (all true).

Each file record must include:
- `status: TRAIN-READY`, verified 64-character `sha256`
- `commercial_use_permission: verified`, `training_permission: verified`
- `privacy_review_status: passed`, `provenance_review_status: verified`
- `control_country`, `beneficial_owner_country`, `processing_country` (China is prohibited for these)
- `asset_id`, `relative_path`, `modality` (`image` or `video`), `group_id`, `split` (`train`, `validation`, `test`), and `target`.

China-origin capture/source media is not rejected solely due to origin. It still requires per-asset rights, provenance, privacy, annotation, and Founder approval. The data root must contain the files; paths escaping the root are rejected. SHA-256 is recomputed before decoding.

## One-command execution
```bash
python -m tools.training.media_train_infer_eval \
  --manifest /path/to/train-ready-manifest.json \
  --data-root /path/to/quarantined-approved-assets \
  --workstream-id coconut-topic-01 \
  --mode classification \
  --target-key target \
  --output /path/to/evaluation-report.json
```

For regression, set `--mode regression`. Image and video feature widths differ; do not mix modalities in one training run unless a separately reviewed feature adapter normalizes them. Keep all samples from the same physical subject/sequence in one group and one split.

## Outputs and limitations
The report includes the fitted CPU baseline, train/validation/test metrics, test-set inference predictions, and explicit limitations. Image descriptors are RGB channel statistics/histograms plus simple texture differences. Video descriptors aggregate sampled frame descriptors and temporal differences. There is no object detector, segmentation network, depth estimator, LiDAR point-cloud model, or sensor-fusion model in this baseline.

Do not claim product accuracy, safety, field readiness, or validated performance from this pipeline. Real-data execution remains blocked until all manifest evidence is genuinely verified and zero-cost compute is approved. The committed tests have not yet been executed in GitHub runtime; do not treat them as passed.
