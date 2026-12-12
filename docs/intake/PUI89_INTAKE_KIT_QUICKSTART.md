# PUI89 Intake Kit — Quick Start

1. Copy `datasets/intake-manifests/PUI89_ASSET_LEVEL_INTAKE_TEMPLATE_v1.0.csv` to a private working location.
2. Add one row per original asset. Use semicolons for multiple product codes, topic codes and modality codes.
3. Do not put raw media, personal information, credentials, consent forms or private contracts in this repository.
4. Keep acquired originals read-only in a private quarantine directory. Preserve original filenames and calculate SHA-256.
5. Run the validator:

```bash
python tools/intake/validate_asset_manifest.py /private/path/intake.csv
python tools/intake/validate_asset_manifest.py /private/path/intake.csv --root /private/path/quarantine
```

The validator checks CSV structure, required fields, approved product/topic codes, decision/gate consistency, permission flags, optional file existence, file size and SHA-256. A structure PASS is not legal approval or permission to train. Human review and the D0–D8 process remain mandatory.

## Current operation status
This repository contains templates and a validator, not an upload service. Transfer data only through a separately approved private channel. No raw data should be committed to Git.
