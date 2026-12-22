# PUI89 Global Real-Data Source Review — Supplemental Round
**Review date:** 2026-12-14
**Repository branch:** pui89/max-speed-execution-20261214
**Purpose:** Extend the worldwide real-image/video/raw-data search for the six PUI89 products and 12 canonical topics. China-captured or China-published data is not automatically excluded. Prohibited China-origin/controlled hardware, cloud/compute/storage, and AI models/weights/APIs remain excluded.

## Executive result
- New source candidates reviewed in this supplement: 9.
- CONDITIONAL: 3 (EgoAtlas, EgoAtlas-100h, GrandTour).
- HOLD: 6 (RawRipe, D²-City, Floodwater Dataset, Kled Consumer Dashcam, Kled Rain/Fog/Flood photos, Ego4D pending signed terms).
- REJECT in this supplement: 0.
- Exact files downloaded with verified SHA-256: 0.
- Exact files approved for test use: 0.
- Exact files approved for commercial training: 0.
- Training runs / verified checkpoints / runtime tests / validations completed from these sources: 0 / 0 / 0 / 0.
These are candidate-level findings, not file approvals. Do not count source pages or dataset cards as downloaded data.

## Candidate register

### GT01 — EgoAtlas, first 1,000 hours
- Source: https://huggingface.co/datasets/fpvlabs/ego-atlas
- Evidence: Dataset card states CC BY 4.0, commercial and research use, 1,000 hours, 118 sites, 21 industries, six countries including China, calibrated stereo video and IMU. Workers recorded at their own workplaces with consent; dataset is explicitly not for identifying, tracking, profiling, sensitive-attribute inference, or worker monitoring.
- Access: Gated; access request is reviewed by FPV Labs. Files are not accessible before approval.
- Decision: CONDITIONAL. The published license is promising, but exact gated files, metadata/episode terms, privacy conditions, attribution, and approved access must be reviewed before download approval.
- Candidate topics: P04, P05, P07, P09 (transfer/evaluation only where task relevance is demonstrated); not ground truth for unrelated tasks.
- Source evidence: Hugging Face dataset card and file page, reviewed 2026-12-14.

### GT02 — EgoAtlas-100h
- Source: https://huggingface.co/datasets/fpvlabs/ego-atlas-100
- Evidence: Dataset card states CC BY 4.0 and commercial use; 100 hours, 109 sites, six countries, stereo video, IMU and 6-DoF head pose.
- Access: Gated; request approval required. Do not substitute public card assets for the gated dataset.
- Decision: CONDITIONAL. Exact file access, license scope, privacy restrictions and per-file manifest must be checked before download approval.
- Candidate topics: P04, P05, P07, P09 for transfer/evaluation where relevance is established.

### GT03 — GrandTour / ANYmal D quadruped dataset
- Source: https://grandtour.leggedrobotics.com/
- Evidence: Official ETH Zürich Robotic Systems Lab page reports 49+ environments, 150k images, 40k LiDAR point clouds, 3 LiDAR, 10 cameras, RGB-D, depth cameras, IMUs, proprioception and RTK-GPS. Official terms state CC BY-SA 4.0, explicitly allowing commercial use but requiring attribution and ShareAlike for derivative works. Dataset access requires registration/request.
- Technology gate: ANYmal D and Boxi payload are named, but the complete bill of materials, component origins/control, and access/hosting path have not yet been verified against PUI89's China technology exclusions.
- Decision: CONDITIONAL. Strongest current real quadruped candidate for P05/P06, but do not download until access terms, exact data files, ShareAlike implications, and hardware/component provenance are reviewed.
- Topic fit: P05 terrain/obstacle/slip perception; P06 stability/balance only if synchronized proprioception/force/IMU signals and valid independent reference measurements are present.

### GT04 — RawRipe fruit/coconut images
- Source: https://github.com/ai-agriculture-circuits-and-systems/RawRipe
- Evidence: Repository README describes 1,630 real fruit images, including 150 coconut images split into raw/ripe classes, and declares CC BY 4.0. However, it explicitly says this repository hosts structure/conversion scripts only; original dataset is available through IEEE Xplore. The page says image sources include search engines and agricultural sources.
- Decision: HOLD. The repository's code/data-card license is not enough to establish rights for the original image files. Exact source image rights and commercial AI-training permission must be verified. Existing labels are external/manual and do not become PUI89 ground truth.
- Topic fit: P01 only as a small exploratory candidate if original images and labels pass exact-file rights review; it does not cover PUI89's four-stage tree-side maturity task and must not be represented as validated four-stage data.

### GT05 — D²-City dashcam video (China-published source)
- Source: https://www.scidb.cn/en/detail?dataSetId=804399692560465920
- Evidence: Dataset landing search result identifies D²-City as a large-scale dashcam video dataset and declares CC BY 4.0, which permits commercial reuse with attribution. The dataset is associated with DiDi AI Labs / Chinese researchers.
- China policy: China publication/capture origin is not itself a reason to reject real-world media. Do not use any China-origin/controlled hardware, cloud, compute, storage, or AI model to acquire/process it.
- Decision: HOLD pending accessible authoritative package terms, exact video file list, privacy/consent and person/plate handling, provenance, and confirmation that no prohibited China infrastructure is required.
- Topic fit: P09 and P10; P12/P11 only if the exact footage contains suitable two-wheelers or flood conditions, which must be established by file inspection.

