# PUI89 Wave 56 — Safe Intake Execution Readiness
Date: 2026-12-09

## Objective
Turn Wave 55's candidate shortlist into a reproducible, non-destructive intake execution path. This wave does not claim that any dataset has been downloaded, scanned, trained, tested, or validated.

## Founder constraints
- Six products and P01–P12 remain in scope; Shared AI Core is infrastructure.
- Commercial-use rights must be explicit for the exact dataset version and each asset.
- China-origin imagery/video/annotations/raw data may be considered after rights, provenance, privacy and integrity checks. China-origin or China-controlled models, weights, cloud, compute, hardware, sensors, SDKs and robotics platforms remain excluded.
- No Kaggle, paid services, purchases, cloud GPU, unapproved GitHub Actions, merges, deployments, or main-branch edits.
- Binary intake is quarantine-only until Gate B and explicit Founder approval. This technical plan alone does not authorize training.

## Execution result — Baby Broccoli RGB-D v3
Candidate W55-006: Mendeley Data px5p6zdk6k, version 3, DOI 10.17632/px5p6zdk6k.3.

Verified public record: 1,759 paired 640×480 RGB and 16-bit depth frames; 924 day and 835 night pairs; CC BY 4.0; farm-worker images were excluded during curation. The paper notes 94 diameter measurements are validation/testing only and insufficient for deep regression training. Daytime depth has substantial invalid pixels (reported mean 62.2% versus 24.1% at night), so depth quality must be profiled before use. This is transfer data for RGB-D pipeline engineering, not coconut maturity labels or coconut ground truth.

### Retrieval attempt
- Public dataset record and version-3 licence/description were accessible.
- Mendeley API documentation identifies public dataset file-list and ZIP metadata endpoints.
- Direct ZIP metadata endpoint could not be opened or retrieved by the available execution environment; no final download URI, archive size, file UUID manifest, or checksum was obtained.
- Therefore no archive was downloaded. No file has been placed in GitHub.

### Required next gate
1. Obtain the public version-3 file manifest and archive metadata from Mendeley.
2. Record each file UUID, filename, byte size, SHA-256, folder path and version.
3. Confirm archive size is suitable for a quarantine pilot and verify that the download URL is public and does not require paid access or a user credential.
4. Download to quarantine only; do not commit dataset binaries to Git history.
5. Verify SHA-256, safe ZIP paths, archive integrity, file pairing, dimensions, depth bit depth/scale, intrinsics, duplicate rate and privacy.
6. Produce a scan report and sample manifest. Keep source assets unchanged.
7. Only after Gate B and explicit Founder approval may selected data be used for training.

## Technical implementation
Added tools/data_intake/mendeley_public_dataset_preflight.py.
- Standard-library-only metadata preflight for a public Mendeley dataset ID and version.
- Defaults to metadata inspection; it does not download or extract assets.
- Explicit download flag is required for any future archive retrieval.
- Download writes only to a caller-selected quarantine directory, checks HTTP status and SHA-256 when available, and refuses to overwrite existing files.
- It does not upload to GitHub, execute archive contents, install packages, call cloud services, or trigger training.
- The script has not been run against the remote API in this environment; runtime behavior remains NOT YET VERIFIED.

## Status
| Activity | Status |
|---|---|
| Public record / CC BY 4.0 version 3 | DOCUMENTED |
| Dataset API metadata endpoint identified | DOCUMENTED |
| Final archive URI / size / file manifest | BLOCKED — NOT RETRIEVED |
| Binary dataset download | NOT DONE |
| Archive / checksum / privacy scan | NOT DONE |
| Annotation / schema validation | NOT DONE |
| Training | NOT DONE |
| Test / validation / evaluation | NOT DONE |
| GitHub binary upload | NOT DONE |

## Next execution priority
Resolve the Mendeley public file-manifest/ZIP endpoint access first. If the provider blocks unauthenticated metadata/download, stop and keep W55-006 on HOLD rather than bypassing access controls. In parallel, prepare the FZI-AURA five-scene SDK dry-run and TartanGround selective-size analysis as metadata-only tasks; do not retrieve their large corpora.
