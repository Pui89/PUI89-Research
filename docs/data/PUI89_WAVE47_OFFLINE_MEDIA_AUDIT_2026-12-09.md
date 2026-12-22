# Wave 47 — Offline quarantined media audit

**Status:** IMPLEMENTED on a feature branch; NOT YET VERIFIED by executing the test suite in this environment.

## Added
- `tools/data_intake/audit_quarantined_media.py`
- `tests/test_quarantined_media_audit.py`

## Usage
```bash
python -m unittest tests.test_quarantined_media_audit -v
python tools/data_intake/audit_quarantined_media.py \
  --manifest /path/to/intake-manifest.json \
  --root /path/to/quarantine \
  --out /path/to/media-audit.json
```

Pillow is optional for image decoding. ffprobe is optional for video metadata. Missing tools are explicitly reported as `NOT_INSPECTED`; the script does not install dependencies. Video probing is metadata-only and is not full frame decoding or human visual review.

## Safety and evidence boundary
- Offline only: no download, extraction, upload, network request, or model execution.
- Checks file containment and symlink/path safety; records SHA-256 and compares it with the manifest.
- Image decode status is technical only. Video metadata does not mean frames were decoded or reviewed.
- Does not approve rights, commercial use, provenance, privacy, labels, task fit, or training.
- `training_approved` is always false in the report.
- No real media files were available in this operation, so no actual PUI89 images/videos were inspected.
- No training, testing, validation, evaluation, paid service, purchase, cloud GPU, GitHub Actions, merge or deployment.
