# Wave 73 — Real-image byte integrity and annotation path hardening

## Why this patch exists
A review of the merged Wave 72 trainer found that it compared the annotation CSV's `source_sha256` with the rights-register hash, but did not independently hash the actual image bytes consumed by the model. A tampered/replaced image could therefore retain a matching metadata value. The old path handling also allowed an annotation path to resolve outside the annotation directory.

## Implemented
- Added required `image_sha256` to each approved annotation row.
- The trainer now computes SHA-256 from every image file immediately before feature extraction and requires an exact match.
- The trainer rejects absolute paths and paths that resolve outside the annotation directory.
- The trainer rejects duplicate image paths, regardless of split.
- The rights-register `file_sha256` remains the hash of the original acquired source asset (for example, the MP4); annotation `source_sha256` must match that source asset hash. The separate `image_sha256` is the extracted frame/image byte hash.
- Founder approval now also requires an approval ID, approver and UTC timestamp.
- The CVAT frame manifest now emits `image_sha256` and `source_sha256` columns matching the trainer's expected names.
- Added synthetic unit tests for byte tampering and path traversal, and updated the synthetic training fixture to carry both hashes.

## Verification and status
- GitHub branch writes: IMPLEMENTED.
- Tests added: IMPLEMENTED.
- Tests executed in this environment: NOT YET VERIFIED. No GitHub Actions were run and no remote test execution was requested.
- Real media acquired: 0 in this workflow.
- Human annotations: 0.
- Real-data training/evaluation: 0.
- No new dataset is automatically cleared by this patch; all rights, privacy, provenance and exact-subset Founder gates remain mandatory.

## Local verification command
```bash
python -m unittest tests.test_wave72_real_media_workflow
```

## Safety boundary
This change improves integrity checks; it does not authorize downloading, annotating, training, publishing or deploying any candidate dataset. It is not a production model or physical product validation.
