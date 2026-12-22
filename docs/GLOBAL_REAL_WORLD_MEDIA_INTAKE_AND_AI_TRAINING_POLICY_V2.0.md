# PUI89 Global Real-World Media Intake & AI Training Policy v3.1

**Policy owner:** PUI89 Founder  
**Scope:** All six PUI89 products and the Shared AI Core  
**Status:** Operational intake baseline implemented under Founder direction; each asset still requires its own evidence-backed gate approval before annotation, commercial AI training, evaluation or release.  
**Priority:** Maximise lawful, zero-cost acquisition of real photographs, real video and real sensor recordings from worldwide sources, while preserving commercial-use rights, provenance, privacy and PUI89's separate technology-sourcing exclusions.

## 1. Policy correction — remove the unnecessary intake bottleneck

The previous process treated incomplete rights verification as a reason not to bring a candidate into the intake pipeline. This is replaced by a staged system:

- **Discovery is open:** search worldwide across publishers, universities, government agencies, research groups, manufacturers, public repositories, camera/sensor programmes and direct contributors.
- **Quarantine intake is allowed:** a candidate may be recorded and, where access terms and law permit, downloaded into an isolated quarantine area before final training approval.
- **Training is gated:** no candidate enters annotation for model development, training, fine-tuning, validation or product evaluation until the required rights, provenance, origin/control, privacy and quality gates are passed.
- **Unclear is HOLD, not automatic permanent rejection:** actively seek the original licence, permission, author clarification or a lawful alternative. Never silently promote HOLD to PASS.
- **No circumvention:** do not bypass access controls, paywalls, account restrictions, robots restrictions, technical protections or explicit site terms. No scraping of search thumbnails or social-media content as a shortcut.

**Free means no purchase, subscription, paid API, paid cloud, paid GPU or other paid acquisition cost. Free access does not mean free of copyright, privacy or licence restrictions.**

This policy applies to data acquisition. It does not prohibit properly licensed software, libraries or model weights from being evaluated separately under the software/model licensing policy.

## 2. Global search and source eligibility

There is no five-country limit. Search all countries and regions worldwide, including public-sector, academic, commercial-publisher and first-party sources, subject to the checks below.

### Mandatory exclusions

Reject a source or asset when evidence establishes any of the following:

1. Unverifiable source identity, provenance or material chain of custody after reasonable investigation.
2. Explicit non-commercial, research-only, academic-only or personal-use-only terms where the intended PUI89 use is commercial.
3. Terms that prohibit machine-learning/AI training, commercial exploitation, adaptation needed for the intended use, or the required internal use.
4. No licence/permission, contradictory terms, or unresolved restrictions after reasonable attempts to clarify.
5. Unlawfully obtained, privacy-invasive, confidential, sensitive, unlawfully recorded or otherwise unauthorised media.
6. Synthetic, simulated, rendered, AI-generated, game-engine or digitally fabricated imagery/video when the record is intended to satisfy the **real-world media** intake requirement.
7. China-origin or China-controlled **AI models/weights, cloud/compute infrastructure, hardware, sensors, robots or other technology resources**. These are technology exclusions, not a ban on media/data.

A dataset captured in China, created by a Chinese research group, published by a Chinese institution or hosted on a China-based platform is **not rejected for that reason**. China-origin real photographs, real videos and raw real-world datasets may enter discovery, metadata intake, lawful quarantine, annotation, testing and validation as permitted by their rights and the gates below. Commercial AI training is permitted only after explicit commercial-use and AI-training rights are verified for the exact files and purpose. Record capture geography, original creator, publisher, owner/control, collection programme, platform and hosting separately. This media permission does not authorise PUI89 to adopt or procure China-origin AI models/weights, cloud/compute, hardware, sensors or robots.

### Source checks

Record and verify separately: original creator; original publisher; dataset maintainer; beneficial ownership/control; source country; capture country/region; hosting location; licence issuer; and any third-party contributors. For excluded technology resources, a non-Chinese mirror or company registration does not cure China-origin or China-control. For media/data, China origin is allowed and is assessed under the media rights, privacy and provenance gates.

### China-origin media/data rule — explicit separation from technology sourcing

- **ALLOW as data:** real photographs, real videos, raw sensor recordings and real-world datasets originating in, captured in, created in, published by or hosted in China may enter D0 discovery and D0.5 metadata intake. They may enter D1-M/D1-S quarantine where the exact access route and applicable law/terms permit copying and retention.
- **ALLOW conditionally for downstream work:** annotation, testing and validation may proceed only within the rights and privacy scope established for that asset. Commercial AI training requires an explicit PASS for commercial use **and** AI/ML training on the exact files, including derivative-model/product use where relevant.
- **DO NOT REJECT solely because of China:** country of capture, Chinese-language metadata, Chinese university/research institution, Chinese publisher, or China-based hosting is not by itself a reason to reject a media dataset.
- **TECHNOLOGY EXCLUSION REMAINS:** do not procure, integrate, deploy or depend on China-origin/China-controlled AI models or weights, cloud/compute infrastructure, hardware, sensors, robots or other technology resources for PUI89 products and core systems. A dataset containing recorded outputs from such equipment may be assessed as a data asset only; this does not approve the equipment or its technology for PUI89 use.
- **Evidence:** record origin, creator, publisher, rights holder, controlling entity, capture location, hosting location, file-level licence, collection equipment if known, privacy status and immutable release/version. Unknown fields remain UNKNOWN/HOLD; do not infer a technology ban from a media source's nationality.

