# PUI89 Founder Policy Override — Global Real-World Data, Restricted China Technology

**Effective:** 2026-12-14  
**Authority:** Latest Founder direction; supersedes earlier blanket no-China-resource wording.  
**Scope:** All six PUI89 products, all twelve Q1 topics, Shared AI Core, and every acquisition/test/train/validation pipeline.

## 1. Founder decision: data geography is global

PUI89 may discover, download, quarantine, inspect, test, and—only after exact-file rights approval—train on authentic real-world images, videos, and raw/sensor datasets from **any country worldwide, including China**.

China is not a disqualifier for the geographic origin of an image, video, or dataset. Do not reject a dataset solely because the scene was captured in China, the data contributor is Chinese, or the dataset publisher is based in China.

This policy applies to real photographs, video footage, RGB/RGB-D, thermal, LiDAR, radar, IMU, GPS, depth, point clouds, trajectories, telemetry, and associated metadata.

## 2. China-origin technology exclusions remain mandatory

PUI89 must not procure, deploy, integrate, depend on, or use:
- China-origin or China-controlled **hardware**, including cameras, sensors, processors, boards, robots, robot platforms, vehicles, communication modules, and other physical components.
- China-origin or China-controlled **cloud, hosted compute, GPU, storage, or managed infrastructure services**.
- China-origin or China-controlled **AI models**, including model services, model weights, checkpoints, and model APIs.

For suppliers and technology, verify manufacturer/developer, beneficial ownership/control, country of origin, hosting/control plane, and relevant component/dependency provenance. A non-China reseller, website, mirror, or assembly location does not establish eligibility. Unknown or ambiguous technology origin/control = HOLD; verified China origin/control in an excluded category = REJECT.

This technology exclusion does **not** automatically prohibit a China-based publisher's downloadable dataset or a dataset containing China-captured media. A dataset delivery endpoint is not approval to use a Chinese cloud/compute/storage service: retrieve files through a permitted direct-download route and do not provision or rely on excluded infrastructure.

## 3. Exact-file commercial rights and privacy gate

Country eligibility does not grant copyright or data rights. Before any training use, record and verify for each exact file or clearly defined immutable subset:
- Dataset name, publisher/rightsholder, canonical source URL, version/release, exact file list, byte size, and SHA-256.
- Capture geography and collection method; publisher/rightsholder and controller identity where available.
- Licence/contract and explicit permission for commercial use, machine-learning/AI training, fine-tuning, evaluation, and derivative outputs as applicable.
- Any attribution, share-alike, field-of-use, redistribution, retention, access, or downstream-model restrictions.
- Privacy, consent/notice, personal-data, biometric, location, and sensitive-site risks; applicable legal basis and safeguards.
- Download route and whether any excluded cloud/hosted service is involved.

A public download button, research-only licence, academic paper, collection-level statement, or open-source label is not sufficient. If commercial AI training rights are absent, ambiguous, non-commercial, or not verifiable, mark HOLD or REJECT as appropriate. Do not use non-commercial datasets for PUI89 commercial training.

## 4. Acquisition and use stages

Keep these states separate and evidence-backed:

`DISCOVERED → RIGHTS_SCREENED → DOWNLOAD_APPROVED → DOWNLOADED → QUARANTINED → TEST_USE_APPROVED / TRAIN_USE_APPROVED → PREFLIGHT_PASSED → TRAINED → CHECKPOINT_VERIFIED → RUNTIME_TESTED → VALIDATED`

- Discovery is not rights approval.
- Download approval is exact-file approval, not blanket publisher approval.
- Download is not test or training authorization.
- A training preflight is not a training run.
- A loss curve is not a verified checkpoint or independent validation.
- Preserve source URL, retrieval timestamp, file hash, byte count, licence snapshot, and quarantine/scan results.
- Keep raw media out of public Git unless redistribution is expressly allowed and separately approved.

## 5. Annotation and evidence rules

- No human image/video annotation or manual labelling.
- No pseudo-labels or model predictions represented as ground truth.
- Prefer deterministic rules, physical/sensor measurements, geometry, physics, synchronized telemetry, and independently verifiable metadata.
- If independent reference evidence is insufficient, label the target UNKNOWN and exclude it from claims requiring ground truth.
- Preserve provenance and uncertainty for every derived label.

## 6. Existing operating constraints retained

- No Kaggle.
- No paid services, paid cloud GPU, purchases, or hardware procurement.
- No unapproved GitHub Actions.
- No main-branch edits, merges, deployments, or physical build actions without explicit Founder approval.
- Use free/local CPU execution where feasible; do not substitute excluded cloud infrastructure.
- Keep only Draft PRs unless the Founder separately approves merging.

## 7. Fail-closed decisions

| Case | Decision |
|---|---|
| Real image/video/data captured or published in China, exact commercial AI-training rights verified, no excluded infrastructure dependency | ELIGIBLE FOR EXACT-FILE REVIEW |
| Dataset is public but commercial AI-training rights unclear | HOLD |
| Research-only / non-commercial licence | REJECT for commercial training |
| China-origin/control hardware, cloud/hosted compute/storage, or AI model/weights/API | REJECT |
| Excluded technology origin/control is unknown or ambiguous | HOLD |
| Exact file provenance, privacy basis, or integrity cannot be verified | HOLD |

## 8. Supersession and maintenance

This directive supersedes earlier blanket prohibitions on China-origin media/datasets and earlier wording that treated all China-origin resources identically. The China exclusion remains only for the technology categories explicitly listed in Section 2. Update active manifests, validators, candidate registers, and operational instructions to match this policy; preserve old documents only as clearly marked historical records.
