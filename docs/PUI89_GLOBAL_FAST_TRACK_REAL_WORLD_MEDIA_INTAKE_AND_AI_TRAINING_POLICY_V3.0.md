# PUI89 Global Fast-Track Real-World Media Intake & AI Training Policy v3.0

**Policy owner:** PUI89 Founder  
**Scope:** All six PUI89 products, all 12 research topics, and the Shared AI Core  
**Status:** Proposed controlled policy for Founder review; not effective as an approved production policy until Founder approval and repository merge.  
**Supersedes:** v2.0 when approved.  
**Operating objective:** Maximise lawful, zero-cost intake of real-world images, video and sensor recordings from worldwide non-China-origin/non-China-controlled sources, while preserving PUI89's commercial rights, privacy, provenance and IP position.

## 1. What v3.0 changes

v3.0 removes the unnecessary requirement to complete every rights review before a candidate can enter the intake workflow. It separates **discovery**, **lawful quarantine**, **non-ML technical preparation**, **rights clearance**, **annotation**, **training**, and **release**.

The rule is: **move candidates forward as far as the evidence and permissions allow; never cross a restricted gate by assumption.**

Free means no purchase, subscription, paid API, paid cloud, paid GPU or paid acquisition service. Free access does not mean unrestricted copyright, privacy, database, personality or AI-training rights. No Kaggle. No unapproved GitHub Actions. No bypassing paywalls, logins, access controls, technical protections, rate limits or site terms.

## 2. Three permission levels

### Level A — DISCOVERY & METADATA (default allowed)

May record public source URLs, publisher/creator identity, dataset descriptions, licence statements, technical specifications, contact routes and preliminary country/control evidence. Do not download media where access terms prohibit it. Do not copy search thumbnails or scrape social-media content.

### Level B — LAWFUL QUARANTINE & NON-ML INTAKE QA

A candidate may be downloaded/copied only when the access method, licence/site terms and applicable law permit that acquisition and storage. Store it in isolated quarantine, with no training pipeline access.

Permitted non-ML tasks, only where acquisition/storage and any inspection are permitted:
- file count, byte size, format, dimensions, duration, codec and basic readability;
- SHA-256 hashes, duplicate detection by hash, malware/security screening and archive integrity;
- capture/source metadata extraction without inferring missing facts;
- catalogue-level categorisation from publisher documentation and declared metadata;
- rights evidence collection and provenance review.

Not permitted before training clearance:
- model inference, embeddings, feature extraction, pretraining, fine-tuning, benchmarking or evaluation;
- ML-assisted filtering, ranking, pseudo-labelling or annotation;
- creating training labels, derivative training corpora or model-ready transformed datasets;
- sharing or redistributing quarantined media.

If a licence or site terms prohibit copying, downloading, caching or local storage, remain at Level A and retain only the URL and minimal lawful metadata. Quarantine is not a copyright exception.

### Level C — CLEARED DATASET WORK & AI USE

Only assets that pass the mandatory gates in Sections 4–7 may be annotated for model development, transformed for ML, included in train/validation/test sets, used for training/fine-tuning/evaluation, or used in product research. External publication, model release, raw-data redistribution and product deployment require separate purpose-specific clearance.

## 3. Global sourcing and mandatory exclusions

Search all countries and regions worldwide. No five-country limit and no preferred-country whitelist. Prioritise original rights holders, public institutions, universities, research stations, agricultural operators, road authorities, manufacturers, sensor makers and direct contributors.

PUI89's zero-China rule remains mandatory: exclude China-origin datasets/media and China-origin collection programmes, and sources/entities controlled by China-based entities, Chinese beneficial owners, parent entities or other China-controlled interests. Record separately:
- original creator and publisher;
- dataset owner, maintainer and rights licensor;
- beneficial ownership, parent and controlling interests;
- dataset/programme origin and capture country/region;
- hosting, mirror and reseller locations;
- camera/sensor/device provenance where relevant to the source restriction.

A non-China mirror, server, subsidiary or reseller does not cure an excluded origin/control. Do not infer that a source is China-controlled solely because it is hosted in China; verify the actual origin/control evidence. If material facts remain unknown, mark HOLD and do not promote it to cleared use.

Reject unlawful, confidential, unauthorised, privacy-invasive or access-control-circumventing acquisition. Synthetic, simulated, rendered, game-engine and AI-generated content must be recorded separately and never counted as real-world media.

## 4. Fast-track gates and independent decisions

Gates may be reviewed in parallel by separate workstreams. A later gate may not override an earlier failure. Each decision is per dataset release and, where licences vary, per asset.