## 3. Expanded intake permissions — maximise lawful intake without weakening training rights

Use a tiered intake model so that a missing training licence does not prevent discovery or metadata collection:

- **D0 — Discover (always open):** record public source URL, title, publisher, creator if known, country, media type, candidate products/topics and evidence links. Do not copy media.
- **D0.5 — Metadata intake (allowed immediately):** capture public catalogue metadata, licence statements, file inventory, declared size, DOI, release/version, contact/permission route and preliminary risk. Metadata intake is not a media download and must not copy protected thumbnails or files.
- **D1-M — Media quarantine (conditional):** download a small sample or full dataset only when the exact access route and applicable law/terms permit making and retaining that copy. A public download button, search result, research paper, repository presence or “open access” label alone is not proof of copying or AI-training rights. Store separately with restricted access; no annotation, model input, benchmarking or redistribution.
- **D1-L — Link-only hold:** when download/copy rights are uncertain, retain URL and minimal factual metadata only. Continue rights clarification; do not abandon the lead.
- **D1-S — Selective sample:** where the source licence clearly permits copying and commercial reuse but file-level rights, privacy or provenance still need checking, acquire only the smallest permitted representative sample into quarantine. Do not use it to train, validate, benchmark or create annotations.
- **D2 — Rights & origin gate:** verify the exact asset-level rights, commercial AI/ML training and evaluation permission, derivative-model/product use, attribution and ownership/control.
- **D3 — Privacy, ethics & safety gate:** verify lawful basis/consent where required, sensitive data and minimisation.
- **D4 — Real-media integrity & quality gate:** verify capture authenticity, file hashes, sensor provenance, duplicates and task relevance.
- **D5 — Annotation gate:** only D2–D4 PASS items may be annotated for model development.
- **D6 — Split & experiment approval:** group by source/site/session/subject/route/time and freeze leakage-resistant splits.
- **D7 — Train / evaluate:** only the exact approved manifest, model and purpose may be used.
- **D8 — Product / publication release:** separately approve model deployment, external examples, figures and source-media redistribution.

**Important:** D0 and D0.5 are always allowed for lawful public metadata. D1-M and D1-S require a lawful basis to copy and retain the exact files. D1-L is the default when uncertain. None of D0–D1 grants training permission.

### Intake decision sub-states

Use these explicit operational sub-states in the queue:
- `DISCOVERED` — lead found; metadata incomplete.
- `METADATA-INTAKE` — public metadata and source links recorded; no media copied.
- `QUARANTINE-ELIGIBLE` — lawful copying/retention appears permitted; awaiting file-level checks.
- `QUARANTINED` — files actually copied lawfully and isolated; record exact file hashes and storage manifest.
- `HOLD-LINK-ONLY` — media copying is not yet justified; metadata/link only.
- `PASS-INTAKE` — rights/origin/privacy checks passed for the defined intake scope.
- `APPROVED-FOR-ANNOTATION`, `APPROVED-FOR-TRAINING`, `TRAINED`, `TESTED`, `VALIDATED`, `REJECTED`.

A queue row must never use “download authorized” or “training authorized” as an affirmative value unless an identified reviewer has recorded the evidence and scope. The default is NO / PENDING.

## 3. What may enter quarantine vs. what may train

| Stage | Permitted action | Conditions |
|---|---|---|
| D0 — Discover | Record a lead, source URL and preliminary metadata. | No use of the media. |
| D1 — Intake / Quarantine | Download or copy only if access and applicable terms permit; otherwise record metadata/link only. | Isolated storage, no annotation for training, no model use, no redistribution. Mark rights/origin pending. |
| D2 — Rights & origin gate | Verify exact asset/dataset licence, commercial use, ML/AI training, adaptation, attribution, share-alike, redistribution and ownership/control. | Rights reviewer records PASS / CONDITIONAL / HOLD / REJECT and evidence. |
| D3 — Privacy, ethics & safety gate | Review identifiable people, faces, plates, homes, location trails, voice, minors, sensitive sites, consent/legal basis and retention. | Redact/minimise where lawful; reject if no adequate basis or permission. |
| D4 — Integrity & quality gate | Verify real-world status, file integrity, hashes, metadata, duplicates, corruption, relevance, label reliability and sensor provenance. | No synthetic substitution; retain exclusions and uncertainty. |
| D5 — Annotation gate | Create/version label guide, annotator instructions and quality-control plan. | Only D2–D4 PASS assets; independent review/adjudication as appropriate. |
| D6 — Split & experiment approval | Group related media; freeze train/validation/test manifests and experiment plan. | No leakage; test set sealed; compute and intended model use approved. |
| D7 — Train / evaluate | Train or evaluate only the approved dataset version for the approved purpose. | Record exact hashes, licence evidence, model/weights revision, environment, metrics and failures. |
| D8 — Product / publication release | Use model, examples, figures or media externally only within granted rights. | Separate approval for model deployment, redistribution, publication figures and source-media release. |

