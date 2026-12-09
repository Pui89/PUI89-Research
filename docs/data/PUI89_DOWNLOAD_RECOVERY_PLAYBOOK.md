# PUI89 Public Dataset Download Recovery

## Why the previous pull failed
The previous assistant runtime could not resolve the dataset host (DNS failure). This is an execution-network limitation, not a dataset licence rejection. A retry inside the same blocked network is not a reliable fix.

## Implemented fallback
Use `tools/data_intake/download_mendeley_public_zip.py` from a workstation with ordinary outbound HTTPS/DNS. It uses the official Mendeley Data public API to:
1. retrieve dataset metadata and published licence fields;
2. request the public ZIP archive redirect;
3. retry transient network failures;
4. enforce a configurable maximum size;
5. verify archive signature and available size/SHA-256 metadata;
6. write a receipt with all legal/privacy/training approvals explicitly false.

Official API documentation:
- https://data.mendeley.com/api/docs/
- https://dev.mendeley.com/methods/

## Run Baby Broccoli RGB-D v3
From the repository root:

```bash
python tools/data_intake/download_mendeley_public_zip.py \
  --dataset-id px5p6zdk6k --version 3 \
  --out ./data/incoming/baby-broccoli-v3.zip
```

The ZIP and receipt are local data artifacts. Do not commit them to Git or upload them to a public repository.

## Next: inspect, do not train yet
After download succeeds:

```bash
python tools/data_intake/intake_rgbd_zip.py \
  --archive ./data/incoming/baby-broccoli-v3.zip \
  --out ./data/staged/baby-broccoli-v3 \
  --manifest ./data/manifests/baby-broccoli-v3.json
```

Then review RGB/depth pairing, image decodability, labels, calibration, privacy, provenance, duplicates, licence/attribution and task fit. Baby Broccoli is agricultural RGB-D transfer data, not coconut imagery and not the four coconut maturity classes. It must not be used to train Coconut Harvest AI maturity classification.

Only a suitable task-specific dataset with verified commercial ML rights and explicit human approval may pass the existing fail-closed training gate. This downloader does not start model training.

## If the same DNS error occurs
Run from another trusted network or workstation that can resolve `api.data.mendeley.com` and make outbound HTTPS requests. Do not disable TLS verification, use untrusted proxy mirrors, or bypass access controls. If no such environment is available, attach the publisher-downloaded ZIP to this ChatGPT conversation for local intake.