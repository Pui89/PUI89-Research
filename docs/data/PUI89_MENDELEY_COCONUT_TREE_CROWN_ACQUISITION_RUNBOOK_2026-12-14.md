# PUI89 Mendeley Coconut Tree Crown — Acquisition Runbook

**Dataset:** Coconut tree crown, DOI 10.17632/w4t73tvrf8.1, version 1  
**Publisher page:** https://data.mendeley.com/datasets/w4t73tvrf8/1  
**Review date:** 2026-12-14  
**Current decision:** CONDITIONAL — source metadata and dataset-level CC BY 4.0 are visible; exact file manifest and archive bytes have not yet been retrieved or verified.

## Evidence visible on the publisher page

The publisher page describes 400 RGB images at 512×512, captured during harvest season in a commercial coconut plantation using a handheld DSLR under natural daylight, from multiple positions/angles and lighting conditions. The page displays CC BY 4.0 and DOI 10.17632/w4t73tvrf8.1. The page does not expose the individual file list in the rendered page snapshot.

Potential topic fit: P02 exploratory crown/cluster perception. Do not assume the files show clearly separable coconuts, provide maturity labels, or contain metric 3D ground truth. P01 requires visible external maturity evidence; otherwise not suitable.

## Official Mendeley API route to inspect

Mendeley’s public dataset API documentation describes these routes (use version 1 explicitly):

1. Dataset metadata:  
   `GET https://api.data.mendeley.com/datasets/w4t73tvrf8?version=1`
2. Dataset file list:  
   `GET https://api.data.mendeley.com/datasets/publics/w4t73tvrf8/files?version=1&$start=0&$limit=100`
3. Per-file metadata (replace FILE_UUID with the returned UUID):  
   `GET https://api.data.mendeley.com/datasets/publics/w4t73tvrf8/files/FILE_UUID?version=1`
4. ZIP archive metadata:  
   `GET https://api.data.mendeley.com/datasets/w4t73tvrf8/zip?version=1`
5. ZIP download redirect:  
   `GET https://api.data.mendeley.com/datasets/w4t73tvrf8/zip/file_downloaded?version=1`

The API reference documents dataset metadata, file-list, per-file metadata and ZIP endpoints. Public API authentication/response behavior must be checked directly; do not bypass access controls or use guessed storage URLs. For each file, record publisher file UUID, filename, byte size, content type, publisher SHA-256 if supplied, and the exact file URL/redirect provenance. Recompute SHA-256 from downloaded bytes.

## Controlled intake sequence

1. Retrieve metadata and file listing through the official Mendeley API or publisher UI.
2. Save timestamped metadata/license snapshots and capture the response status and API route.
3. Confirm CC BY 4.0 applies to every selected file and check for third-party exceptions; preserve attribution.
4. Inspect exact filenames, sizes, content types and archive structure before acquisition.
5. Download only through the official publisher route to approved non-China-controlled storage. Do not use China-origin/controlled cloud, compute or storage.
6. Recompute SHA-256; verify archive integrity, malware scan and image decoding; keep raw bytes in quarantine, outside public Git.
7. Review images for actual visible coconut fruit clusters, personal data, and suitability. Do not use supplied/manual labels as PUI89 ground truth.
8. Test use and train use require separate exact-file Founder approvals. Training also requires explicit commercial AI-training permission, model/dependency gate pass, and independent reference strategy.
9. If images contain no independent 3D measurements, do not claim 3D localization accuracy. If maturity stage is not visually supportable, mark UNKNOWN.

## Current acquisition result

- Files listed from API: NOT YET RETRIEVED
- Files downloaded: 0
- SHA-256 verified files: 0
- Quarantined files: 0
- Test-use approved files: 0
- Train-use approved files: 0
- Training/checkpoint/runtime/validation: NOT RUN

This runbook identifies a documented official acquisition path; it is not a download approval and does not claim the dataset has been acquired.