**Fast-track:** A candidate with a clear permissive licence and complete provenance may be processed through D2–D6 in parallel by separate reviewers. The gates remain mandatory; speed comes from parallel review, not from waiving checks. D0.5 metadata intake can proceed while rights, origin, privacy and technical reviewers work in parallel. A candidate can remain in D1-L while clarification is pending without blocking discovery of other candidates.

## 4. Rights decision rules

### PASS — eligible to proceed

Use only when the exact dataset and its constituent assets have a traceable licence/permission that allows the intended commercial use and the intended AI/ML training or evaluation, with all conditions operationally satisfiable. Examples that may qualify after asset-level verification include:

- CC0 / public-domain works, subject to privacy, personality, trademark and source restrictions.
- CC BY 4.0 or equivalent permissive terms, with attribution and notices recorded, provided the source's rights and AI-training interpretation are confirmed for the use.
- Written permission from the actual rights holder explicitly covering commercial AI/ML training, evaluation, fine-tuning and the intended deployment/derivative use.
- Government or institutional open data where the exact legal terms grant the intended commercial and machine-learning use.

A licence label alone is not sufficient. Confirm the licence applies to the actual files, not only the code, website, annotations or wrapper repository.

### CONDITIONAL — usable only after listed conditions

- CC BY-SA / ODbL: commercial use may be allowed, but share-alike, database rights and obligations for models/derivatives require written legal review and a documented compliance plan before training.
- Custom or click-through licence: inspect the complete current agreement, field-of-use, user/entity eligibility, geographic limits, derivative model clauses, redistribution and termination provisions.
- Collections and aggregators: review every constituent dataset and asset; the collection's top-level licence does not override item licences.
- Publicly funded or government data outside clearly permissive public-domain regimes: verify the exact jurisdictional licence and any third-party rights.
- Identifiable people, vehicles, homes or private property: require a documented lawful basis, consent/permission where required, privacy review and minimisation/anonymisation plan.

### HOLD — do not train

- Licence absent, unclear, conflicting, incomplete or only described by a third-party index.
- Terms say research use but do not clearly permit commercial use.
- AI-training rights or downstream model use are uncertain.
- Ownership/control, original source or China screening is incomplete.
- Privacy/consent or collection method is unresolved.
- Real-world capture cannot be distinguished from synthetic/simulated content.

HOLD assets may remain in quarantine only if the access and storage themselves are lawful and permitted. Otherwise retain only the source URL and minimal metadata.

### REJECT — do not acquire for training

- Non-commercial / academic-only / personal-only restrictions.
- Explicit prohibition on commercial AI/ML training or required use.
- China-origin or China-controlled source.
- Unlawful, confidential, sensitive or unauthorised media.
- Synthetic or simulated media when the target is real-world evidence.
- Rights holder denies permission or unresolved conflict makes use impermissible.

## 5. Real-world media definition and quality requirements

Eligible evidence includes original photographs, original video, dashcam/rider-view recordings, real CCTV/security recordings with proper authority, real RGB/depth/thermal/LiDAR/radar recordings, real drone/aerial/satellite captures, real robot-mounted recordings, real orchard/road/indoor/outdoor recordings and real manufacturer or institutional field recordings.

For every asset or coherent dataset release, record:

- Unique asset/dataset ID, exact source URL, original publisher and creator.
- Capture date/time if known; access/download date; source version/release and geographic region at a privacy-safe level.
- File name, format, dimensions/resolution, duration/frame rate, sensor and camera model if known, calibration/time-sync metadata if available.
- Cryptographic file hash (SHA-256 preferred), byte size, integrity result and duplicate/near-duplicate group.
- Original licence text and URL, permission evidence, attribution, restrictions, permitted purposes and reviewer/date.
- Origin/control checks, privacy/ethics decision, real-vs-synthetic classification and quality score.
- Labels, annotation guide version, annotator/reviewer, disagreement and adjudication record.
- Dataset split/group ID, approved use, model run IDs and any deletion/withdrawal obligations.

Do not infer missing capture dates, camera models, geographic origin, consent or licence. Mark unknown explicitly.

## 6. Six-product intake priorities

