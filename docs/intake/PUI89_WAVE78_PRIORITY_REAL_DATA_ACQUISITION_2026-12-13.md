# Wave 78 — Priority real-data acquisition plan

**Date:** 2026-12-13  
**Status:** source review and execution prioritisation; no binaries downloaded in this change.  
**Scope:** Shared AI Core; six PUI89 products × P01–P12.

## Decision

Prioritise the two agriculture RGB-D datasets already admitted for bounded sample-first acquisition in Wave 74. Do not reopen general dataset discovery until these two acquisition attempts have been resolved. Add the Vegetable Crops Dataset (VCD) as a secondary transfer-learning candidate, not as coconut ground truth.

| Priority | Dataset | Official source / version | Evidence visible at source | PUI89 disposition |
|---|---|---|---|---|
| 1 | Field-Acquired Baby Broccoli RGB-D | Mendeley v3, DOI 10.17632/px5p6zdk6k.3 | 1,759 paired 640×480 RGB and 16-bit depth images; day/night capture; CC BY 4.0. The 94 diameter measurements are explicitly validation/test-only and too few for deep-regression training. | Retain Wave 74 bounded sample-first download permission. Recheck exact file inventory, source terms and capture provenance before quarantine admission. Transfer-only for P01/P02/P03/P06/P08; not coconut maturity ground truth. |
| 2 | WE3DS | Zenodo record 7457983, v1 | 2,568 RGB-D images, hand-annotated segmentation masks; 10.8 GB archive; Zenodo record declares CC BY 4.0 and provides MD5 for the archive. | Retain Wave 74 bounded sample-first download permission. Acquire official archive only; calculate SHA-256 locally before extraction. Transfer-only for P01/P02/P03/P06/P08; not coconut or orchard validation. |
| 3 | Vegetable Crops Dataset for Proximal Sensing (VCD) | Mendeley v1, DOI 10.17632/d7kbzjr83k.1 | RGB images of bean, maize and leek; bounding boxes and crop-structure star graphs; 2.55 GB archive; CC BY 4.0. | CONDITIONAL discovery candidate. No download authorization in this wave. Verify file-level rights, capture-country/source provenance, privacy and exact archive inventory first. Transfer-only, not coconut ground truth. |

## Source links and evidence

1. Mendeley Baby Broccoli v3: https://data.mendeley.com/datasets/px5p6zdk6k/3  
   The official record states 1,759 RGB/depth pairs and CC BY 4.0. It specifically labels the 94 diameter measurements as validation/test-only. The associated data article states that the data and curation code are CC BY 4.0 and describes collection in Victoria, Australia.  
   Evidence: https://pmc.ncbi.nlm.nih.gov/articles/PMC12969296/

2. WE3DS official Zenodo record: https://zenodo.org/records/7457983  
   The record states 2,568 RGB-D images with hand-annotated masks, lists a 10.8 GB ZIP, provides an archive MD5, and declares CC BY 4.0.

3. VCD official Mendeley record: https://data.mendeley.com/datasets/d7kbzjr83k/1  
   The record states bean, maize and leek RGB images with bounding-box and crop-structure annotations, a 2.55 GB ZIP, and CC BY 4.0.

## Exact execution order

1. Attempt official-source download of priority 1 and 2 only through an approved zero-cost route. Do not use mirrors, proxies, alternate accounts, scraping, or access-control workarounds.
2. Save each original archive outside Git in private quarantine. Record exact official URL, version/DOI, retrieval timestamp, file name, byte size, source-declared checksum, and a newly calculated SHA-256.
3. Do not extract until archive integrity and archive-safety checks pass. Keep original archives immutable.
4. Inventory extracted files; create per-file records with SHA-256, modality, capture country, rights-holder/source evidence, privacy review, and permitted use.
5. Keep the broccoli 94-diameter measurements in validation/test only. Do not train regression on them.
6. Create sequence/date/group leakage-resistant splits. Never split near-duplicate image pairs across train and test.
7. Train only the task supported by verified labels. Do not claim coconut-specific maturity, cut-point, orchard, or reach validation.
8. Only after D2–D6 evidence passes, bind the exact asset subset to the applicable Founder D7 run approval and an approved model/weight/adapter/trainer.
9. If official downloads remain unreachable, record the exact failure and stop. Do not mark acquisition complete.