| Gate | Required evidence | What may proceed while pending |
|---|---|---|
| G0 — Source discovery | URL, source identity, publisher, candidate relevance | Metadata-only discovery |
| G1 — Lawful access & quarantine | Access route and terms permit download/copy/storage | If unclear, metadata-only; no download |
| G2 — Rights & intended use | Exact licence/permission; commercial AI/ML training, evaluation, fine-tuning and intended derivative/deployment scope; obligations | Lawful quarantine and non-ML QA only |
| G3 — Origin, ownership & control | Creator, owner/licensor, beneficial control, programme origin, capture geography and non-China checks | HOLD; no ML use |
| G4 — Privacy, consent & ethics | People, faces, plates, voices, homes, minors, sensitive sites, consent/legal basis, retention and minimisation | Lawful non-ML QA only; restrict access |
| G5 — Real-world integrity & technical quality | Authentic capture evidence, hashes, metadata, sensor provenance, quality, duplicates, corruption and relevance | Non-ML QA; synthetic/simulated content separated |
| G6 — Annotation approval | Label guide, task scope, annotator instructions, quality control, permitted processing | Only G2–G5 PASS assets |
| G7 — Split & experiment approval | Leakage groups, frozen train/validation/test manifests, evaluation plan, model/purpose approval | Only cleared and annotated assets |
| G8 — Train/evaluate | Exact approved dataset version, purpose, model revision, compute and experiment record | Training only on approved manifest |
| G9 — External/product release | Deployment, publication, model distribution, examples, raw media release and obligations | Separate approval for each release purpose |

**Parallel processing is encouraged. Gate waivers are not.** A rights reviewer can work while a technical reviewer computes hashes on lawfully quarantined files. A technical PASS cannot imply a rights PASS.

## 5. Rights decisions — remove unnecessary blanket rejection

### PASS
The exact files/release have a traceable legal basis that supports the specific intended commercial use and the intended AI/ML processing, with obligations understood and operationally satisfiable. Record the legal instrument, version/date, applicable files, attribution/notices, restrictions and reviewer.

Potentially eligible routes include:
- public-domain/CC0 material, subject to privacy, personality, trademark, database and source-specific restrictions;
- permissive commercial licences such as CC BY 4.0, subject to documented analysis of the actual licence, rights holder, files, AI/ML processing and intended use;
- direct written permission from the actual rights holder, explicitly covering commercial AI/ML training, evaluation, fine-tuning and relevant derivative/deployment use;
- government/institutional open data with clear commercial reuse and ML processing terms.

A licence badge or catalogue statement alone is not enough. A licence on repository code does not automatically license the media files.

### CONDITIONAL — resolve specified obligations before training
Do not automatically reject:
- CC BY-SA / ODbL or other share-alike/database licences;
- custom/click-through agreements;
- institutional licences with field-of-use or entity eligibility terms;
- collections with mixed asset licences;
- licences that permit commercial reuse but are unclear about model training or derivatives.

For each, record the exact clause, asset scope, attribution, adaptation, share-alike/database obligations, model/derivative interpretation, distribution limits, termination and compliance plan. Obtain written rights-holder clarification or qualified legal review where needed. **No training until the condition is resolved and the asset is reclassified PASS.** Do not assume a trained model is automatically or never subject to share-alike; assess the actual licence and output.

### HOLD
Use when source identity, asset-level licence, AI/ML rights, commercial scope, ownership/control, China screening, privacy or authenticity is unclear or conflicting. Keep only what may lawfully be retained. Set an owner, missing evidence, next action and review date. Actively seek clarification or an alternative source.

### REJECT
Use when the terms expressly prohibit commercial use or required AI/ML use; source is China-origin/China-controlled under PUI89 policy; access/storage would be unlawful or prohibited; media is unauthorised/confidential; or the rights holder denies the required permission. Non-commercial-only datasets are rejected for commercial training unless separately relicensed in writing.

## 6. Privacy, authenticity and technical integrity

Privacy review must address identifiable people, faces, voices, vehicle plates, private homes, minors, location trails and sensitive facilities. Public availability does not establish consent or a lawful basis. Redaction, minimisation or exclusion must be documented; do not assume anonymisation resolves every legal issue.

Real-world evidence must have credible capture provenance. Keep simulation/synthetic media in a separate register. Do not mix it into real-world counts or represent it as field data.