| Product | Priority real-world media to acquire | Minimum domain diversity |
|---|---|---|
| Coconut Harvest AI | Coconut bunch and whole-tree photographs/videos; ground-based boom viewpoint; maturity and cutting-context imagery; real orchard RGB/depth/stereo/3D captures where available. | Multiple countries and growing regions; orchard/site, tree, season, cultivar if known, maturity classes, height/distance, camera, lighting, weather, occlusion. |
| PUI89 Sentinel | Real robot-mounted and operator-view footage of permitted inspection environments; real terrain, obstacles, stairs, ramps, gravel, mud, vegetation, recovery and sensor-fault scenarios. | Multiple sites, surfaces, weather, camera heights, lighting and robot/sensor configurations. No narcotics, X-ray or excluded forensic scope. |
| AI HOME | Real indoor RGB/depth/thermal recordings of rooms, furniture, obstacles, doorways, floors, lighting changes and safe human-aware navigation. | Homes/building types, room layouts, floor materials, day/night, camera positions and privacy-reviewed occupancy conditions. |
| AI NOMAD | Real suitcase-height/wheel-height outdoor recordings of pavements, curbs, ramps, steps, crossings, crowds, luggage handling and adverse weather. | Cities/countries, pavement materials, slopes, lighting, weather, crowd density and camera viewpoints. |
| PUI89 AI Global SUV | Real road video and sensor recordings: multi-camera, dashcam, road users, road surface, standing water/flood boundaries, weather, low visibility, night, debris and vehicle-health signals where authorised. | Countries, road classes, routes, sessions, seasons, traffic regimes, weather and sensor modalities. AI remains advisory-only. |
| PUI89 AI Step-Through Scooter | Real rider-view/motorcycle/scooter camera footage, road hazards, potholes, lane filtering where lawful, rain, night, road surface, intersections and authorised vehicle-condition signals. | Countries, road types, rider/camera mount, helmets, vehicle types, traffic, weather and lighting. Car-only data is not a substitute. |

## 7. Global discovery catalogue — leads, not approvals

The following are additional worldwide discovery leads. Their inclusion is **not** a PASS decision. Verify original publisher terms, exact asset rights, source origin/control, commercial AI-training permission and real-world status before D1/D2.

### Agriculture / coconut / field robotics

- AI in Agriculture dataset catalogue: https://aiinagriculture.org/datasets/ — useful discovery index; verify each original dataset page and item-level terms.
- DeepWeeds (Australia): https://github.com/AlexOlsen/DeepWeeds — catalogue reports CC BY 4.0; verify repository/data files and creator rights.
- TomatoMAP (Germany): https://github.com/plant-ai-biophysics-lab/TomatoMap — catalogue reports CC BY 4.0; verify release and exact media.
- AppleGrowthVision (Germany): search original publisher/source through the AI in Agriculture catalogue; reported CC BY 4.0, but original download terms must be checked.
- WE3DS (Austria): RGB-D field/weed imagery; catalogue reports CC BY 4.0; verify original publisher and all files.
- Weed-AI collection (Australia/global): https://weed-ai.sydney.edu.au/ — collection-level discovery only; inspect each constituent dataset.
- BonnBeetClouds3D (Germany): real UAV-derived point-cloud lead; catalogue reports CC0; verify source, data capture and commercial suitability.
- Global Wheat Head Dataset 2021: multi-country real field imagery lead, but commercial status is reported inconsistently; HOLD until original rights holder confirms commercial AI training.
- PhenoBench: real UAV imagery lead; conflicting licence information has been reported; HOLD until resolved by the rights holder.
- AgML / iNatAg / Fields of the World / CropHarvest: collections only; item-level licences differ. Do not accept collection metadata as blanket permission.
- Direct acquisition: agricultural universities, research stations, extension services, orchard operators and equipment manufacturers worldwide. Obtain written permission for commercial AI training and record the orchard/site consent and privacy terms.

### Road / automotive / mobility

- NVIDIA PhysicalAI-Autonomous-Vehicles: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles — large real multi-sensor driving dataset; dataset card describes 1,700 hours, 25 countries and a specific AV-use licence agreement allowing commercial/non-commercial AV use subject to terms. **CONDITIONAL/HOLD** until current agreement, entity eligibility, model derivative rights, origin/control and exact download permissions are reviewed and accepted. It is not a blanket right to redistribute raw data.
- Waymo Open Dataset: https://waymo.com/open/ — valuable real driving benchmark, but current published terms are non-commercial and prohibit commercial/production use of the dataset and derived models. **REJECT for PUI89 commercial training** unless a separate commercial licence is obtained in writing.
- Oxford RobotCar: https://robotcar-dataset.robots.ox.ac.uk/ — real urban driving data lead; Purdue's catalogue lists CC BY-NC-SA 4.0. **REJECT for commercial training** unless rights holder grants a separate commercial licence.
- Manufacturer direct programmes: approach vehicle, tyre, sensor and road-infrastructure manufacturers for real test-track/road media under explicit commercial AI-training permissions; no brand or distributor is pre-approved.
- Government transport agencies and open road authorities worldwide: search only datasets with explicit commercial reuse and ML training permission; verify personal data, plates, faces, maps and third-party content.

