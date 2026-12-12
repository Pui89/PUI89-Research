# PUI89 Local Intake, Test, Train & Evaluate Runner

All commands are offline and CPU-compatible in principle. No model weights are downloaded. Install dependencies only from a trusted, approved local package source; do not use paid APIs, cloud GPU or unapproved GitHub Actions.

## 1. Automated tests (synthetic fixtures only)
```bash
python -m unittest discover -s tools/intake/tests -v
```
The tests exercise the quarantine utility with synthetic files. They do not test real-world data rights or media quality.

## 2. Single-file binary quarantine
```bash
python tools/intake/quarantine_binary.py --source /private/inbox/example.jpg --root /private/quarantine --asset-id ASSET-0001 --evidence-ref RIGHTS-REVIEW-001
```
The utility requires a documented copy/retention evidence reference, uses an extension allowlist, enforces a size cap, refuses overwrite/symlinks, hashes while copying, stores a private record and labels the result QUARANTINE_ONLY. Archives are never extracted. This is an offline local utility, **not a deployed network service**; OS-level disk encryption, account permissions, malware scanning and backup policy remain deployment responsibilities.

## 3. Manifest structural validation
```bash
python tools/intake/validate_asset_manifest.py /private/intake.csv --root /private/quarantine
```
A structural PASS is not legal, privacy or training approval.

## 4. Approved image-classification baseline
```bash
python tools/training/train_eval_image_baseline.py --manifest /private/approved_manifest.csv --root /private/quarantine --output /private/runs/run-001 --epochs 5
```
Requires local `torch`, `Pillow`, and `numpy`. It requires D7 PASS, explicit training authorization, verified SHA-256, provenance, approved annotations, privacy review, and TRAIN/VALIDATION/TEST splits. Each row needs a `class_label`. The model is a small CNN initialized from random weights; no network downloads occur. It is only a baseline for single-image classification. Detection, segmentation, video tracking, 3D, LiDAR, thermal, sensor fusion and control require separate task-specific runners and labels.

## Current execution boundary
- Unit tests can run on synthetic fixtures without real data.
- No PUI89 real media is included in Git.
- Training is blocked until a real, rights-cleared, privacy-approved, integrity-verified, annotated and split asset manifest reaches D7.
- Do not label a synthetic test as real-data validation.
