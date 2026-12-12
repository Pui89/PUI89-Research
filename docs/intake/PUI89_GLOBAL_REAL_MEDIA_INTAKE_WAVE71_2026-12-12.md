# PUI89 Global Real-Media Discovery Wave 71 — 2026-12-12

**Status:** DISCOVERY / METADATA-ONLY. No binary files were acquired in this wave. No candidate is TRAIN-READY.

## Scope
Global search across agriculture, coconut/fruit, robotics, RGB-D sensor research, road traffic and dashcam video. Media origin is not restricted by country if lawful and rights-cleared. China-origin/controlled technology, dependencies and China-based processing remain excluded.

## New candidates (INT-056–INT-064)
| ID | Candidate | Modality / scale reported | Record licence | Decision |
|---|---|---|---|---|
| INT-056 | Tender Coconut Dataset (India) | RGB multi-view coconut images; 1.96 GB ZIP; 125 views per coconut reported | CC BY 4.0 | CONDITIONAL |
| INT-057 | Matured/Immatured Coconut Dataset | Coconut images; count/inventory not stated | CC BY 4.0 | CONDITIONAL |
| INT-058 | Citrus Fruit Images (Taiwan) | 1,067 originals; 5,872 augmented records | CC BY 4.0 | CONDITIONAL |
| INT-059 | Coconut Tree Disease Dataset | 5,798 labelled images; five classes; 967 MB ZIP | CC BY 4.0 | CONDITIONAL |
| INT-060 | LiRAnomaly robotic pick-and-place | 31,642 normal + 5,434 anomalous RGB frames | CC BY 4.0 | CONDITIONAL |
| INT-061 | US DOT roundabout traffic support data | Traffic video + derived road-user trajectories/speed/heading | CC0 1.0 reported | CONDITIONAL |
| INT-062 | DhakaDrive dashcam | 173 videos / 6 h 18 min / ~634k annotated frames / 2.18m boxes | CC0 catalog-reported | CONDITIONAL |
| INT-063 | Dataset for Traffic Evaluation | Road-monitoring video for traffic/red-light analysis | CC BY 4.0 catalog-reported | CONDITIONAL |
| INT-064 | RGB-D depth uncertainty / manipulator research | 59 MB package; experimental sensor/uncertainty data; raw-vs-derived to inspect | CC BY 4.0 data; MIT code reported | CONDITIONAL |

## Per-file/use register
Added 45 metadata-level records: five use rows per candidate (access, download, annotate, test, train). Access is FREE-ACCESS-ONLY; all other uses are HOLD. This is conservative because exact binary inventories, component-level rights, contributor authority, privacy and direct download routes are not yet pinned. No row authorizes training.

## Licence separation hardening
The rights validator now distinguishes CC BY, CC BY-SA, CC BY-NC, CC BY-ND, CC BY-NC-SA, CC0, custom and other terms. NC, SA, ND and custom restrictions are assessed independently. SA/ND/custom require explicit exact-use review before a non-HOLD status; NC remains incompatible with PUI89 commercial reuse.

## Next lawful actions
1. Resolve each dataset's exact file inventory, release/version and file-level licence.
2. Confirm whether source licence covers original media, annotations, derived files, metadata and external-hosted binaries separately.
3. Record exact byte size, URL, contributor authority, privacy/consent, media origin, technology dependency origin and processing country.
4. Use zero-cost small samples only after exact download permission and transfer/storage preflight.
5. Quarantine originals read-only; compute SHA-256; inspect content and provenance before annotation.
6. Annotate only ANNOTATE-READY files; use human QA and calibrated metadata.
7. Create group-safe splits; train only with explicit Founder approval and every train-use row TRAIN-READY.
8. Keep synthetic plumbing checks separate from real-data model results and physical validation.

## Explicit non-results
- Real media acquired in Wave 71: 0.
- Real media quarantined: 0.
- New annotation records: 0.
- New real-data training/test/evaluation runs: 0.
- TRAIN-READY subsets added: 0.
- Physical product validation: NOT RUN.

## Primary source records
- Tender Coconut Dataset: https://data.mendeley.com/datasets/7gsnxrrfkr/1
- Matured/Immatured Coconut Dataset: https://data.mendeley.com/datasets/mmc345tfjw/1
- Citrus Fruit Images: https://data.mendeley.com/datasets/bxfgvsn9kw/4
- Coconut Tree Disease Dataset: https://data.mendeley.com/datasets/gh56wbsnj5/1
- LiRAnomaly: https://zenodo.org/records/15694846
- US DOT roundabout support dataset: https://rosap.ntl.bts.gov/view/dot/94151 (licence conflict: metadata Right Statement says CC BY 4.0; description says CC0 1.0; HOLD)
- DhakaDrive: https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/RYTRRM (173 videos, 6 h 18 min, ~634k labelled frames; catalog reports CC0 1.0)
- Dataset for Traffic Evaluation: https://doi.org/10.5281/zenodo.14041920
- RGB-D depth uncertainty dataset: https://zenodo.org/records/22238703

**Evidence note:** Dataset catalogue metadata and licence declarations are discovery evidence only. They do not replace authoritative file-level licence review, rights-holder authority, privacy review or actual binary inspection.