### Robotics / indoor / outdoor / embodied perception

- Kinetic Blocks open robotics dataset index: https://kineticblocks.com/open-data — discovery index of robot and first-person video; inspect the original publisher's terms for every dataset. It is not itself a blanket licence.
- Purdue Anvil AI datasets / OSDF announcement: https://www.rcac.purdue.edu/news/7955 — lists COCO, LVIS, Visual Genome and robot-related datasets with differing licences. The announcement says Oxford RobotCar and GR00T Teleop Sim are non-commercial; SmartSpaces is synthetic and excluded from real-media intake. For COCO/LVIS/Visual Genome, inspect source image-level rights and provenance, not just the index label.
- Direct university robotics labs and robot manufacturers: seek real RGB/RGB-D/thermal/LiDAR recordings from manipulation, navigation, quadruped inspection and assistive robot trials, with explicit commercial training permission and non-China provenance.

### General image/video discovery and institutional sources

- Wikimedia Commons: https://commons.wikimedia.org/ — asset-by-asset rights and creator checks; only qualifying commercial licences.
- Openverse: https://openverse.org/ — discovery only; follow every result to the original source.
- GBIF: https://www.gbif.org/ — biodiversity media; item-level media rights and sensitive-location review.
- iNaturalist: https://www.inaturalist.org/ — observation-level rights, privacy and contributor terms; collection cards do not override photo licences.
- US government agencies, NASA, NOAA, USGS, USDA and other national public-data agencies: evaluate each specific dataset and third-party contribution; government hosting alone does not prove public-domain status.
- European and national research infrastructures, universities, public broadcasters and open data portals: inspect exact data licences and third-party rights; no country or institution is pre-approved.
- First-party manufacturer media: request original real test footage and permission directly from the rights holder; marketing image permission is not necessarily AI-training permission.

### Known unsuitable examples

- Waymo Open Dataset under its non-commercial agreement: not for PUI89 commercial training.
- Oxford RobotCar under CC BY-NC-SA terms: not for PUI89 commercial training unless separately relicensed.
- Any dataset carrying CC BY-NC, CC BY-NC-SA, academic-only or research-only terms: reject for commercial training.
- Synthetic PhysicalAI-SmartSpaces, Isaac Sim output, generated imagery, simulation renders and AI-generated video: exclude from the real-world media intake register; they may be separately catalogued as simulation assets, never counted as real media.
- Any source with unresolved China origin/control: reject or hold outside the approved intake pool; do not route around the rule through a mirror.

## 8. Train eligibility checklist — all mandatory

A dataset version may be marked **APPROVED FOR TRAINING** only if every item is PASS:

- [ ] Original source, creator, publisher and data custodian identified.
- [ ] Beneficial ownership/control and source origin checked; no China-origin or China-controlled source.
- [ ] Exact licence/permission for the actual media files archived.
- [ ] Commercial AI/ML training and evaluation rights confirmed for the intended use.
- [ ] Derivative model/weights, fine-tuning and product deployment rights checked.
- [ ] Attribution, share-alike, notice, retention, deletion and audit obligations implementable.
- [ ] Privacy, consent/legal basis, ethics, personal-data and sensitive-location review passed.
- [ ] Media verified as real-world capture, not synthetic/simulated/AI-generated.
- [ ] File integrity, hashes, provenance and metadata recorded.
- [ ] Product/task relevance and label feasibility reviewed.
- [ ] Duplicate/leakage groups established; train/validation/test split plan approved.
- [ ] Data security, access control and retention/deletion plan established.
- [ ] Dataset version, intended model, experiment protocol and accountable reviewer recorded.

**One failed mandatory item means HOLD or REJECT, never APPROVED FOR TRAINING.** A model trained on a mixed dataset inherits the strictest applicable data restrictions unless each subset and resulting model rights are demonstrably separable.

## 9. Data states and reporting vocabulary

Use these exact states:

- **DISCOVERED:** source lead identified; no media rights decision.
- **QUARANTINED:** lawfully accessed candidate isolated; not usable for training.
- **HOLD:** a named requirement remains unresolved.
- **PASS — INTAKE:** rights/origin/privacy gate passed; may be curated under approved scope.
- **PASS — ANNOTATION:** permitted to label for the approved task.
- **APPROVED FOR TRAINING:** every mandatory checklist item passed and split/protocol approved.
- **TRAINED:** a reproducible run completed on the exact approved manifest.
- **TESTED:** a specified evaluation completed; report metrics and failures.
- **VALIDATED:** acceptance criteria met on an untouched, appropriate test/field dataset and independently reviewed.
- **REJECTED:** cannot be used for the intended PUI89 purpose.

