# PUI89 Dataset, Media and Rights Evidence — 19 December 2026

**Audit basis:** Main-branch dataset registers and intake documents at `dd89d9e6988479df0052f30c77b8b4a66d91560c`.  
**Status:** Candidate and governance evidence only. No new media acquisition or rights approval was performed.

## Repository evidence inspected

| File | Rows / observation | What it proves |
|---|---:|---|
| `datasets/global-source-register/pui89_global_dataset_candidates_wave57.csv` | 7 data rows | Seven candidate leads are recorded; statuses include CONDITIONAL and HOLD. |
| `datasets/intake-manifests/PUI89_WAVE74_DATASET_ADMISSION_LEDGER_2026-12-13.csv` | 6 data rows | Earlier admission decisions and blockers are documented; some rows record limited download authorization, while training authorization is NO. |
| `datasets/intake-manifests/PUI89_WAVE76_SAMPLE_CANDIDATE_REGISTER_2026-12-13.csv` | 5 data rows | Sample candidates are recorded; the inspected rows are HOLD with download authorization NO. |
| `datasets/register/ai_nomad_assets.csv` | Header only | This product-specific register is a blank schema, not an asset inventory. |
| `docs/PUI89_SIX_PRODUCT_DATASET_REAL_IMAGE_EVIDENCE_REGISTER_V0.1.md` | Governance document | It explicitly describes the registers as templates and does not claim acquired real images/videos. |

The Git tree scan found **zero files with common image, video, depth-image or point-cloud media extensions** in this main-branch snapshot. This is a repository-tree observation only; it does not inspect external storage or files outside this repository.

## Rights gate

Every asset must independently pass:
1. Source authority and exact file/subset identification.
2. Commercial-use and AI/ML-training rights for the intended use.
3. Permission for storage, transformation, evaluation, publication and redistribution where applicable.
4. Creator/source provenance, origin and controlling-entity evidence.
5. Privacy and personal-data review.
6. SHA-256, metadata, transformation history and dataset-split integrity.
7. Explicit PUI89 approval before acquisition/training where required.

Media from any capture country may be considered if lawful asset-level rights and privacy checks pass. PUI89's separate China-origin/control exclusion applies to non-media technology dependencies, including models/weights, software/platforms, cloud/compute, hardware and suppliers.

## Current decisions

- Candidate rows are leads, not acquired datasets.
- A row marked eligible for limited download is not evidence that the file was downloaded.
- A public licence label is not proof of asset-level commercial AI-training rights.
- ShareAlike, unclear source-image rights, unknown capture provenance or incomplete privacy evidence remain HOLD until reviewed.
- No real-media training permission is established by this audit.

## Next zero-cost evidence step

Continue with metadata-only and exact-file rights review. Do not bulk-download or train from a candidate register. Record file-level provenance, rights evidence and SHA-256 only after an explicitly approved acquisition. Preserve UNKNOWN/HOLD when evidence is incomplete.
