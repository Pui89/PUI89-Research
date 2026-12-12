# Wave 75 — Real-data import gates and ledger verification

**Date:** 2026-12-13  
**Branch:** `research/wave75-real-data-import-validation-20261213`  
**Base:** `main`  
**Scope:** six products, P01–P12, Shared AI Core.

## Implemented
- Strengthened source-ledger validation: duplicate IDs, unknown country, China-linked country declarations, conditional/rejected acquisition, missing evidence fields, and any source-level training authorization fail closed.
- Replaced duplicate smoke tests with policy mutation tests.
- Added a read-only official metadata probe for Mendeley Data v3 and Zenodo record 7457983. It reports file IDs/metadata, sizes and checksums when available; it never downloads archives. Mendeley may require OAuth; the optional token is read from the environment and is never stored in Git.
- Raw media and credentials remain outside the repository. Metadata discovery does not authorize extraction or training.

## Official API evidence and limitation
- Mendeley documents public dataset file-list and file-download endpoints at `api.data.mendeley.com`; API authentication may be required. See [official API docs](https://data.mendeley.com/api/docs/) and [developer quick start](https://dev.mendeley.com/code/datasets_quick_start_guides.html).
- Zenodo's official [WE3DS record](https://zenodo.org/records/7457983) identifies a 10.8 GB archive; its [REST API](https://developers.zenodo.org/) exposes file metadata, checksums and links.
- Cloud browsing could not retrieve the JSON API endpoints in this session. The probe is committed for an authorized runtime; no successful metadata retrieval or archive acquisition is claimed.

## Actual status
- Archive bytes downloaded: **0**; quarantine receipts: **0**; external SHA-256 receipts: **0**.
- Approved real annotations: **0**; real-data training/evaluation: **0**; real-data checkpoints: **0**; physical product validation: **0**.
- No GitHub Actions dispatched; no merge or deployment performed by this change.

## P01–P12
P01/P02 have crop-domain transfer candidates only, not coconut labels. P03 has no admitted identity-free indoor hazard dataset. P04–P08 remain blocked by GrandTour CC BY-SA review and missing suitcase-wheel/slip data. P09/P10/P12 remain blocked by ZOD CC BY-SA review and sequence provenance; car data is not scooter validation. P11 has no admitted real shallow-flood depth source.

## Next gates
1. Run the official metadata probe and preserve its JSON result.
2. Select small, individually retrievable files; record exact version, file ID, size and source checksum.
3. Verify source checksum before quarantine; do not extract archives until safe archive inspection is approved.
4. Record every acquired file in the asset manifest and check provenance, commercial rights, privacy, annotation and split leakage.
5. Human D7/D8 approval remains mandatory before training.
6. Acquire product-specific real data for P01–P12 in parallel; do not substitute transfer metrics for product validation.

## Governance
No China-origin/China-controlled resources, paid APIs/cloud/GPU/storage, Kaggle, prohibited scraping, secrets in source control, unapproved Actions, or raw media in Git.
