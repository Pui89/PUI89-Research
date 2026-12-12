# PUI89 Global Real-World Dataset Candidate Register — Intake Wave 01

**Date:** 2026-12-11  
**Purpose:** Prioritised global source leads discovered for the six PUI89 products.  
**Status:** DISCOVERY REGISTER ONLY. No media files have been downloaded, rights-cleared, annotated or approved for training in this update.

> A source listing is not a permission grant. Every row remains subject to the D0–D8 gates in [Global Real-World Media Intake & AI Training Policy v2.0](../GLOBAL_REAL_WORLD_MEDIA_INTAKE_AND_AI_TRAINING_POLICY_V2.0.md).

## 1. Highest-priority candidate leads

| ID | Candidate / region | Real-world media and relevance | Rights / access signal | Current decision | PUI89 fit |
|---|---|---|---|---|---|
| AGR-001 | RawRipe fruit maturity images — source authors / IEEE publication; country and control still to verify | 1,630 reported real RGB images across 10 fruit types, including coconut raw/ripe classes. Coconut maturity relevance is direct but small and only two maturity labels; not a substitute for PUI89's four maturity classes. | Repository reports CC BY 4.0, but says original dataset is obtained through IEEE Xplore and the GitHub repo mainly contains structure/conversion scripts. Verify original publisher, download terms, exact licence scope and creator rights. | **HOLD — original media rights and provenance verification** | Coconut Harvest AI |
| AGR-002 | CitrusFarm — University of California Riverside, USA | Real agricultural robot dataset: stereo RGB, depth, monochrome, NIR, thermal, LiDAR, IMU, GPS-RTK and wheel odometry; 3 fields, 7 sequences, 1.7 hours. Citrus domain, useful for field robotics/localisation, not coconut maturity. | Official project page and AWS registry report CC BY-SA 4.0. Share-alike obligations need legal review for commercial model/derivative use; verify source assets and dataset download terms. | **CONDITIONAL / HOLD pending share-alike review** | Coconut (field robotics only), Sentinel, NOMAD |
| AGR-003 | Baby broccoli field RGB-D dataset — Australia / 2026 Data in Brief article | 1,759 real paired RGB/depth images collected using RealSense D435 on an autonomous mobile platform at commercial farms, day and night. Useful field harvesting, depth and illumination robustness benchmark; not coconut data. | PubMed abstract reports public availability and CC BY 4.0. Verify article DOI, original repository, licence file, download link and all third-party rights. | **HOLD — verify original repository and exact files** | Coconut (method/3D perception), Sentinel/NOMAD outdoor perception |
| AGR-004 | DeepWeeds — Australia | Real in-situ weed images; potential vegetation/background and field-condition robustness benchmark. | Discovery catalogue reports CC BY 4.0. Verify the original dataset publisher's current licence, source/capture provenance and files. | **HOLD — source licence check** | Coconut, Sentinel, NOMAD |
| AGR-005 | TomatoMAP — source project / Germany | Real fruit imagery with maturity/stage and detection/segmentation labels; useful fruit perception transfer study, not coconut ground truth. | Discovery catalogue reports CC BY 4.0. Verify original publisher, exact data files and AI training rights. | **HOLD — source licence check** | Coconut |
| ROB-001 | GrandTour ANYmal D — ETH Zurich / Switzerland | Real quadruped dataset: 49+ environments, approximately 150k images, 40k LiDAR point clouds, cameras, RGB-D, LiDAR, IMU, proprioception and GNSS. Highly relevant to outdoor inspection, terrain, localisation and sensor fusion. | Official dataset page says CC BY-SA 4.0 and commercial use permitted with share-alike; ETH Research Collection metadata says “In Copyright — Non-Commercial Use Permitted”. These terms conflict. | **HOLD — do not download for training until ETH rights holder resolves conflict in writing** | PUI89 Sentinel; limited NOMAD perception |
| ROB-002 | Galaxea Open-World Dataset — Galaxea | Reported 500+ hours of real mobile manipulation video across homes, kitchens, shops and offices; RGB/stereo, proprioception, action and language. | Publisher terms reported CC BY-NC-SA 4.0; non-commercial only. | **REJECT for PUI89 commercial training** unless separate commercial licence is granted in writing. | AI HOME / NOMAD research comparison only, no training |
| ROB-003 | NVIDIA PhysicalAI Robotics datasets — NVIDIA / global publisher | Multiple robot datasets are indexed; some are real and some simulated. Must select only explicitly real-world subsets and verify each dataset's source and media. | Different datasets have different terms; some Purdue-listed releases are CC BY 4.0, others CC BY-NC 4.0. Do not infer permission from the NVIDIA brand or collection name. | **HOLD — item-by-item source/licence/origin review** | AI HOME, NOMAD, Sentinel |
| AV-001 | NVIDIA PhysicalAI-Autonomous-Vehicles — NVIDIA; collection across 25 countries | Dataset card reports 1,700 hours, 306,151 20-second clips, multi-camera for all clips, LiDAR for 298,325 and radar for 160,760. Real sensor recordings. | Dataset card says commercial/non-commercial AV use is permitted under a specific NVIDIA licence agreement; access requires account, acceptance and token. AV-only field of use. | **CONDITIONAL / HOLD until current agreement and model-derivative, entity, origin/control and access conditions are reviewed** | PUI89 AI Global SUV; selected perception methods may inform scooter but domain gap remains |
| AV-002 | Waymo Open Dataset — Waymo / USA | Real road video, LiDAR, maps and object labels; useful benchmark for road perception. | Current Waymo terms are non-commercial and prohibit using dataset or trained models in vehicle operation, production systems or primarily commercial purposes. | **REJECT for PUI89 commercial training** absent a separate written commercial licence. | SUV/scooter comparison only |
| AV-003 | Oxford RobotCar — University of Oxford / UK | Real urban road recordings with camera, LiDAR and GPS/INS. | Purdue dataset index lists CC BY-NC-SA 4.0. | **REJECT for PUI89 commercial training** absent separate commercial permission. | SUV/scooter comparison only |

