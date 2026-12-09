# PUI89 Wave 65 — MDDRobots exact-release intake

**Date:** 2026-12-10  
**Status:** IMPLEMENTED IN FEATURE BRANCH; METADATA NOT FETCHED BY THE NEW TOOL; NO ARCHIVES DOWNLOADED

## Why this source
The publisher's current Zenodo v3 record identifies the dataset as CC BY 4.0 and describes 89,550 RGB PNG images in 20 ZIP archives. The paper describes moving-camera sequences, including robot-mounted cameras, recorded inside a university building; it reports manual face blurring where people appear. This is relevant to AI HOME and AI NOMAD for indoor visual place recognition, scene change and anomaly-perception pretraining/evaluation. It is not a substitute for product-specific safety labels or NOMAD mobility interaction data.

- Exact record: https://zenodo.org/records/15340287
- DOI: https://doi.org/10.5281/zenodo.15340287
- Dataset paper: https://www.nature.com/articles/s41597-025-05124-3
- Publisher license stated on record: CC BY 4.0.
- Publisher record reports 89,550 RGB PNGs and 20 ZIP files; its prose reports 34.3 GB while the rendered file table reports 36.3 GB. Treat total package size as unresolved until API metadata is fetched.

## Wave 65 selected pilot
Only the RobotPiCamera sequence group is allowlisted:
- `DataSet_RobotPiCamera_RGB_train.zip` — training candidate.
- `DataSet_RobotPiCamera_RGB_test1.zip` — held-out Test 1.
- `DataSet_RobotPiCamera_RGB_test2.zip` — harder Test 2.
- `DataSet_RobotPiCamera_RGB_test3.zip` — domain-shift Test 3.

The allowlist pins the record ID, DOI, v3 release label, CC BY 4.0 identifier, exact file keys and publisher MD5 checksums. The downloader retrieves live sizes and links from the Zenodo record API and refuses record, licence, file, checksum or size-cap mismatches. It calculates SHA-256 after transfer and never extracts ZIP contents.

## Run

Metadata-only preflight (no archive transfer):
```bash
python tools/data_intake/download_zenodo_pinned_files.py \
  --allowlist datasets/intake-manifests/PUI89_WAVE65_MDDROBOTS_ZENODO_PINNED_FILES.csv \
  --out-root /absolute/path/outside/PUI89-Research/quarantine/mddrobots
```

Transfer only after reviewing the current publisher record and selecting the exact allowlist:
```bash
python tools/data_intake/download_zenodo_pinned_files.py \
  --allowlist datasets/intake-manifests/PUI89_WAVE65_MDDROBOTS_ZENODO_PINNED_FILES.csv \
  --out-root /absolute/path/outside/PUI89-Research/quarantine/mddrobots \
  --max-total-gb 10 --confirm-download
```

The tool is opt-in; this PR does not run it. Archives remain outside Git and are never uploaded to GitHub. The tool will not overwrite existing archives.

## Required gates after acquisition
1. Confirm live Zenodo metadata still pins DOI, record, licence and file hashes.
2. Preserve the publisher-defined train/Test 1/Test 2/Test 3 sequence separation; do not randomly split adjacent frames.
3. Inventory ZIP members safely, test CRC, compute per-file SHA-256 and retain receipts.
4. Inspect a privacy sample for faces, badges, screens, documents, location identifiers and other personal information; paper-reported face blurring is not a substitute for PUI89's own review.
5. Confirm attribution requirements and retain the CC BY 4.0 notice/citation with derived assets and outputs as legally required.
6. Review whether labels (room identity) support each proposed task; do not relabel room identity as object, hazard or safety ground truth.
7. Obtain explicit Founder training approval only after rights, provenance, privacy, label and task-fit reviews.

## Limits
- CC BY 4.0 is the publisher-declared dataset licence, not a legal opinion or independent proof of every depicted asset's rights.
- Data are indoor university scenes and do not represent private homes, PUI89's target environments or safety-critical product coverage.
- The dataset includes several camera groups; this pilot intentionally selects only robot-mounted Pi-camera files. Other camera archives remain outside this allowlist.
- No download, archive scan, image inspection, training, testing, validation or evaluation was performed by this implementation.
- Six unit tests were authored but not run. No paid service, cloud GPU, GitHub Actions, main-branch edit, merge or deployment.
