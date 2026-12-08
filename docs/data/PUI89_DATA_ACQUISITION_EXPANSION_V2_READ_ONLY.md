# PUI89 Data Acquisition Expansion V2 — Read-Only Discovery Register

**Record date:** 2026-12-08  
**Status:** DISCOVERY REGISTER / NOT APPROVED FOR DATA USE. This is a source-discovery and evidence-tracking record only. No third-party image, video, dataset, model or binary was downloaded, redistributed, labelled, or used for training in this work.

## 1. Approval boundary

Owner-approved scope: global dataset discovery; original-video discovery and frame-value planning; manufacturer/government source discovery; cross-industry gap discovery for the canonical 12 topics; item-level commercial-rights and provenance checks; hard-case/missing-data discovery; multi-model inspection planning only for rights-cleared material; separate registers for six products and twelve topics; pass/reject/pending reporting.

**Controls:** read-only research activity; no main-branch edits; no merge; no purchase or paid service; no paid API/cloud/GPU; no download or use where rights are unclear; no training until each dataset/asset passes the rights, provenance, privacy/ethics, quality and owner-approval gates. No China-origin/control resources. Search-result snippets and aggregator statements are leads, not legal evidence. Verify the original publisher's exact licence, version, asset scope, attribution, derivative/training permissions and any third-party components.

## 2. Canonical portfolio and 12-topic mapping

Topic IDs and titles are copied from the PUI89 12-topic research framework. They are research candidates, not simultaneous experiments.

| Product | Topic ID | Canonical topic | Discovery emphasis / missing evidence |
|---|---|---|---|
| Coconut Harvest AI | C01 | Grounded and Uncertainty-Aware VLM for Four-Stage Coconut Maturity Assessment | Real orchard bunch imagery/video; four visible stages; cultivar, tree, orchard, season, distance, occlusion, expert ground truth |
| Coconut Harvest AI | C02 | Uncertainty-Aware Coconut Detection, Range Estimation and Robotic Harvest-Target Localization | Calibrated RGB/depth or multi-view, measured range/pose, camera calibration, bunch geometry |
| Sentinel | S01 | Multimodal Terrain-State Estimation and Slip-Aware Locomotion for a Quadruped Inspection Robot | Synchronized RGB/depth/LiDAR/IMU/proprioception, terrain and slip labels, robot/site equivalence |
| Sentinel | S02 | Balance-Loss Prediction and Recovery-State Assessment for Safe Quadruped Inspection | Controlled perturbation sequences, IMU/joint/foot-contact/body-pose, event labels and safety protocol |
| AI HOME | H01 | Privacy-Preserving, Identity-Free Perception for Shared Residential Common Areas | Lawful privacy-reviewed lobby/corridor RGB/depth/thermal; identity suppression and privacy leakage tests |
| AI HOME | H02 | Uncertainty-Aware Human-Aware Indoor Navigation and Safe-Hold Decisions | Indoor navigation sequences, doorways, people/obstacles, sensor dropout, clearance and safe-hold labels |
| AI NOMAD | N01 | Learning Adaptive Wheel–Terrain Interaction for a Compact Four-Wheel Mobile Assistant | Wheel speed/current, IMU, payload, surface and route telemetry; calibrated wheel-terrain ground truth |
| AI NOMAD | N02 | Uncertainty-Aware Traversability and Mobility-Failure Prediction for Four-Wheel Outdoor Robots | Grass/gravel/soil/slope/wet terrain, traversability labels, slip/stuck events and route holdouts |
| AI Global SUV | V01 | Evidence-Grounded, Uncertainty-Aware Multimodal Temporal World Modeling for Predictive Road-Hazard Intelligence | Rights-cleared multi-camera road video, route/time groups, adverse weather and hazard event labels |
| AI Global SUV | V02 | ECHO-Safe: Evidence-Conditioned Self-Challenging Intelligence for Reliable Road-Hazard Warnings | Hard negatives, conflicting/missing sensors, ambiguous scenes, annotated evidence sufficiency |
| AI Step-Through Scooter | M01 | Uncertainty-Aware Multimodal Flood-Hazard Perception and Water-Depth Estimation for Rider Risk Assessment | Rider-view flood/wet-road video, measured shallow-water depth, road geometry, safe collection |
| AI Step-Through Scooter | M02 | Action-Conditioned Hybrid World Models for Predictive Mobility in Two-Wheelers | Synchronized rider inputs, speed, IMU, wheel/vehicle state, road context and Mild-Hybrid telemetry |

## 3. First-pass global source discovery

**Important:** The following are discovery leads, not blanket approvals. Status is deliberately conservative. A licence stated by an index or landing page must be rechecked at the dataset's original publisher and, where relevant, at individual asset level.