For every dataset release and asset where practical, record:
- unique ID, original URL, publisher, creator, owner/licensor and release/version;
- access/download date, capture date if known, capture region at privacy-safe granularity;
- file path/name, format, dimensions, duration, frame rate, sensor/camera model if known;
- SHA-256, byte size, integrity result and duplicate group;
- exact licence/permission text and URL, applicable files, attribution and obligations;
- source origin, ownership/control evidence and reviewer;
- privacy/consent decision, authenticity decision, quality score and exclusions;
- annotation guide/version, annotator/reviewer, split/group ID and approved purposes;
- dataset manifest version, model/run IDs, retention/deletion/withdrawal obligations.

Unknown values must be marked UNKNOWN, never guessed.

## 7. Status vocabulary and promotion rules

Use exactly these states:
- DISCOVERED — source lead recorded; no media-use approval.
- METADATA-ONLY — source terms do not permit or have not yet established download/storage.
- QUARANTINED — lawfully acquired, isolated, rights and/or other gates pending.
- HOLD — specific evidence/action required; no ML use.
- CONDITIONAL — obligations identified; no ML use until resolved.
- PASS-INTAKE — lawful acquisition/storage and provenance recorded; not training approval.
- PASS-RIGHTS — G2 passed for a defined purpose.
- PASS-ORIGIN — G3 passed.
- PASS-PRIVACY — G4 passed.
- PASS-QUALITY — G5 passed.
- APPROVED-FOR-ANNOTATION — G2–G5 all PASS.
- APPROVED-FOR-TRAINING — G2–G7 all PASS and exact manifest/purpose approved.
- TRAINED / TESTED / VALIDATED — only after the corresponding experiment was actually executed and recorded.
- REJECTED — reason and evidence recorded.

Never label a dataset "ready to train" based on a source lead, repository licence, download, or partial gate.

## 8. Product coverage and shared core

Apply the same rights, origin, privacy and integrity gates to all six products and all 12 research topics. Search product-specific modalities; do not use a generic dataset count to imply coverage.

- Coconut Harvest AI: real coconut bunch/tree images and video, ground-based boom viewpoints, four maturity colour classes, orchard context, height/distance and 3D localisation.
- Sentinel: real quadruped inspection and terrain video, obstacles, balance/recovery, RGB/depth/LiDAR/IMU.
- AI HOME: real indoor RGB/depth/thermal, navigation and hazard contexts with privacy controls.
- AI NOMAD: suitcase/wheel-height POV of pavements, curbs, ramps, steps, crowds and wet conditions.
- AI Global SUV: real multi-country road video/sensors, road users, hazards, weather, water and vehicle-health signals where authorised; advisory-only.
- AI Step-Through Scooter: real scooter/motorcycle rider-view footage, potholes, traffic, rain, night, road surfaces and authorised vehicle-condition signals.

Shared AI Core is common infrastructure, not a seventh product. A dataset can serve multiple products only where the licence and purpose explicitly permit each use; record each product/topic mapping.

## 9. Fast-track operating targets

- Discover globally and continuously; no arbitrary country cap.
- Run source, rights, origin, privacy and technical reviews in parallel where independent.
- Prioritise high-value, reusable real media and direct no-fee permissions.
- Maintain a queue of missing evidence and next actions for every HOLD/CONDITIONAL item.
- Seek replacement sources immediately when a candidate is REJECTED.
- Keep cost at zero: no paid subscription, paid API, paid cloud, paid GPU or purchase; no Kaggle.
- Do not use unapproved GitHub Actions, merge, deploy, or modify main without Founder approval.
- Report counts separately: discovered leads, metadata-only, quarantined files, lawfully intake-cleared files, rights-cleared files, annotation-approved files, training-approved files, and actually trained/tested/validated datasets.

## 10. Mandatory training approval checklist

A dataset version may be marked APPROVED-FOR-TRAINING only when all are documented PASS:
- [ ] Exact asset list and version identified; item-level licence coverage established.
- [ ] Commercial use and intended AI/ML training/evaluation/fine-tuning are permitted.
- [ ] Attribution, share-alike, database, derivative and distribution obligations resolved.
- [ ] Lawful access, download, storage and processing established.
- [ ] Creator, owner/licensor, origin, beneficial control and non-China status verified.
- [ ] Privacy, consent/legal basis, sensitive-data handling and retention approved.
- [ ] Real-world authenticity established; synthetic/simulation excluded from real-media claims.
- [ ] File integrity, hashes, duplicates, sensor metadata and quality checked.
- [ ] Annotation guide and quality controls approved.
- [ ] Leakage-resistant train/validation/test manifests frozen.
- [ ] Product/topic purpose, model, compute and experiment plan approved.
- [ ] Dataset manifest, reviewer, evidence links and approval date recorded.

