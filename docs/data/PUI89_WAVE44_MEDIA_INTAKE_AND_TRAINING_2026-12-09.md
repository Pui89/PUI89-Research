# PUI89 Wave 44 — media acquisition and local training

Branch: `feat/pui89-data-intake-wave44-media-training-readonly`
Date: 2026-12-09

## Implemented
- `tools/data_intake/intake_media_bundle.py`: ZIP or folder intake for images, videos, audio, tabular files, sensor/point-cloud files and documents; SHA-256 per asset; safe ZIP path and symlink checks; optional Pillow image validation, ffprobe video metadata and CSV header sampling. Optional inspectors are skipped if unavailable; no dependency installation.
- `tools/training/run_local_image_training.py`: CPU-only from-scratch image classifier. It first calls the existing fail-closed training gate, requires class-folder layout, and uses deterministic train/validation/test splits. It uses no pretrained weights, network, cloud or paid service.
- `data/discovery/PUI89_WAVE44_SOURCE_QUEUE_2026-12-09.csv`: source leads and explicit acquisition/training status.

## Critical distinction
A source listing is not a pulled file. A licence claim is not asset-level clearance. The Wave 44 queue currently records candidates only; it does not claim binary downloads. RawRipe reports a coconut subset but says the original dataset is hosted at IEEE Xplore and the GitHub repository contains structure/conversion scripts, not the image files. The 2-state coconut subset is not equivalent to the four-stage, bunch-level PUI89 maturity labels.

## Run locally
```bash
python tools/data_intake/intake_media_bundle.py --source /path/to/dataset.zip --out /path/to/intake --manifest /path/to/intake/manifest.json
```
For an already extracted directory, set `--source /path/to/dataset-folder`; `--out` remains required but is unused.

After source rights, commercial ML permission, provenance, privacy and training approval are independently reviewed, update the five gate fields in the manifest to true. Do not do so based on a directory name or a repository badge alone.

Expected image layout:
```
data/
  class_a/*.jpg
  class_b/*.jpg
```
Run:
```bash
python tools/training/run_local_image_training.py --manifest /path/to/manifest.json --data-root /path/to/data --output /path/to/model.pt --epochs 5
```
The trainer requires already-installed PyTorch and Pillow. It does not install them. It reports a held-out test accuracy, but that metric is meaningful only when labels, duplicate leakage, class balance, split strategy and domain fit have been reviewed. For video, RGB-D, LiDAR, acoustic and time-series tasks, use task-specific loaders; this image baseline must not be presented as training those modalities.

## Not performed in this branch
No third-party archive has been downloaded or extracted. A direct HTTPS retrieval attempt to the official Mendeley host failed at DNS resolution (Temporary failure in name resolution), so no binary bytes were received. No actual image/video was inspected. The new Wave 44 scripts were committed and fetched back from GitHub, but were not runtime-tested in this environment. No model was trained. No model inference or product validation was run. No cloud GPU, paid service, purchase, GitHub Action, PR, merge, main-branch write or deployment was used.
