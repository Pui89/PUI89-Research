# PUI89 real-data training, inference and evaluation runbook

## Pipeline

1. Discover candidate assets and record original publisher URL, item-level provenance, source country, beneficial owner/controller/processing jurisdictions, licence, commercial-use and AI-training/adaptation permissions.
2. Run asset screening. China-origin real images/video may proceed to item-level review. China-based beneficial ownership, control or processing is blocked. Technology/model/software origin and control restrictions remain separate and unchanged.
3. Only after rights/privacy/provenance review and explicit Founder download approval, create a JSON manifest with an `assets` array and run:

```bash
python -m tools.training.real_media_downloader --manifest approved_media_manifest.json --quarantine quarantine/real-media
```

Each record must include `asset_id`, HTTPS `url`, exact `allowed_host`, expected SHA-256, rights and provenance evidence references, licence ID, source/owner/controller/processing countries, and explicit booleans `commercial_use_permission`, `ai_training_permission`, `adaptation_permission`, `privacy_review_passed`, `rights_review_passed`, `founder_download_approval`. Maximum individual file size is 250 MB. The downloader blocks cross-host redirects, overwrites, hash mismatches and missing evidence. Output remains `QUARANTINED_NOT_TRAIN_READY`.

4. Build the final dataset manifest only after independent review, annotation QC and group-disjoint train/validation/test assignment. Run:

```bash
python tools/training/validate_dataset_manifest.py path/to/dataset.jsonl
python tools/training/training_gate.py --manifest path/to/founder-approved-training-manifest.json
```

5. Real training/inference/evaluation must use the registered modality-specific backend API in `tools.shared_ai_core.train_and_evaluate.train_and_evaluate(..., real_data=True)`. This function checks the training manifest, routes P01–P12 through required perception families, trains on train/validation records, and invokes backend evaluation/inference on held-out test records. Backends must be explicitly registered and their commercial-use, model revision/license and origin/control evidence must pass registry checks. No approved production backend is currently registered; the current CPU classical/MLP routes remain engineering/synthetic baselines, not validated product models.

## Current execution result

The downloader is implemented and unit-tested, but the current register contains no asset with verified commercial AI-training/adaptation rights, item-level provenance, privacy approval, expected file hash and Founder download approval. Therefore the real downloader should currently report no eligible assets; no real download, training, inference or real-data evaluation is claimed.

The existing GitHub workflow runs unit tests and 24 synthetic P01–P12 experiments only. It does not download external data, acquire model weights, train on real media, or deploy.
