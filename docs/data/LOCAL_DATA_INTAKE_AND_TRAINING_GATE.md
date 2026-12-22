# Local Data Intake and Training Gate

This workflow is deliberately fail-closed. It inventories a dataset archive and computes SHA-256 hashes, but it never grants legal clearance or training approval.

## 1. Acquire the archive
Download the source archive from its primary publisher page and retain the licence/attribution information. Do not treat a repository code licence as a dataset licence.

## 2. Inventory and extract
```bash
python tools/data_intake/intake_rgbd_zip.py \
  --archive /path/to/dataset.zip \
  --out ./data/raw/baby-broccoli-v3 \
  --manifest ./data/manifests/baby-broccoli-v3.json
```

The script rejects path traversal, symbolic-link entries, and archives exceeding the configured uncompressed-size limit. It creates a SHA-256 manifest and classifies image, video, audio, tabular, and depth/array file candidates. It does not decode media, verify RGB/depth pairing, validate video streams, or confirm that labels are correct; those require separate inspection.

## 3. Review before training
A human reviewer must verify:
- exact package and asset-level commercial rights and attribution;
- source provenance and third-party content;
- privacy and incidental personal information;
- file integrity, image decoding, RGB/depth alignment, calibration, duplicates and labels;
- task fit, train/validation/test split and leakage controls.

Only after these checks may the manifest's five clearance fields be explicitly reviewed and set to true by an authorized maintainer.

## 4. Run the training gate
```bash
python tools/training/training_gate.py --manifest ./data/manifests/baby-broccoli-v3.json
```

Exit code 3 means blocked. A passing gate is necessary but not sufficient: model architecture, labels, splits, compute readiness, reproducibility and evaluation still need review.

## Current PUI89 decision
Baby Broccoli RGB-D v3 is transferable agricultural RGB-D perception data, not coconut imagery and not a source of PUI89's four coconut maturity classes. Its 94 dimension annotations are validation/test only and insufficient for training a deep-learning regression model. Therefore it is not approved for Coconut Harvest AI training.
