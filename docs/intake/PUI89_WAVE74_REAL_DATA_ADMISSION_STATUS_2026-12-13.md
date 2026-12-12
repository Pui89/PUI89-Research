# Wave 74 — Real-data admission and acquisition execution

**Date:** 2026-12-13  
**Branch:** `research/wave74-real-data-admission-20261213`  
**Scope:** six products, P01–P12, Shared AI Core; non-China only.

## What changed
- Added an evidence-backed dataset admission ledger with source-country, rights-holder, licence, modality, commercial-use decision, acquisition permission and explicit training authorization fields.
- Added a P01–P12 data-to-task matrix. It separates transfer-learning candidates from product-specific ground truth and explicitly records the six-product data gaps.
- Selected two no-cost CC BY 4.0 agriculture RGB-D sources for sample-first acquisition: the 1.1 GB Mendeley baby-broccoli RGB-D dataset and the 10.8 GB WE3DS Zenodo dataset.
- Set both agriculture sources to `download_authorized=YES` for lawful sample-first acquisition, but `training_authorized=NO_PENDING_ASSET_GATES`. A licence does not replace file-level provenance, privacy, hash, annotation and split review.
- Held GrandTour and ZOD because CC BY-SA commercial-use share-alike obligations need a written downstream-use review before acquisition/training.
- Rejected MUN-FRL because its acquisition platform includes DJI M600 (China-origin), despite the dataset's CC BY 4.0 data licence.
- Rejected A2D2 for model-training derivatives because CC BY-ND 4.0 is not compatible with PUI89's intended adaptation/training workflow.

## Source evidence
- Mendeley v3: 1,759 paired RGB/depth images, 1.1 GB, Australian field acquisition, CC BY 4.0. Its 94 diameter measurements are explicitly validation/test-only, not training labels.
- WE3DS: 2,568 RGB-D samples with dense crop/weed masks, Austrian farm, CC BY 4.0; official Zenodo archive is 10.8 GB.
- GrandTour: real quadruped multi-sensor dataset; CC BY-SA 4.0 dataset licence, separate MIT software licence.
- ZOD: European multimodal driving sequences with RGB/LiDAR/radar/GNSS/IMU; CC BY-SA 4.0.
- MUN-FRL: CC BY 4.0 data but uses DJI M600 capture platform; excluded by PUI89 China-origin policy.
- A2D2: CC BY-ND 4.0; not admitted for derivative model-training workflow.

## Download and execution outcome
- Dataset files downloaded in this run: **0**.
- Files admitted to quarantine: **0**.
- External-media SHA-256 receipts: **0**.
- Real annotations accepted: **0**.
- Real-data training/evaluation: **0**.
- Reason: the official Mendeley/Zenodo archive download endpoints were not accessible through the available cloud download route in this session. No proxy, mirror, alternate account, access-control bypass or local-laptop dependency was used. This is recorded as an acquisition blocker, not as a completed download.
- No synthetic result is re-labelled as real-data performance.

## Product coverage and hard gaps
- P01/P02: agriculture RGB-D transfer candidates exist; no coconut-specific four-stage maturity ground truth.
- P03: no admitted identity-free indoor hazard dataset.
- P04/P05/P06: GrandTour is a potentially relevant quadruped/robotics candidate, but held pending BY-SA review.
- P07: only conditional transfer candidate; no suitcase-scale wheel platform data.
- P08: no admitted four-wheel wheel-slip/stuck-state dataset.
- P09/P10: ZOD is a potentially relevant road-scene candidate, held pending BY-SA review.
- P11: no admitted real shallow-flood depth dataset.
- P12: ZOD is car-domain transfer only; no scooter-specific future-state data.

## Next execution gates
1. Obtain the Mendeley and WE3DS archive bytes through an approved free route; preserve the exact official source URL and version.
2. Hash each original archive before extraction; quarantine the original archive. Do not extract until a separate archive-malware/inventory review approves it.
3. Review extracted files individually, preserve source directory structure, and record file-level SHA-256 and provenance.
4. Keep the 94 broccoli diameter measurements in validation/test only; do not use them as training labels.
5. Create a group/sequence split that prevents near-duplicate leakage; obtain annotation approval for any newly created labels.
6. Train only the narrow task that the real labels support; do not claim coconut-specific validation.
7. For GrandTour/ZOD, complete written BY-SA downstream-obligation review before changing their HOLD status.

## Safety and governance
No China-origin/controlled data, platform, hardware, software dependency or service. No Kaggle. No paid API, cloud GPU, subscription, storage or purchase. No prohibited scraping. No GitHub Actions were dispatched. No merge or deployment is performed by this PR.