One unresolved mandatory item means HOLD/CONDITIONAL, not APPROVED-FOR-TRAINING.

## 11. Governance and version control

This is a controlled policy proposal. Founder approval is required before it becomes the operative PUI89 policy. Until approval, v2.0 remains the prior documented proposal. This change does not grant rights to third-party data, approve any candidate dataset, claim any download, or authorise training. No merge to main, deployment or paid acquisition is authorised by this document.



## 12. Intake scale-up rules — maximise volume without lowering evidence standards

### 12.1 Expand the source funnel (not just dataset websites)
Run parallel discovery across these source classes for every product/topic:
1. Original dataset repositories and institutional data portals.
2. Data papers and supplementary repositories (follow the DOI to the actual binary files and licence).
3. Government/open-data portals, road authorities, transport agencies, meteorological and geospatial agencies.
4. Universities, research labs, field stations, botanical gardens, agricultural cooperatives and extension services.
5. Manufacturer/OEM and sensor-maker sample data, developer portals and technical demonstrations (verify third-party rights and commercial terms).
6. Direct contributor programmes: voluntary dashcam/rider/robot-camera/field-camera uploads with explicit commercial AI-training opt-in and documented contributor authority.
7. Public-domain and CC0 archives; commercial-permissive CC BY sources; direct no-fee rights-holder permissions.
8. Research consortia and cross-institutional repositories, screened by contributor, capture site and licence component.
9. Existing real-world video repositories only where the publisher permits access, copying and the proposed use; a public URL is not permission to scrape or download.
10. Local/Thailand field-partner opportunities as one region among all global sources, with written capture and participant permissions.

Do not restrict discovery to sources labelled “AI dataset”. Raw, unlabelled real-world media may be valuable if it is lawfully obtained, rights-cleared for commercial AI training, and can be annotated under an approved protocol. Keep raw unlabelled and labelled datasets as separate inventory classes.

### 12.2 Add a rights-first contributor route
Where a high-value domain is missing (especially coconut bunches, scooter rider-view, suitcase-height mobility and privacy-safe indoor common areas), invite rights holders/contributors to donate or provide a no-fee non-exclusive licence. The written instrument must identify the contributor, prove authority over the media, specify commercial AI/ML training, evaluation, fine-tuning, model/product use, territory, duration, withdrawal/retention handling, privacy consent, attribution and whether sublicensing to PUI89's processors is permitted. No implied consent and no upload-before-terms assumption.

### 12.3 Two-track acquisition queue
Maintain independent queues:
- **Track A — immediate lawful intake:** source terms and exact files permit download/storage; perform quarantine manifest and non-ML QA immediately.
- **Track B — permission/metadata queue:** keep URL and minimal metadata, seek clarification or written permission, and continue discovering alternatives in parallel.

Track B must never block Track A. A missing licence for one source must not stop intake from unrelated sources. Assign each HOLD item a named role-owner, exact missing evidence, next action, target review date and fallback source.

### 12.4 Increase usable coverage through controlled diversity
For each product/topic, deliberately cover geography, season, weather, day/night, camera viewpoint, device/sensor, operating context, demographic/privacy risk, rare events and failure cases. Track coverage by strata, not just total image count. Record whether media are original video, sampled frames, still images, depth, thermal, LiDAR or telemetry. Do not count extracted frames as independent capture events.

### 12.5 Q1 research evidence standard
A dataset is not Q1-ready merely because it is large or open. Each of the 12 candidate studies must have:
- a literature-backed research gap and clearly bounded contribution (no novelty claims before systematic review);
- primary-source rights and provenance evidence for every dataset component;
- a dataset card, data dictionary, capture protocol, label ontology and known limitations;
- a predeclared protocol, primary/secondary metrics, baseline selection and statistical analysis plan;
- leakage-resistant splits grouped by orchard/site, person/vehicle, route, session, device or recording date as appropriate;
- comparison against strong, relevant baselines and ablations that isolate the proposed contribution;
- external or cross-domain validation where data rights and feasibility permit;
- calibration/uncertainty, robustness and failure-case analysis where relevant to the claim;
- reproducible environment, fixed seeds where meaningful, model/data version hashes and experiment logs;
- ethical/privacy review, limitations, error analysis and transparent reporting of negative results.

Q1 status is a target, not a guarantee. Journal quartile must be checked against the applicable indexing database and year at submission. No fabricated sample size, result, citation, novelty, peer-review status or Q1 acceptance.

