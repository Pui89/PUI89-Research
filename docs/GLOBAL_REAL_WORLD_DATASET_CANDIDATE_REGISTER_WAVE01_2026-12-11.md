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