| Source / lead | Potential topic fit | Publicly surfaced rights/status | Register decision |
|---|---|---|---|
| [GrandTour / ANYmal dataset](https://grandtour.leggedrobotics.com/) | S01/S02; multimodal legged-robot perception and terrain | Landing page states dataset CC BY-SA 4.0 and software MIT; modalities include cameras, LiDAR, RGB-D, depth, IMU and proprioception | **PENDING PRIMARY REVIEW** — inspect repository/data terms, exact asset licence, attribution/share-alike implications, access conditions and robot-data limitations |
| [GOOSE off-road dataset](https://goose-dataset.de/) | S01, N01, N02; terrain segmentation and off-road perception | Landing page states CC BY-SA; RGB/NIR, point clouds, masks and localization | **PENDING PRIMARY REVIEW** — verify exact licence text/version, attribution and share-alike obligations, files and platform-specific scope |
| [QUT Centre for Robotics Open Source datasets](https://open.qcr.ai/dataset/) | H01/H02, N02, V01/V02, M01/M02; indoor, road, night, trip-hazard and other robotics data | Portal lists multiple downloadable datasets, but terms vary by dataset | **PENDING PER-DATASET REVIEW** — do not infer one licence for the whole portal; identify exact dataset and source terms |
| [AI in Agriculture dataset directory](https://aiinagriculture.org/datasets/) | C01/C02; agriculture/fruit/field-robot adjacent datasets | Directory reports mixed licences and explicitly identifies non-commercial, unclear and commercial-use candidates | **DISCOVERY INDEX ONLY** — use to find original publishers; never treat directory as licence authority |
| [Open QCR / Trip Hazards on a Construction Site](https://open.qcr.ai/dataset/) | H02/N02; obstacle and traversability hard cases | Listed on QUT portal; exact dataset licence not established in this first pass | **PENDING** — retrieve dataset-specific terms and source repository before any use |
| [ROD Dataset repository](https://github.com/Real-time-Obstacle-Detector/ROD-Dataset) | V01/V02/M01/M02; road objects, road users, potholes and obstacles | Repository page states MIT; 24,326 annotated street-level images described | **PENDING PRIMARY REVIEW** — verify repository LICENSE, image provenance and whether all embedded images are covered by MIT; code licence does not automatically clear image rights |
| [OvalBee dataset catalogue](https://ovalbee.com/datasets) | C01, V01/V02, M01/M02; discovery across agriculture, road damage, vehicles and manufacturing | Aggregator lists mixed CC0/CC-BY/custom/publicly-available terms | **DISCOVERY INDEX ONLY** — source records and asset-level rights must be verified independently |
| [OverMaps data licensing](https://business.ovr.ai/robotics-data/data-licensing) | H01/H02, N02, V01/V02; multi-view, depth, geometry and navigation | Page describes a free sample and separately licensed larger archives | **HOLD / NO PURCHASE** — do not use paid/licensed full archive; any sample remains pending exact terms, provenance and permitted ML/commercial use |
| [Waymo Open Dataset](https://waymo.com/intl/en-ca/open/about/) | V01/V02; multimodal road-scene and temporal data | Official page states non-commercial use | **REJECT FOR PUI89 COMMERCIAL PIPELINE** — non-commercial restriction conflicts with policy |
| [Construction Traversability Dataset](https://huggingface.co/datasets/vla-model/construction-multimodel-dataset) | S01/N02; terrain segmentation and RGB-LiDAR | Dataset card states CC BY-NC 4.0 and explicitly prohibits commercial use | **REJECT** — non-commercial restriction |
| [BotanicGarden dataset paper](https://backoffice.biblio.ugent.be/download/01HNHTSWYGXYRGJMBDWQB4C2AZ/01HNHTZ5C3YMBSJBBAYGRPRXW4#page=3) | N01/N02; four-wheel outdoor robot in natural environments | Available paper text indicates IEEE publication restrictions; dataset licence/redistribution not established | **HOLD / DO NOT ACQUIRE** — paper access is not dataset permission; seek explicit data licence from authors |
| [Global agricultural source index](https://aiinagriculture.org/datasets/) — examples such as PlantDoc, AppleGrowthVision, TomatoMAP | C01/C02; annotation methods and cross-crop transfer only | Index reports some CC BY-4.0 candidates, but this does not establish coconut-domain suitability or primary-source rights | **PENDING / TRANSFER-ONLY** — no substitution for coconut orchard ground truth |

### First-pass finding

- **No dataset or asset is APPROVED for training by this register yet.**
- Strongest high-value leads for immediate primary-source review: GrandTour (Sentinel), GOOSE (Sentinel/NOMAD), QUT portal (HOME/NOMAD/road/scooter discovery), and ROD (road-object discovery).
- Coconut-specific maturity, calibrated target range/pose, lawful residential common-area privacy data, scooter rider-view flood depth, and synchronized Mild-Hybrid two-wheel telemetry remain **critical missing-data areas**.
- A road/car dataset is not scooter validation; a generic quadruped dataset is not proof for PUI89 hardware; cross-crop agricultural imagery is not coconut maturity ground truth.

## 4. Video discovery and valuable-frame policy

No original video has been downloaded in this pass. For each candidate video, record: original publisher URL; creator/rights holder; exact licence/permission; whether commercial ML training, derivative frames, storage and publication are permitted; capture date/site if known; camera/sensor; audio/privacy; and content hash only after lawful acquisition.

Frame extraction is allowed only after the source video itself is approved for the intended use. Do not scrape streaming sites or extract frames from search previews. Select frames by event/scene change, viewpoint, distance, lighting, occlusion, sensor condition and hard-case value; deduplicate near-identical frames. Preserve video ID, timestamp, source hash and extraction method so each frame traces back to its source. Video-frame reuse inherits the source video's restrictions.

## 5. Multi-model inspection plan (not executed)

For approved assets only, use complementary model families rather than running every model on every file:
- Detection / grounding: object detector and phrase-grounded detector.
- Segmentation: semantic/instance segmentation for terrain, road surface and crop regions.
- Depth / geometry: monocular depth only as a proxy; calibrated depth or measured references required for metric claims.
- VLM: structured description and candidate label suggestions, never ground truth by itself.
- Temporal models: event/change detection for video sequences.
- Quality / duplicate / OOD: blur, exposure, duplicate clustering, domain-shift and uncertainty screening.

Record model name/version, origin, code/weight licence, source, hash, inference settings and output. Model outputs are suggestions; human review and independent ground truth remain required. No candidate model is automatically approved by this plan. Do not use China-origin/control models or unclear model weights.

## 6. Asset-level approval gates

| Gate | Status | Minimum evidence |
|---|---|---|
| D0 | DISCOVERED | Original source URL, publisher and candidate topic |
| D1 | RIGHTS REVIEW | Exact licence/permission, version, commercial use, ML training, derivatives, redistribution, attribution and third-party content scope |
| D2 | PROVENANCE REVIEW | Creator/capture origin, date, chain of custody, file/source hashes, edits and dataset version |
| D3 | PRIVACY / ETHICS REVIEW | Consent or lawful basis, personal data, faces/plates/locations, sensitive sites, retention and minimisation |
| D4 | TECHNICAL QA | File integrity, resolution, modality, labels, duplicates, class balance, metadata and known bias |
| D5 | TOPIC MAPPING | Explicit product/topic ID, intended task, exclusions and evidence relevance |
| D6 | OWNER APPROVAL | Explicit item-level approval for a specified use and dataset version |
| D7 | EXPERIMENT READY | Frozen manifests, leakage-resistant split, annotation QA, protocol and analysis plan |

Only D6 plus D7 permits an experiment. Publication, redistribution and product use may require separate permissions and approvals. If rights are unclear, status remains **HOLD**; if non-commercial or otherwise incompatible, status is **REJECTED**.

## 7. Reporting metrics

Report counts separately; do not conflate sources, datasets, videos, frames and unique images.

- Candidate sources discovered
- Primary-source licence pages reviewed
- Dataset records with verified commercial/ML-training rights
- Rejected non-commercial / incompatible records
- Pending or ambiguous rights records
- Provenance-complete records
- Privacy/ethics-cleared records
- Unique approved images and videos (only after lawful acquisition and deduplication)
- Candidate video frames / retained unique frames (only after source-video clearance)
- Coverage by each of the 12 topics and each hard-case stratum
- Missing-data priorities and next verification action

**Current report:** 12 topics mapped; 10 unique source records represented in the first-pass table (including topic-specific entries from shared discovery portals); 0 datasets/assets approved for training; 2 explicit non-commercial exclusions identified (Waymo Open Dataset and Construction Traversability Dataset); remaining leads pending primary-source or per-dataset review. Counts describe this initial desk-research pass only, not a complete global search.

## 8. Source notes and citations

Initial discovery was informed by public source pages:
- GrandTour: https://grandtour.leggedrobotics.com/
- GOOSE: https://goose-dataset.de/
- QUT Open Robotics datasets: https://open.qcr.ai/dataset/
- AI in Agriculture directory: https://aiinagriculture.org/datasets/
- ROD Dataset: https://github.com/Real-time-Obstacle-Detector/ROD-Dataset
- OvalBee catalogue: https://ovalbee.com/datasets
- OverMaps licensing: https://business.ovr.ai/robotics-data/data-licensing
- Waymo Open Dataset terms: https://waymo.com/intl/en-ca/open/about/
- Construction Traversability Dataset card: https://huggingface.co/datasets/vla-model/construction-multimodel-dataset

This is a dated initial discovery snapshot. Recheck source pages and exact terms before any approval because licences and dataset versions can change.
