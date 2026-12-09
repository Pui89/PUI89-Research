# Wave 46 — Intake manifest integrity preflight

**Status:** IMPLEMENTED on a feature branch; NOT YET VERIFIED by execution in the connected GitHub environment.

## What changed
- Added `tools/data_intake/validate_intake_manifest.py`.
- Added `tests/test_intake_manifest_integrity.py`.
- The validator checks explicit fail-closed clearance flags, safe relative paths, duplicate paths, non-negative byte counts, SHA-256 format, summary consistency, and (when `--root` is supplied) file existence, containment, regular-file status, byte size and SHA-256.
- It does not modify the manifest or set any approval flags.

## Run locally (offline)
```bash
python -m unittest tests.test_intake_manifest_integrity -v
python tools/data_intake/validate_intake_manifest.py --manifest /path/to/manifest.json
python tools/data_intake/validate_intake_manifest.py --manifest /path/to/manifest.json --root /path/to/quarantine
```

## Evidence boundary
- This is a validator, not a downloader, media decoder, trainer, or evaluator.
- A passing result only means the declared manifest and optionally local files are internally consistent and all required flags are already true.
- Human rights, commercial-use, provenance, privacy and training approval remain independent review decisions.
- No dataset binaries were downloaded or uploaded by this change.
- No image pixels/video frames were inspected; no model training, testing, validation or evaluation was run.
- No paid services, purchases, cloud GPU, GitHub Actions, main-branch changes, merge or deployment.