## Workstream relevance

- Baby Broccoli RGB-D: P01 detection, P02 segmentation, P03 depth/geometry, P06 RGB-depth fusion, P08 day/night robustness.
- WE3DS: P01/P02 crop-weed recognition and masks, P03 depth, P06 RGB-D fusion, P08 natural-light robustness.
- VCD: P01/P02 crop detection and structure, limited P04 spatial structure transfer. It has no depth modality.

These are transfer-learning/evaluation support datasets only. They do not close the product-specific data gaps for coconut four-stage maturity, coconut bunch/peduncle/cut-point geometry, quadruped terrain recovery, private indoor hazards, suitcase mobility, road-flood depth, or scooter-specific dynamics.

## Governance and execution truth

- This change adds a source-screened acquisition priority, not a legal opinion or a training authorization.
- Wave 74's bounded sample-first download permission for Baby Broccoli and WE3DS remains subject to the exact source terms and asset-level gates; no training is authorized by that permission.
- VCD remains conditional and is not authorized for download by this document.
- No data, weights, or binaries were downloaded or committed by this change.
- No archive was extracted; no SHA-256 receipts, annotations, training, inference, or real-data evaluation were created.
- D2–D6 and exact run-scoped D7 remain mandatory. Model/technology dependencies must satisfy PUI89 origin/control restrictions. No paid services, cloud GPU, Kaggle, GitHub Actions, raw media in Git, merge, or deployment.


## Executable acquisition implementation

Added `tools/data_intake/run_wave78_official_acquisition.py` and safety tests at `tools/data_intake/tests/test_wave78_official_acquisition.py`.

The runner:
- Defaults to metadata-only mode; no bytes are transferred unless `--download` is explicitly supplied.
- Queries the official Mendeley Data API for Baby Broccoli v3 and the official Zenodo API for WE3DS v1.
- Requires the exact source metadata to report CC BY 4.0, the expected dataset/version/file, a positive archive size, and the previously recorded Wave 74 sample-first permission.
- Streams archives into a quarantine directory outside Git; verifies provider size and SHA-256 (Mendeley) or MD5 (Zenodo), then calculates and records local SHA-256.
- Refuses overwrite, unexpected source/redirect hosts, unapproved capture-country values, and files exceeding configured limits.
- Records a quarantine-only receipt; it never extracts archives, clears individual assets, annotates, trains, infers, or evaluates.

Commands from repository root:

```bash
# Metadata preflight only; no download
python tools/data_intake/run_wave78_official_acquisition.py --source both

# Download both approved source archives into private quarantine
python tools/data_intake/run_wave78_official_acquisition.py --source both --download

# Download only one source if storage/bandwidth is limited
python tools/data_intake/run_wave78_official_acquisition.py --source baby-broccoli --download
python tools/data_intake/run_wave78_official_acquisition.py --source we3ds --download

# Safety tests
python -m unittest tools.data_intake.tests.test_wave78_official_acquisition -v
```

Default quarantine path: `~/pui89-quarantine/wave78`. WE3DS is approximately 10.8 GB, so ensure free disk space before selecting it. The runner requires outbound HTTPS/DNS to the official source APIs and file hosts. If the runtime cannot resolve or reach those hosts, it stops without substituting a mirror or bypassing access controls.

**Runtime status for this change:** source and tests authored; tests have not been executed in this session; no archive downloaded. Actual acquisition remains unverified until the runner executes successfully in an approved zero-cost environment.