Never count DISCOVERED, QUARANTINED or HOLD as training-ready. Report asset counts by state and by product; do not merge counts across products unless deduplicated and rights allow cross-product use.

## 10. No-cost operating rules

- Use public direct downloads and free institutional access only where terms permit.
- No paid subscriptions, paid APIs, cloud GPU, hosted training, commercial download fees or purchases under this acquisition mission.
- No Kaggle.
- Do not trigger unapproved GitHub Actions or metered workflows.
- Do not download multi-terabyte collections by default. First inspect file manifests, licences, sizes, representative samples and product relevance; then intake the smallest useful real-world subset.
- Prefer resumable, checksum-verified, rate-limited downloads and local/offline curation. Keep raw source data separate from derived/annotated copies.
- No bulk scraping of sites or indiscriminate crawling. Use official download tools/APIs only within published terms.
- Preserve source media immutably; annotation, redaction and transforms create linked derived records with their own hashes.

## 11. Immediate execution order

The global intake queue includes orchard, agricultural RGB-D, field-robotics, fruit-visibility, real-world manipulation and multi-country road-sensor leads, including China-origin real media/data candidates. It also records explicit non-commercial exclusions. See [PUI89_GLOBAL_INTAKE_QUEUE_2026-12-11.csv](../datasets/intake-manifests/PUI89_GLOBAL_INTAKE_QUEUE_2026-12-11.csv). The queue is a discovery/triage register, not proof that files were downloaded or rights cleared. Duplicate source records are consolidated under one canonical candidate ID, with legacy IDs retained as aliases in the notes.

### Intake priority and batch strategy

1. **First wave — low-friction small datasets:** prioritise candidate datasets with an original-source licence statement, a manageable file manifest and real field captures. Verify a small representative sample before any bulk transfer.
2. **Second wave — large multi-sensor datasets:** inspect file inventory, sizes, release pinning and terms first. Download only a small sequence/run where permitted; never fetch 100+ GB blindly.
3. **Third wave — rights clarification:** keep promising sources in D1-L while seeking original rights-holder clarification. Continue other intake work in parallel.
4. **Product-domain gap fill:** actively search each of the six products separately; do not let generic robotics or road data substitute for coconut bunch maturity, scooter-specific rider views, suitcase-height mobility, indoor common-area navigation or SUV-specific vehicle sensors.
5. **Shared AI Core transfer:** cross-product reuse is allowed only when the exact licence permits it and the data is genuinely relevant. Mark transfer-learning data separately from product-domain ground truth.

### Minimum metadata to start intake

A lead may be entered with only: source URL, title, original publisher/creator (or UNKNOWN), country (or UNKNOWN), media type, candidate product/topic, visible licence statement (or UNKNOWN), preliminary state and next verification action. Missing fields are UNKNOWN, not a reason to discard the lead. Add source/version/hash/rights evidence as the candidate advances.


The live candidate queue is maintained at [`datasets/intake-manifests/PUI89_GLOBAL_INTAKE_QUEUE_2026-12-11.csv`](../datasets/intake-manifests/PUI89_GLOBAL_INTAKE_QUEUE_2026-12-11.csv). It records source-specific evidence, product/topic mapping, decision, permitted next action, and separate download/training authorizations. The initial queue deliberately distinguishes candidates with promising licences from candidates whose underlying media rights remain unresolved.

**Intake rule:** a source may enter D0 immediately. D1 metadata intake is allowed immediately. Binary media may enter isolated quarantine only when the exact access route and storage are lawful and permitted; a clear dataset-level licence is not enough if constituent assets or source provenance remain unresolved. Quarantine is not annotation, training, evaluation, or product use.

**Training rule:** no dataset in the initial queue is yet marked APPROVED FOR TRAINING. A candidate marked CONDITIONAL or HOLD cannot train. Only an item-level PASS through rights/origin, privacy, real-world integrity, quality, annotation, split, and experiment gates may be promoted. The Founder’s general instruction to accelerate research does not replace the asset-specific rights evidence or the recorded approval.


1. Build a global source register with country, ownership/control, original creator, media type, exact licence and preliminary state.
2. Prioritise candidates with clear commercial training rights and real-world imagery; start with small sample batches and verify before bulk intake.
3. Search and contact direct first-party data owners for coconut orchards, robot field trials, indoor environments, suitcase-height mobility, road vehicles and scooters.
4. Run rights/origin/privacy checks in parallel with file integrity and technical quality checks.
5. Move only fully approved subsets to annotation and then to frozen train/validation/test manifests.
6. Report actual acquired asset counts and states; never claim downloads, training or validation that have not occurred.

## 12. Evidence and source notes