### 12.6 Data volume and quality reporting
Report at least: source leads; sources with primary terms checked; metadata-only leads; lawful quarantined datasets; number of original files; number of videos; total video hours; image count; unique capture sessions; geography/condition strata; rights-cleared files; annotation-ready files; training-approved files; and trained/tested/validated runs. Distinguish raw video duration from sampled frames. Never use inflated frame counts to imply independent data volume.

### 12.7 Product-specific minimum coverage map
- Coconut Harvest AI: tree-level and bunch-level views; four maturity colours; cultivar/variety only as metadata where justified; distance, height, occlusion, lighting, orchard background, bunch position, ground-based boom/camera viewpoints and expert ground truth. Do not let generic fruit datasets stand in for coconut bunch maturity labels.
- Sentinel: quadruped locomotion and inspection in indoor/outdoor terrain; stairs/ramps/rocks/grass/mud/water where safe; obstacle contact, slip, recovery, sensor dropouts and synchronized RGB/depth/LiDAR/IMU/proprioception.
- AI HOME: privacy-safe common-area indoor scenes; RGB/depth/thermal; furniture, doors, floors, obstacles, lighting, navigation and non-identifying human presence. Exclude private/sensitive rooms and unconsented identifiable residents.
- AI NOMAD: suitcase/wheel-height POV; pavement cracks, curbs, ramps, tactile paving, stairs/lifts, crowds, crossings, rain, night, wheel occlusion and route transitions.
- AI Global SUV: multi-country road scenes; camera/radar/LiDAR where authorised; road users, weather, glare, tunnels, water, hazards, vehicle-state signals and rare-event coverage. Advisory-only system boundary remains.
- AI Step-Through Scooter: helmet/handlebar/vehicle-mounted rider POV, motorcycles and scooters, road surface, potholes, lane boundaries, traffic, rain, night, intersections and vibration; do not treat car-only dashcam data as scooter ground truth.

### 12.8 Non-negotiable boundaries
No rights shortcut, scraping, paywall bypass, unapproved access, China-origin/China-controlled source, paid acquisition/cloud/GPU/API, Kaggle, unapproved GitHub Actions, or main-branch change/merge/deployment without Founder approval. These controls apply equally to donated and public data.


## 13. Separate simulation, restricted-purpose and research-only data tracks

### 13.1 Real-world and simulated data are separate evidence classes
Every asset must carry an immutable class: REAL_CAPTURE, SIMULATED_RENDER, SYNTHETIC_GENERATED, or UNKNOWN. Unknown is HOLD. Simulation/rendered frames must never be added to real image/video totals, used as real-world ground truth, or presented as field validation. Keep separate manifests, splits, metrics and dataset cards. Simulation may support task taxonomy, controlled stress tests, ablations and pretraining only where exact asset/dependency terms allow; claims of real-world generalisation require cleared real-world evaluation.

### 13.2 Custom-purpose and non-transferable licences
A page saying “commercial use” is not sufficient. Review the operative agreement for permitted purpose, required technology stack, internal-only wording, transferability, sublicensing, derivative-work restrictions, product embedding/distribution, confidentiality, retention/deletion, term/expiry, feedback/IP clauses and access conditions. If terms prevent PUI89 from using trained weights or outputs in its intended products, mark HOLD or REJECT for that intended use. Do not assume a licence to download data includes the right to train a model that is commercialised or shipped.

### 13.3 Research-only / non-commercial data
CC BY-NC, CC BY-NC-SA, “research only”, and similar restrictions are REJECT for PUI89 commercial training unless the actual rights holder grants a separate written commercial licence. A secondary catalogue's licence label never overrides the original publisher. Copyright-reserved pages, papers, videos and demonstrations are metadata/discovery only until written rights are obtained.

### 13.4 Simulation-to-reality evidence ladder
For each product/topic, label results separately: (1) SIMULATION-ONLY, (2) BENCHMARK-ONLY, (3) CLEARED-REAL-DATA EVALUATION, (4) CROSS-DOMAIN / FIELD VALIDATION. No result may be promoted to a higher level without the corresponding evidence, lawful data and documented protocol. Synthetic-to-real transfer must be measured, not assumed.

### 13.5 Zero-cost access condition
Registration or acceptance of a free licence may be considered only after legal/terms review; no paid membership, paid sample, subscription, paid API, paid cloud or paid compute. “Free download” does not imply training permission, and a gated dataset is not approved merely because registration is free.