### GT06 — Floodwater Dataset (Belgium UAV video)
- Source: https://decide.ugent.be/datasets/floodwater/
- Evidence: Official DECIDE/Ghent University page reports 31 real flood videos, 231,024 frames and a separate 700-image/mask evaluation archive. It states the code and dataset are released under GPL-3.0. The video masks were SAM2-assisted pseudo-labels; the 700-pair evaluation set was manually annotated.
- PUI89 annotation rule: Do not use the pseudo-label masks as ground truth. Do not import the human-annotated 700-pair set into a PUI89 workflow that prohibits human annotation. Raw video may be considered separately only if its rights and file-level terms permit PUI89's intended use.
- Decision: HOLD for raw video pending legal review of GPL-3.0 dataset terms, source-video rights, and exact file permissions. The published labels are not approved for PUI89 ground truth.
- Topic fit: P11 flood/water perception (visible water segmentation only); not metric water-depth ground truth unless independent depth references exist.

### GT07 — Kled Consumer Dashcam Video (1.2M clips)
- Source: https://www.kled.ai/datasets/upload-your-dashcam
- Evidence: Vendor page states 1.2M+ raw MP4/MOV clips, 100+ countries, 6,000+ contributors, non-exclusive commercial training license, contributor opt-in, and intended use for commercial model training. Includes ordinary roads and two-wheeler traffic.
- Cost gate: Page offers sample requests and enterprise contact but does not establish that the sample/data is free of charge. PUI89 prohibits paid services and purchases.
- Decision: HOLD. Request only a no-cost sample if one is explicitly available without purchase, subscription, paid service, or commitment; verify exact-file license, privacy, contributor consent, and price before any acquisition. No paid engagement is authorized.
- Topic fit: P09/P10 road hazards; P12 two-wheeler future-state only for clips with suitable motorcycles/scooters and temporal context.

### GT08 — Kled Rain, Fog, Flood and Haze photos
- Source: https://www.kled.ai/datasets/upload-your-dashcam (related dataset listing: Rain, Fog, Flood and Haze, 10,000 photos)
- Evidence: Vendor page describes real Southeast Asian monsoon rain, floodwater, tropical fog and haze photos. Commercial file-level terms and free/no-cost availability were not established in the public page.
- Decision: HOLD. No purchase or paid service. Consider only if vendor confirms a free sample and provides exact-file commercial training rights, consent/privacy terms and provenance.
- Topic fit: P09/P10 weather/road hazard; P11 flood imagery only if scenes contain measurable depth references (otherwise visible water only).

### GT09 — Ego4D
- Source: https://ego4d-data.org/
- Evidence: Requires a license agreement/access approval; commercial model-development permission must be confirmed in the current signed terms, not inferred from free access or research availability.
- Decision: HOLD pending signed agreement and exact permitted use.
- Topic fit: Potential transfer/evaluation for P04/P07/P09 only if the signed license permits and the scenes are relevant.

## Priority order for next intake actions
1. EgoAtlas and EgoAtlas-100h: complete access request/terms review; prepare an exact-file manifest after access is granted.
2. GrandTour: obtain access, full sensor/device bill of materials, exact data manifest and ShareAlike legal review; then assess P05/P06 data quality.
3. D²-City: retrieve authoritative package metadata and rights evidence; apply privacy filtering and keep all acquisition/processing outside prohibited China infrastructure.
4. Coconut: obtain the original RawRipe source package/IEEE rights statement; separately search for tree-side coconut images with four observable maturity stages and explicit commercial AI-training rights.
5. Floodwater: isolate raw video from pseudo-labels/manual labels; legal review GPL-3.0 and source-video rights; require independent water-depth reference if metric depth is claimed.
6. Kled dashcam and flood-weather imagery: proceed only if a free no-obligation sample is confirmed; no payment, subscription or purchase.

## PUI89 download and training gate
No download is authorized by this document. For every selected exact file: record URL and license snapshot; obtain purpose-specific Founder approval; download only through an allowed non-China-controlled route to permitted storage; record bytes, format, file inventory and SHA-256; quarantine; run malware/archive/decoder/integrity checks; approve test and training separately; only then run training. Checkpoints require hash, config, code commit, data manifest and environment provenance. Runtime tests and validation require reproducible logs and independent references. Mark insufficient reference labels as UNKNOWN.

## Current evidence-based execution counts for this supplement
| Stage | Count |
|---|---:|
| New source candidates reviewed | 9 |
| Conditional | 3 |
| Hold | 6 |
| Rejected | 0 |
| Exact files downloaded with verified SHA-256 | 0 |
| Quarantined exact files | 0 |
| Test-use approved exact files | 0 |
| Train-use approved exact files | 0 |
| Training runs | 0 |
| Verified checkpoints | 0 |
| Runtime tests | 0 |
| Validations | 0 |

**Reporting integrity:** This supplement records source research only. It does not claim that any source has granted PUI89 file-level approval, that any files have been downloaded, or that training/testing has occurred.