Additional source-specific checks used for the 11 December intake queue:
- WE3DS original Zenodo record: https://zenodo.org/records/7457983
- CropDriveSD dataset card: https://huggingface.co/datasets/Sainath001/CropDriveSD
- GrandTour official dataset page: https://grandtour.leggedrobotics.com/
- Weed-AI official collection and contributor rights: https://weed-ai.sydney.edu.au/
- AppleGrowthVision original project page: https://fraunhofer-hhi.github.io/AppleGrowthVision/
- TomatoMAP original repository: https://github.com/0YJ/TomatoMAP
- A2D2 official dataset and licence: https://a2d2-dataset.github.io/
- CROWD dataset release: https://crowd-dataset.github.io/
- Kled dashcam collection (commercial licence advertised; no-cost access not established): https://www.kled.ai/datasets/upload-your-dashcam
- Tender Coconut Dataset (Mendeley Data, CC BY 4.0 claim): https://data.mendeley.com/datasets/7gsnxrrfkr/1
- Coconut Tree Crown (Mendeley Data, CC BY 4.0 claim): https://data.mendeley.com/datasets/w4t73tvrf8/1
- Oil Palm Fruits Dataset (Scientific Data; follow article to original data repository and verify dataset-level terms): https://www.nature.com/articles/s41597-025-05227-x
- Baby Broccoli RGB-Depth dataset (Mendeley Data; article reports CC BY 4.0): https://data.mendeley.com/datasets/px5p6zdk6k/3

The following pages were used as discovery references and must not replace original licence verification:

- AI in Agriculture dataset catalogue: https://aiinagriculture.org/datasets/
- AI in Agriculture licensing guide: https://aiinagriculture.org/datasets/licences/
- NVIDIA PhysicalAI-Autonomous-Vehicles dataset card: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles
- Waymo Open Dataset description: https://waymo.com/open/about/
- Waymo current terms: https://waymo.com/intl/es/open/terms/
- Purdue RCAC Anvil AI datasets announcement (3 December 2026): https://www.rcac.purdue.edu/news/7955
- Kinetic Blocks robotics dataset index: https://kineticblocks.com/open-data

**Current execution status:** Policy v3.0 is implemented on the Draft PR branch for review. This change does not claim any dataset has been downloaded, rights-cleared, annotated, approved for training, trained, tested or validated. Populate those states only from asset-level evidence and reproducible records.


## 12. China-origin media intake implementation (v3.0)

The prior blanket exclusion of China-origin media is superseded. Apply the explicit separation between **media/data** and **technology resources** in Section 2. The queue may include Chinese universities, public data banks, research laboratories, dataset publishers and China-based repositories. This is a data-source permission only and does not relax PUI89's technology sourcing exclusions.

For any China-origin media candidate:
1. Record the exact data release and whether files are original captures, processed copies, augmented derivatives or annotations.
2. Check the rights holder's exact licence and whether commercial AI/ML training is expressly permitted. A CC BY 4.0 label is promising but still requires verification that the licence covers the actual media files and contributors.
3. Preserve source attribution and any share-alike obligations. Keep non-commercial subsets separate and excluded from commercial model training.
4. Record camera/robot/sensor provenance for understanding the dataset, but do not procure or integrate excluded China-origin equipment into PUI89 systems.
5. Permit lawful small-sample quarantine where terms permit; keep training authorization set to NO until every required gate passes.

## 13. Queue hygiene and candidate identity

- One canonical row per exact dataset release/version and source URL.
- When duplicates are found, preserve old candidate IDs as aliases in the canonical row's blocking-checks/notes field; do not silently discard history.
- Different versions, licence subsets or access terms require separate rows (for example RH20T-C and RH20T-NC must never be combined).
- Dataset mirrors and repackaged derivatives must be recorded separately only when they have distinct files, provenance or licence scope.
- Counts must report both unique dataset releases and legacy aliases; never inflate candidate counts by duplicate rows.


## 14. v3.1 — faster global intake operating rules

### 14.1 Parallel source triage
- Run source discovery in parallel across all six products and all 12 research topics; do not finish one product before starting another.
- Maintain one canonical dataset-release record, then create asset/file-level sub-manifests only when files are actually accessible.
- For each candidate, capture source URL, immutable release/version, capture geography, original creator, rights holder, licence text/version, file inventory, modalities, size, access requirements and intended PUI89 topics in one pass.
- A missing field is UNKNOWN and routes only the affected gate to HOLD; it must not block metadata intake or unrelated candidates.
- Keep the global discovery queue open. Do not wait for one candidate's permission clarification before searching or triaging others.

### 14.2 Distinguish four separate permissions
1. **View/list:** permission to view public metadata or preview content.
2. **Copy/retain:** permission to download, cache, mirror or retain the actual media.
3. **Annotate/transform:** permission to label, crop, normalize, derive, or create training/evaluation subsets.
4. **Commercial AI/ML train and deploy:** permission to train, fine-tune, evaluate, and use resulting models in commercial PUI89 products.
A permission at one level never implies the next. A public download link or free account does not itself establish copying or AI-training rights.

