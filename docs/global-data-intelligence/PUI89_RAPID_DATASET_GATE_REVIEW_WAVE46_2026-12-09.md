# PUI89 Rapid Dataset Gate Review — Wave 46
Date: 2026-12-09

## Decision summary

- **PASS for model training now: 0 datasets.**
- **Conditional PASS for quarantine intake only: 3 datasets** (BDRS2025, BanglaRoad, BD-RoadDamage). These have publisher-stated CC BY 4.0 and Bangladesh collection provenance, but require archive integrity and privacy/asset-level checks before Gate B training approval.
- **HOLD: 2 datasets** (Mexico motorcycle helmet videos; Helmet Wearing Image Dataset v3) because participant consent/privacy or collection provenance is not sufficiently established.
- **REJECT: Zenseact Open Dataset** under PUI89's no-China-control rule. Although the dataset is collected in 14 European countries and its publisher states CC BY-SA 4.0 permits commercial use, Zenseact is 100% owned by Volvo Cars; Volvo Cars is majority-controlled by Zhejiang Geely. The dataset must therefore not be downloaded or used by PUI89.

## Conditional quarantine candidates

| Dataset | Publisher-reported content | Why it is promising | Gate still required |
|---|---:|---|---|
| BDRS2025 (Bangladesh) | 2,685 images + 147 videos; road conditions/signs | CC BY 4.0; real roads in Dhaka, Chandpur and Lakshmipur | Archive inspection; face/plate/bystander scan; separate image/video approval |
| BanglaRoad (Bangladesh) | 1,440 annotated images; 15 classes; 111 MB archive reported | CC BY 4.0; local traffic objects, potholes, rickshaws, CNG auto-rickshaws and cattle | Verify raw/augmented content; scan identifiers; inspect labels |
| BD-RoadDamage (Bangladesh) | 904 images; cracks and potholes | CC BY 4.0; stated smartphone capture in Bangladesh | Publisher record has unresolved placeholder text; verify original archive and PII |

## Holds

- **Mexico motorcycle helmet dataset:** 32 videos of 16 participants; publisher states CC BY 4.0 and collection at Universidad Autónoma de Zacatecas. Participant consent/release and privacy evidence are not yet confirmed.
- **Helmet Wearing Image Dataset v3:** 28,736 images and CC BY 4.0 are stated by Mendeley, but collection geography and original asset provenance are not established.

## China-control exclusion

ZOD is excluded even though its images were collected in Europe and its publisher states CC BY-SA 4.0 allows commercial use. Volvo Cars announced that it owns 100% of Zenseact. Volvo Cars disclosures identify Zhejiang Geely as its controlling shareholder (approximately 78.65% of shares/votes). This conflicts with PUI89's explicit no-China-origin/no-China-controlled rule.

## Execution status

- Binary datasets downloaded: **0**
- Assets ingested into PUI89: **0**
- Privacy scans completed: **0**
- Training runs: **0**
- Tests / validation / evaluation: **0**

No binary data are committed to GitHub. Large dataset archives should be kept in approved dataset storage; GitHub should hold source registers, licences, manifests, checksums, scripts and evaluation reports. No main-branch change, merge, deployment, paid service, cloud GPU, or GitHub Actions run was performed.

## Primary sources

- BDRS2025 publisher record: https://data.mendeley.com/datasets/n6cvjnx3b6/1
- BanglaRoad publisher record: https://data.mendeley.com/datasets/k7bpz99284/1
- BD-RoadDamage publisher record: https://data.mendeley.com/datasets/rdmgxzcfsz/1
- Mexico motorcycle helmet dataset: https://data.mendeley.com/datasets/bmy35m25pw/1
- Helmet Wearing Image Dataset v3: https://data.mendeley.com/datasets/tm72fkfxd5/3
- ZOD licence and download: https://zod.zenseact.com/license/ and https://zod.zenseact.com/download/
- Volvo Cars full ownership of Zenseact: https://www.volvocars.com/intl/media/press-releases/DE77E263C4F0FEA3/
- Volvo Cars ownership disclosure: https://www.volvocars.com/intl/media/press-releases/A671223DC2BFE15D/