## 2. Additional source discovery channels

These are indexes or repositories, not blanket-approved datasets:

- [AI in Agriculture dataset catalogue](https://aiinagriculture.org/datasets/) — agriculture and crop/weed/fruit/phenotyping.
- [AI in Agriculture licensing guide](https://aiinagriculture.org/datasets/licences/) — highlights dataset-vs-code licence traps, conflicting licences and item-level restrictions.
- [RobotData](https://robotdata.dev/) — discovery index for real-world robotics datasets such as Open X-Embodiment, BridgeData V2, DROID and RT-1. Check original dataset cards and rights individually; some records may have custom, research-only or unclear terms.
- [Kinetic Blocks Open Data](https://kineticblocks.com/open-data) — robot and first-person video discovery index; the publisher's licence governs each dataset.
- [TrueLabel Physical AI Dataset Directory](https://truelabel.ai/datasets) — broad discovery index; verify every dataset at its original publisher and independently check source ownership/control.
- [Purdue RCAC Anvil AI datasets / OSDF](https://www.rcac.purdue.edu/news/7955) — convenient index and public read-only access, but constituent datasets have different licences and synthetic content must be excluded from real-media counts.
- [Wikimedia Commons](https://commons.wikimedia.org/), [Openverse](https://openverse.org/), [GBIF](https://www.gbif.org/) and [iNaturalist](https://www.inaturalist.org/) — per-asset rights, contributor and privacy review required.

## 3. Product-specific acquisition gaps

| Product | Highest-value gap to fill | Direct first-party targets |
|---|---|---|
| Coconut Harvest AI | Real coconut bunch videos across four maturity classes, whole-tree and ground-based boom viewpoints, height/distance, mixed maturity bunches and cutting context. | Coconut research stations, agricultural universities, growers, plantation operators, harvesting-equipment makers and extension agencies in coconut-growing regions worldwide. |
| Sentinel | Real quadruped inspection footage on rough ground, vegetation, mud, gravel, stairs, slopes, water edges, obstacle negotiation and recovery; synchronized RGB/depth/LiDAR/IMU. | Robot makers, legged-robot labs, industrial inspection operators, infrastructure/utility research groups and field robotics programmes. |
| AI HOME | Real indoor RGB-D and thermal footage with safe human-aware navigation, clutter, floor transitions, doors and lighting variation. | Robotics labs, assistive-technology centres, building research groups and home-robot manufacturers with documented consent. |
| AI NOMAD | Suitcase-height viewpoint recordings of pavements, curbs, ramps, steps, crossings, crowds, luggage and wet surfaces. | Mobility research labs, public-space accessibility programmes, luggage/mobility manufacturers and first-party controlled captures. |
| Global SUV | Real multi-country road video/sensor data with road hazards, rain, night, standing water, road users and sensor-health signals. | Automotive OEMs, Tier-1 suppliers, road authorities, vehicle testing centres and sensor manufacturers. |
| Step-Through Scooter | Real rider-view scooter/motorcycle footage under varied road, traffic, weather and night conditions. | Motorcycle/scooter OEMs, helmet/camera makers, road-safety institutes, transport agencies and rider research programmes. |

## 4. Intake actions and status

1. Register each lead in the source manifest with a named owner and a next verification action.
2. Obtain a small sample only after confirming that sample access itself is lawful and permitted.
3. Verify licence and origin/control before bulk download.
4. For direct first-party capture, use a written permission form explicitly covering commercial AI training, validation, derivative models and retention/deletion.
5. Download only the smallest representative subset first; record SHA-256 and metadata; do not pull multi-terabyte corpora without a documented need and no-cost storage/compute plan.
6. Promote assets to annotation and training only after every mandatory checklist item in Policy v2.0 passes.

**This register is a discovery output, not an acquired-data inventory.** Current verified counts for files downloaded, rights-cleared assets, approved training assets, annotations and trained runs remain **NOT YET VERIFIED**. Do not report these as zero or as completed without an actual repository inventory and evidence records.

## 5. Sources checked

- RawRipe repository: https://github.com/ai-agriculture-circuits-and-systems/RawRipe
- CitrusFarm AWS Registry: https://registry.opendata.aws/citrus-farm/
- CitrusFarm original repository: https://github.com/UCR-Robotics/Citrus-Farm-Dataset
- Baby broccoli RGB-D data article: https://pubmed.ncbi.nlm.nih.gov/41809899/
- GrandTour official page: https://grand-tour.leggedrobotics.com/
- GrandTour ETH Research Collection record: https://www.research-collection.ethz.ch/items/09193641-7e9d-45e0-8f15-a832bd8d57a8
- GrandTour data access: https://grand-tour.leggedrobotics.com/dataset
- Galaxea Open-World Dataset: https://kineticblocks.com/open-data/galaxea-open-world-dataset
- NVIDIA PhysicalAI-Autonomous-Vehicles: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles
- Waymo Open Dataset terms: https://waymo.com/intl/es/open/terms/
- RobotData index: https://robotdata.dev/
- Kinetic Blocks Open Data: https://kineticblocks.com/open-data
- Purdue RCAC dataset announcement: https://www.rcac.purdue.edu/news/7955


## Policy v3.0 status update — 11 December 2026

The proposed [PUI89 Global Fast-Track Real-World Media Intake & AI Training Policy v3.0](PUI89_GLOBAL_FAST_TRACK_REAL_WORLD_MEDIA_INTAKE_AND_AI_TRAINING_POLICY_V3.0.md) introduces three permission levels (discovery/metadata, lawful quarantine/non-ML QA, and cleared dataset/AI use), parallel independent gate reviews, non-automatic treatment of share-alike licences, explicit conditional-resolution workflows, and separate intake/training readiness states. This is a policy proposal only: it does not grant rights, approve candidates, or report any files downloaded or trained. Candidate statuses in this register remain unchanged until new evidence is reviewed.


## Global intake discovery — Wave 02 (12 December 2026)

**Status:** Discovery leads only. No media files were downloaded, no contributor permission was obtained, and no candidate is approved for training by this register. Counts below describe publisher/catalogue claims, not PUI89-acquired assets.

| ID | Candidate / source | Real-world content and relevance | Licence / access signal | PUI89 decision and next action |
|---|---|---|---|---|
| W02-001 | [DROID — Stanford IRIS / REAL Labs](https://droid-dataset.github.io/) | Reported 76,000 real robot trajectories, about 350 hours, 52 buildings, synchronized RGB/stereo video, depth and robot state/actions; potentially useful for HOME indoor scene understanding and Shared AI Core embodied perception, not mobile navigation ground truth. | Project paper/source reports CC BY 4.0; verify exact release files, contributor authority, privacy/consent, component scope and any third-party material. | **CONDITIONAL / HOLD.** Pin original release and licence; inspect privacy/people and exact binary manifest before sample intake. |
| W02-002 | [Kled Consumer Dashcam Video](https://www.kled.ai/datasets/upload-your-dashcam) | Vendor states 1.2M+ clips, 6,000+ contributors, 100+ countries, MP4/MOV and non-exclusive contributor-cleared commercial training rights; potentially useful for SUV and broad road-scene robustness, with two-wheeler traffic mentioned. | Vendor describes a commercial licence and contributor opt-in; no evidence yet of no-fee access, price, sample terms, asset-level rights, withdrawal, privacy or China-control screening. | **HOLD — commercial rights claim promising, access cost/terms unverified.** Request a no-fee sample/permission route only; do not purchase or imply approved intake. |
| W02-003 | [360_Bangkok motorcycle POV](https://github.com/PongNJ/360_Bangkok) | Real 360-degree helmet-mounted motorcycle journeys in Bangkok, 5.6K/30fps reported; direct scooter/motorcycle viewpoint relevance. Repository describes Mapillary-hosted video and raw files available by request. | Repository does not establish a PUI89 commercial AI-training licence for the raw videos or Mapillary-hosted material. | **HOLD-LINK-ONLY.** Contact original researchers/rightsholders for explicit no-fee commercial AI-training permission and participant/privacy conditions. |
| W02-004 | [BDMCPF motorcycle road-condition POV](https://huggingface.co/datasets/arissassina/dantdm) | One reported 3.78 GB motorcycle POV video from Bangladesh for road-condition analysis; directly relevant modality but currently very small sample. | Dataset card states CC BY 4.0; uploader authority, raw video provenance, privacy, capture origin and exact revision must be verified. | **CONDITIONAL / HOLD.** Verify original uploader and immutable revision, inspect file inventory and rights before any download. |
| W02-005 | [GrandTour ANYmal D](https://grand-tour.leggedrobotics.com/) | Large real quadruped multi-sensor dataset with 49+ environments, 150k images, 40k LiDAR point clouds and multiple cameras/depth/IMU/proprioception. | Project page states CC BY-SA 4.0; ETH repository metadata previously surfaced conflicting non-commercial rights wording. | **HOLD.** Obtain written resolution from rights holder/institution before any ML use. |
| W02-006 | [RawRipe](https://github.com/ai-agriculture-circuits-and-systems/RawRipe) | 1,630 reported real fruit images; 150 reported coconut images across only raw/ripe categories. | GitHub repo says original media are obtained via IEEE Xplore and repository licence may cover scripts rather than image archive. | **HOLD.** Resolve original media rights; not adequate for PUI89's four-stage coconut maturity ground truth. |
| W02-007 | [Tender Coconut Dataset — Mendeley Data](https://data.mendeley.com/datasets/7gsnxrrfkr/1) | Record describes 125 views per tender coconut and a 1.96 GB ZIP; useful for object-view variation, not orchard bunch maturity. | Mendeley record states CC BY 4.0; verify creator authority, archive contents, image provenance, privacy and non-China origin/control. | **CONDITIONAL / HOLD.** Verify file-level scope and exact archive manifest; consider small lawful sample only after evidence review. |
| W02-008 | [RobotData dataset directory](https://robotdata.dev/) and [TrueLabel Physical AI directory](https://truelabel.ai/datasets) | Discovery indexes expose many robotics/Physical AI candidates and filters for modalities and commercial-use signals. | Index entries are not licences or rights-holder permission; every linked original dataset must be screened independently. | **DISCOVERY TOOL ONLY.** Use to expand leads, never mark a dataset PASS from index metadata. |
| W02-009 | [CROWD City Road Observations With Dashcams](https://crowd-dataset.github.io/) | Publisher page reports 75,147 segments and 26,274 hours across 238 countries/territories, but distributes video IDs/timestamps rather than the videos themselves; includes automated detections. | No underlying video rights are granted by a list of identifiers; original platform/source terms apply. | **METADATA-ONLY / HOLD.** Useful for geographic/road-user statistics and discovery; not a PUI89 video-training source unless original media rights are independently obtained. |
| W02-010 | [Roadscapes Video Dataset](https://huggingface.co/datasets/vijpandaturtle/roadscapes-video) | Dashcam clips with structured descriptions of driving actions and scene context. | Dataset card states CC BY-NC 4.0. | **REJECT for PUI89 commercial training** unless the actual rights holder grants a separate commercial licence. |

### Wave 02 interpretation

- Best immediate research leads to investigate further: DROID for privacy-reviewed indoor/embodied perception; BDMCPF and 360_Bangkok for motorcycle POV; Tender Coconut and RawRipe for limited coconut visual transfer; GrandTour for quadruped sensor research only after resolving licence conflict.
- Kled is a potentially valuable rights-cleared contributor pipeline, but it is not treated as free until no-fee access and terms are confirmed. No paid route is authorised.
- CROWD is an index/metadata resource, not a video corpus; do not infer rights to source video.
- Non-commercial Roadscapes is rejected for commercial PUI89 training.
- All entries remain discovery/hold/conditional/reject as shown. No new training-ready dataset is claimed.


## Global intake discovery — Wave 03 (12 December 2026)

**Status:** Primary-source screening leads only. This wave deliberately separates real-world recordings from simulated/rendered data. No media files were downloaded; no rights-holder permission was obtained; no candidate is approved for PUI89 training by this register. Publisher-reported scale is not PUI89-acquired volume.

| ID | Candidate / source | Evidence and product relevance | Rights / access finding | PUI89 decision |
|---|---|---|---|---|
| W03-001 | [NVIDIA PhysicalAI-Autonomous-Vehicles](https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles) | Publisher reports about 1,700 hours, 306k clips, 25 countries, multi-camera, LiDAR and radar; potentially relevant to SUV road-scene research. | Gated custom agreement permits internal development of autonomous vehicles / automated-driving assisted systems using NVIDIA technology; non-transferable, non-sublicensable, prohibits derivative works and redistribution, and expires 12 months after download. | **HOLD / RESTRICTED — not approved for general PUI89 model training or product distribution.** Legal review required even for a narrowly scoped internal SUV experiment; no acceptance/download authorised here. |
| W03-002 | [RoboCasa / RoboCasa365](https://github.com/robocasa/robocasa) | Simulated household robotics environments; project reports 2,500+ kitchen scenes, 3,200+ objects and 2,200+ hours of demonstrations in latest release. Useful for AI HOME task taxonomy, simulation benchmarks and synthetic-only pretraining/evaluation. | Project states code MIT and assets/datasets CC BY 4.0. Verify exact version, dependency and third-party asset licences; all generated/rendered frames remain **SIMULATED**, not real-world data. | **CONDITIONAL — SIMULATION TRACK ONLY.** Can be considered after exact release/dependency licence audit; keep separate from real-image/video totals and validate transfer on cleared real data. |
| W03-003 | [CEAR quadruped event-camera dataset](https://daroslab.github.io/cear/) | More than 100 real-world sequences from a Mini Cheetah with event camera, RGB-D, IMU, LiDAR, joint encoders and pose/calibration; relevant to Sentinel perception and motion blur/low-light research. | Project page identifies the university lab and paper but shows copyright reserved; no explicit commercial AI-training grant found on the primary page. | **HOLD — RIGHTS UNCLEAR / COPYRIGHT RESERVED.** Seek written no-fee commercial ML permission and confirm all sensor streams and participant/site rights before any intake. |
| W03-004 | [GraspNet-1Billion](https://graspnet.net/datasets.html) | Large RGB-D grasping benchmark; potentially useful only for transferable object/geometry perception, not direct Sentinel navigation or HOME safety ground truth. | Official page says CC BY-NC-SA and free non-commercial use; commercial enquiries require separate permission. | **REJECT for current commercial training** unless rights holder issues a separate written commercial licence. |
| W03-005 | [AI2-THOR / ViewSuite-AI2-THOR](https://huggingface.co/datasets/MLL-Lab/ViewSuite-AI2-THOR) | Rendered indoor scenes and view-planning examples; useful for AI HOME simulation and evaluation harness exploration. | The surfaced ViewSuite dataset card states Apache-2.0 and that images are renders of AI2-THOR scenes; confirm upstream asset notices and exact dataset revision. | **CONDITIONAL — SIMULATION TRACK ONLY.** Do not count as real media; retain provenance and separate synthetic metrics. |
| W03-006 | [GrandTour ANYmal D](https://grand-tour.leggedrobotics.com/) — re-review | Real quadruped multi-modal data with cameras, depth, LiDAR, IMU, proprioception and GNSS across 49+ environments. | Official project page states CC BY-SA 4.0; conflicting non-commercial metadata remains unresolved. | **HOLD.** Do not infer commercial permission from a secondary index; obtain rights-holder/institutional written resolution. |

### Wave 03 decisions and operating notes

- The NVIDIA AV dataset's headline commercial/non-commercial description does not override its custom agreement. Its permitted purpose, NVIDIA-technology condition, non-transferability, no-derivative/no-redistribution restrictions and 12-month term materially limit PUI89 use.
- RoboCasa and AI2-THOR are useful for simulation, task coverage, software evaluation and synthetic stress tests. They must have separate IDs, manifests, metrics and reporting from real-world media; simulation success is not field validation.
- CEAR is technically relevant but its primary page does not grant commercial ML rights. Do not treat a paper publication or public webpage as a training licence.
- GraspNet's official non-commercial terms make it ineligible for current PUI89 commercial training without a separate licence.
- No Wave 03 candidate changes the count of training-approved real datasets. Continue Wave 04 discovery for scooter POV, privacy-safe indoor recordings, coconut orchard bunch views and ground-based robot/sensor data.


## Global intake discovery — Wave 04 (12 December 2026)

**Status:** Source-level screening. No files acquired or processed. CC BY 4.0 metadata is a useful rights signal, not automatic proof of uploader authority, complete component coverage, privacy clearance or non-China control. All candidates require asset/revision-level intake review.

| ID | Candidate / source | Real-world content and relevance | Rights / provenance evidence | PUI89 decision |
|---|---|---|---|---|
| W04-001 | [MaRTA rover RGB-D-Thermal / BASEPROD labelled dataset](https://zenodo.org/records/20289198) | 5.2 GB labelled RGB, depth and radiometric thermal data from real rover traverses in Spain; eight terrain classes (compact ground, grass, bedrock, sand, pebble, rock, vegetation). Strong transfer candidate for Sentinel terrain perception and Shared AI Core RGB-depth-thermal segmentation; rover is not a quadruped and not direct robot-dog ground truth. | Zenodo record identifies University of Málaga / University of Luxembourg researchers, Spain capture location, file archive and CC BY 4.0. Verify original capture authority, linked BASEPROD lineage, exact archive contents, privacy and all upstream components. | **CONDITIONAL — HIGH-PRIORITY RIGHTS/FILE AUDIT.** No training until origin/control and archive-level rights/privacy checks pass. |
| W04-002 | [LiRAnomaly visual anomaly dataset](https://zenodo.org/records/15694846) | 31,642 normal and 5,434 anomalous RGB frames from a real Franka pick-and-place robot; anomaly classes include camera occlusion, grasp failure, gripper malfunction and path obstruction. Useful for Shared AI Core anomaly/failure perception and cautious Sentinel/HOME transfer experiments, not direct field validation. | Zenodo record names Bilkent University authors, CC BY 4.0, labels and external Google Drive data location. Verify external archive integrity, capture permissions, exact license file and whether any third-party assets exist. | **CONDITIONAL — HIGH-PRIORITY RIGHTS/FILE AUDIT.** Keep as a separate industrial-manipulation domain; do not overstate product-domain fit. |
| W04-003 | [THUD++ dynamic indoor scene dataset](https://zenodo.org/records/18459791) | 34.6 GB release includes RGB-D, trajectory files and a Unity emulator project; potentially relevant to indoor mobile-robot navigation and AI HOME. Must separate captured RGB-D from emulator-generated imagery. | Zenodo record states CC BY 4.0 but the surfaced metadata does not establish creator institutional affiliation, capture geography, beneficial control or exact split between real and simulated assets. | **HOLD — ORIGIN/CONTROL AND REAL-vs-SIMULATED AUDIT.** No intake until origin and file-level class are established; if any China-origin/control, REJECT. |
| W04-004 | [RideSafe-400 / DashCop two-wheeler dashcam videos](https://github.com/dash-cop/DashCop) | Reported 400 annotated videos (300 train / 50 validation / 50 test) from real dashcams; focuses on helmet compliance, passenger counts and two-wheeler localization. Some tasks are enforcement/e-ticket oriented and do not match PUI89's advisory-only safety boundary. | Repository says footage came from public dashcam videos “with permissions” and custom recordings, but an explicit commercial AI-training licence and asset-level rights evidence were not established in the surfaced source. | **HOLD — RIGHTS AND PURPOSE REVIEW.** Do not use for enforcement, identity or plate tracking; seek explicit commercial-training permission and confirm source-video rights before any use. |

### Wave 04 interpretation

- MaRTA and LiRAnomaly are the strongest new rights-screening leads because the records provide named institutional authors, real capture descriptions and CC BY 4.0 signals. They are still CONDITIONAL, not training-approved.
- THUD++ has a permissive Zenodo label but unresolved creator affiliation, capture origin/control and real/simulation separation; the PUI89 no-China rule is decisive.
- RideSafe-400's permission statement is not equivalent to a commercial AI-training licence. Its enforcement-oriented labels must not be repurposed into prohibited surveillance or enforcement capabilities.
- Continue prioritising original video and sensor captures, not just extracted stills. Maintain independent-capture counts and never treat thousands of adjacent frames as thousands of independent events.


## Metadata intake — Wave 05 (12 December 2026)

**Intake type:** Source metadata and rights evidence only. These records are now entered into PUI89's intake register. No binary media files were downloaded, stored, hashed or inspected in this action. No dataset is approved for annotation or training.

| Intake ID | Source | Verified source facts | Intake status | Gate blockers / next action |
|---|---|---|---|---|
| MI-W05-001 | [MaRTA RGB-Depth-Thermal Rover dataset, Zenodo 20289198](https://zenodo.org/records/20289198) | Primary Zenodo record identifies five creators affiliated with Universidad de Málaga / University of Luxembourg; capture at Bardenas Reales, Navarra, Spain; RGB PNG, depth and radiometric thermal CSV, masks at 1280×720; one ZIP listed at 5.2 GB; record explicitly links CC BY 4.0. | **METADATA-INTAKE / CONDITIONAL** | Confirm rights scope for all files and related works, source/control declarations, privacy review and storage capacity. Then acquire a lawful bounded sample or full archive; compute SHA-256 and inspect archive manifest. Rover terrain data is transfer data, not quadruped ground truth. |
| MI-W05-002 | [Tender Coconut Dataset, Mendeley Data DOI 10.17632/7gsnxrrfkr.1](https://data.mendeley.com/datasets/7gsnxrrfkr/1) | Primary record identifies five contributors and Sri Ramakrishna Institute of Technology, Coimbatore, India; describes multi-angle tender coconut still images (125 views per coconut); ZIP listed at 1.96 GB; record states CC BY 4.0. | **METADATA-INTAKE / CONDITIONAL** | Confirm CC BY applies to every file and that contributors control the imagery; inspect coconut maturity labels (record describes tender coconuts, not PUI89's four-stage tree-bunch maturity); confirm provenance/privacy and archive contents. |
| MI-W05-003 | [BDMCPF motorcycle POV, Hugging Face dataset](https://huggingface.co/datasets/arissassina/dantdm) | Dataset card states Bangladesh motorcycle POV road-condition footage, CC BY 4.0, one MP4, 3.78 GB. | **METADATA-INTAKE / HOLD** | Uploader's authority to license original footage, camera operator/participant rights, exact recording location/date, source/control and privacy remain unverified. Do not download for ML until resolved. |
| MI-W05-004 | [DROID original dataset](https://droid-dataset.github.io/) | Official project docs describe public GCS access and full raw data around 8.7 TB; a 100-episode example around 2 GB is documented. A third-party Purdue catalogue reports CC BY 4.0, but a separate source-level audit notes the official DROID project page/repository may not itself state a licence. | **METADATA-INTAKE / HOLD** | Do not rely on third-party catalogue or converter licence. Obtain authoritative written rights from DROID rights holders for commercial AI training, derivative weights and PUI89 product use; review privacy/consent and contributor scope. |

### Intake ledger and evidence accounting

- Metadata records added this wave: **4**.
- Binary datasets acquired in this wave: **0**.
- Files hashed / archive manifests inspected: **0**.
- Rights-cleared assets for PUI89 training added in this wave: **0**.
- Training-approved datasets added in this wave: **0**.
- New training / evaluation runs: **0**.

**Correction / interpretation:** MaRTA and Tender Coconut have explicit CC BY 4.0 signals on their primary repository records. This is stronger than a secondary index label, but does not alone prove every embedded or third-party component is covered, the uploader's full authority, privacy clearance or PUI89's no-China origin/control condition. BDMCPF and DROID remain HOLD for the reasons above. Metadata intake must not be represented as binary acquisition or training clearance.


## Global source screening — Wave 06 (12 December 2026)

**Status:** Metadata/source-term screening only. No Wave 06 files were downloaded, stored, hashed, annotated or used for ML. A dataset's presence in this register does not mean its full media are cleared for commercial PUI89 use.

| ID | Candidate / source | Verified source facts | PUI89 decision | Required next gate |
|---|---|---|---|---|
| MI-W06-001 | [GrandTour ANYmal D multimodal quadruped dataset](https://grandtour.leggedrobotics.com/) | Official project page reports 49+ environments, about 150,000 captured images, 40,000 LiDAR point clouds, 3 LiDARs, 10 cameras, RGB-D, depth cameras, IMUs, proprioception and RTK-GPS. It states CC BY-SA 4.0 and explicitly says commercial use/adaptation are allowed. However, the ETH Zurich research-collection record surfaced separately lists “In Copyright — Non-Commercial Use Permitted.” | **HOLD — CONFLICTING PRIMARY/INSTITUTIONAL RIGHTS RECORDS.** Technical fit is excellent for Sentinel, but no training use until ETH/rights holders reconcile the conflict in writing and confirm the actual data revision's operative terms. ShareAlike implications for model weights, outputs and product distribution also require review. | Obtain written rights clarification from ETH/RSL for commercial AI training, derivative weights and shipped PUI89 products; verify access terms, data revision, contributor scope, origin/control and privacy. |
| MI-W06-002 | [Kled Consumer Dashcam Video](https://www.kled.ai/datasets/upload-your-dashcam) | Provider page claims 1.2M+ clips (approx. 180 TB), 6,000+ contributors, 100+ countries, MP4/MOV raw video, and a non-exclusive commercial training licence with contributor opt-in. It says samples are requested through the provider; public page does not establish a zero-cost sample/full-access route or publish the complete operative licence. | **HOLD — ZERO-COST ACCESS AND CONTRACT NOT VERIFIED.** High potential for SUV/Scooter/NOMAD road-scene diversity, but not accepted as an intake source yet. | Obtain the full licence, contributor/asset-level rights and privacy evidence, no-fee access confirmation, country/recording provenance and explicit exclusion of China-origin/China-controlled material before accepting even a sample. Reject if payment or paid access is required. |
| MI-W06-003 | [Visaitech Mixed-Traffic Vehicle Detection](https://huggingface.co/datasets/visaitech/vehicle-mixed-traffic-detection) | Dataset card states CC BY 4.0, 293 annotated frames from 6 source videos and an anonymised raw archive described as 203 clips / approx. 12 GB. Example images show faces/plates pixelated; the Hugging Face viewer currently reports a dataset-generation error, so complete file availability and archive contents are not verified. | **HOLD — FILE AVAILABILITY / RIGHTS / ORIGIN REVIEW.** Potentially useful for Scooter/SUV mixed-traffic vehicle perception; only 293 annotated frames are stated, not a large labelled corpus. | Inspect repository file manifest and exact licence/attribution notices; verify source-video authority, capture countries/control, anonymisation coverage, archive integrity and no-China condition before lawful download. |
| MI-W06-004 | [CROWD — City Road Observations With Dashcams](https://crowd-dataset.github.io/) | Official project page describes a global index of dashcam segments across 238 countries/territories, with vehicle type/time labels and automatic detections/tracks. It explicitly says the video files are not included: the deposit contains video identifiers/timestamps and structured annotations. CC BY 4.0 applies to the structured data/annotations/derived CV outputs, not the underlying YouTube videos. | **METADATA-ONLY / NO VIDEO TRAINING.** May support coverage analysis, source discovery and research statistics; does not authorise copying or training on the linked YouTube footage. | Keep video IDs/timestamps as metadata only. Any separate use of original videos requires the relevant uploader/rightsholder licence and platform-compliant access. Do not scrape or download videos under this dataset's CC BY label. |
| MI-W06-005 | [MOTOR two-wheeler rider behaviour dataset](https://huggingface.co/datasets/varunpaturkar/MOTOR) | Hugging Face card reports 6,425 rows, multi-camera video metadata, rider gaze/eye-tracking and telemetry, with CC BY-NC 4.0. | **REJECT — NON-COMMERCIAL LICENCE.** Strong topical relevance to Scooter, but incompatible with PUI89's commercial-use-only training rule unless the actual rights holder grants a separate written commercial licence. | Do not download or train under current terms. Reopen only on a documented commercial licence from the rights holder. |

### Wave 06 accounting

- New source records screened: **5**.
- Metadata-only leads: **1** (CROWD).
- HOLD / rights or access verification: **3** (GrandTour, Kled, Visaitech).
- REJECT under current terms: **1** (MOTOR, CC BY-NC 4.0).
- Binary datasets acquired: **0**.
- Files hashed / manifests inspected: **0**.
- New training-approved datasets: **0**.
- Training, testing or validation runs: **0**.

**Decision note:** GrandTour's project website now expressly states commercial use under CC BY-SA 4.0, but the separate ETH institutional record states non-commercial use only. This unresolved conflict is why the source remains HOLD rather than PASS. Kled's commercial-training statement is promising but cannot override PUI89's no-paid-access condition; a no-fee route and complete contract must be confirmed first. CROWD's licence is limited to its own structured dataset and does not grant rights to source videos.


## Intake and model-readiness screening — Wave 07 (12 December 2026)

**Status:** Primary/registry source metadata review. No Wave 07 files downloaded or processed. Real capture, simulation and restricted-purpose data remain separate.

| ID | Candidate / source | Verified facts | PUI89 decision | Next action |
|---|---|---|---|---|
| MI-W07-001 | [QCAT legged robot terrain classification dataset — CSIRO](https://researchdata.edu.au/qcat-legged-robot-classification-dataset/1606263) | CSIRO-published record identifies five authors; DyRET quadruped data captured at CSIRO QCAT site, Brisbane, Australia (Nov 2019); 2,880 steps across concrete, grass, gravel, mulch, dirt and sand; foot force sensors and IMU; CC BY 4.0 and free online access are stated by the Australian Research Data registry. | **CONDITIONAL — HIGH-PRIORITY SENTINEL SENSOR DATA.** Strong real captured terrain/IMU data but no RGB/video; not a direct visual-perception dataset. The data portal requires a separate file-list/manifest and archive audit before quarantine. | Confirm CSIRO portal file manifest, exact collection-level licence, file sizes/checksums, code dependencies and data dictionary; then bounded lawful download and SHA-256 before any model use. |
| MI-W07-002 | [TartanGround — AirLab CMU](https://huggingface.co/datasets/theairlabcmu/TartanGround) | Dataset card states 63 photorealistic **simulation** environments, 878 trajectories, 1.44M+ samples, quadruped and wheeled platforms, RGB/depth/LiDAR/IMU/poses/occupancy, 17.9 TB total; CC BY 4.0. | **CONDITIONAL — SIMULATION TRACK ONLY.** Not real-world media; cannot count as real capture or field validation. | Verify full license/dependency notices and exact downloadable subsets; use only in a separately labelled simulation experiment after review. |
| MI-W07-003 | [Audi A2D2 autonomous driving dataset](https://a2d2-dataset.github.io/) | Official dataset page describes 41,277 annotated frames, 12,497 3D-box frames and 392,556 sequential LiDAR-depth frames across three southern German cities; faces and plates blurred; public AWS access. Licence is CC BY-ND 4.0, which permits commercial use but prohibits sharing adaptations. | **HOLD — DERIVATIVE/MODEL RIGHTS REVIEW.** Relevant to SUV road perception, but ND terms create unresolved risk for preprocessing, adaptation and trained model/product use. Do not train until rights-holder/legal interpretation is documented. | Obtain written Audi clarification that commercial ML training, derived weights, preprocessing and PUI89 product deployment are permitted under the operative terms. |

### Wave 07 accounting

- New candidates screened: **3**.
- Real-capture candidates: **2** (QCAT, A2D2); simulation-only: **1** (TartanGround).
- Conditional: **2**; HOLD: **1**.
- Binary datasets acquired: **0**; files hashed: **0**; new training-approved datasets: **0**.
- Real-data training/testing/validation: **0**.

**Scope note:** QCAT is useful for a narrow Sentinel terrain/contact/IMU task and does not satisfy visual perception requirements. TartanGround is explicitly simulated. A2D2's commercial-use statement does not remove its NoDerivatives condition; it remains HOLD for model training pending clarification.