### 14.3 Zero-cost acquisition rule
- Prioritise direct public downloads with no fee, no subscription, no paid API, no cloud compute and no paid GPU.
- Account registration or acceptance of a dataset agreement may be considered only after its terms are reviewed and it requires no payment or prohibited service.
- Any paid sample, quote, subscription, bespoke collection, or commercial data licence is HOLD/REJECT for the current zero-cost programme; do not purchase or initiate paid contact.
- Where the source offers a free preview but charges for full data, record the preview as metadata-only unless its terms expressly permit retaining and using the preview.
- Large datasets (for example multi-terabyte or petabyte-scale releases) must not be bulk-downloaded. First inspect file lists, sizes, subsets and access terms; choose the smallest useful permitted sample.

### 14.4 Sample-first and storage controls
- Prefer a small, representative, rights-cleared sample spanning scenes, sensors, lighting, weather and labels rather than downloading a whole corpus.
- Record expected bytes before download; hash every acquired file (SHA-256); preserve original path/name and source revision; never overwrite originals.
- Quarantine is read-only for source files. Derived files go to a separate working area with parent hashes and transformation records.
- A sample is not training-approved merely because it passed download checks. Keep training_authorized=NO until all required gates and the exact purpose-specific manifest pass.
- No cloud upload, paid storage, external API or automated workflow is implied by this policy.

### 14.5 Six-product routing and transfer labels
- Coconut Harvest AI: coconut/bunch maturity, fruit detection, occlusion, canopy geometry, orchard RGB-D, depth, localization and safe reach. Non-coconut fruit datasets are **transfer-only**, never coconut maturity ground truth.
- PUI89 Sentinel: quadruped terrain, obstacle, slip/recovery, RGB-D, event camera, LiDAR, IMU and proprioception. Different robot embodiments are transfer/evaluation data, not proof of Sentinel hardware performance.
- AI HOME: indoor navigation, common-area perception, object interaction and RGB-D. Exclude private or intimate spaces and unconsented identifiable people.
- AI NOMAD: mobile navigation, pedestrian/crowd awareness, obstacle avoidance, low-light and indoor/outdoor transitions. Do not infer personal identity or track people.
- PUI89 AI Global SUV: road scenes, vehicles, pedestrians, weather, lanes, sensor fusion and localization. Respect dataset-specific AV-only limitations and road-user privacy.
- PUI89 AI Step-Through Scooter: road hazards, two-wheeler scenes, rider/helmet visibility, wet roads, potholes, traffic and low-speed manoeuvres. Car datasets are transfer data only; do not represent them as scooter-specific ground truth.
- Shared AI Core: reusable perception/localization primitives with per-product evaluation splits and no leakage across train/validation/test.
- Every dataset record must list which of the six products and which of the 12 research topics it can support. Cross-product transfer must be labelled explicitly.

### 14.6 Release and model safeguards
- Pin licence, terms, dataset revision and file hashes at approval time. Re-check terms if the dataset is updated or its host changes access conditions.
- Keep incompatible licence subsets separate (for example commercial and non-commercial partitions); never merge their media or derived annotations into one training manifest.
- Share-alike, attribution, database rights, publicity/privacy, biometric, audio and location-data obligations require explicit review before annotation or training.
- Test and validation sets require the same rights and privacy clearance as training sets. "Evaluation only" is not a licence bypass.
- Report counts separately: discovered leads, metadata verified, copy-authorized, quarantined files, rights-cleared, annotation-approved, training-approved, trained, tested and validated.
- Never report a source as "acquired" unless actual files exist and their hashes, sizes and provenance have been recorded.

### 14.7 v3.1 source additions
New source leads added in the accompanying queue:
- CitrusFarm (UC Riverside): real agricultural robot sequences with stereo RGB, depth, NIR, thermal, LiDAR, IMU and RTK-GPS; CC BY-SA 4.0 reported; large 1.3 TB corpus, so sample-first and share-alike review.
- CEAR: quadruped real-world event/RGB-D/IMU/LiDAR/joint data across 31 environments; exact dataset licence remains unverified, so HOLD.
- TAIL: real wheeled and quadruped robot terrain sequences with LiDAR, stereo, ground-facing RGB-D, IMU and RTK-GPS; exact dataset licence remains unverified, so HOLD.
- NVIDIA PhysicalAI Autonomous Vehicles: real fleet data from 25 countries, 1,700 hours, multi-camera/LiDAR/radar; gated NVIDIA dataset agreement states commercial AV use is allowed within its terms; conditional pending legal scope, free access confirmation and exact version/file review.
- Kled Consumer Dashcam: 1.2M+ real dashcam clips from 100+ countries, including two-wheeler traffic, with a stated commercial training licence; HOLD until a zero-cost, no-subscription, no-purchase access route is confirmed.

These are candidate leads only. No media acquisition or training is claimed by adding them to the queue.
