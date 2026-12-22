# PUI89 Q1 Research Readiness & Evidence Standard v1.0

**Owner:** PUI89 Founder  
**Scope:** Six products, twelve research workstreams (P01–P12), Shared AI Core  
**Status:** SPECIFIED — proposed for review; not evidence that any dataset, model, experiment or paper has passed.  
**Purpose:** Turn global real-world media intake into defensible, reproducible research capable of supporting submission to a reputable Q1 journal. Q1 status is an aspiration, never a guaranteed outcome.

## 1. Non-negotiable research principle

A large intake queue is not a scientific contribution. Each paper must make a specific, falsifiable contribution, use data fit for its target question, compare against credible baselines, quantify uncertainty and limitations, and provide enough information for independent reproduction. More images do not compensate for weak labels, leakage, unsuitable ground truth or an unclear research question.

The intake system must therefore optimise two parallel streams:

1. **Coverage stream:** discover and legally catalogue the largest practical range of real-world media across all six products × P01–P12.
2. **Evidence stream:** turn only rights-cleared, provenance-verified, quality-controlled and appropriately labelled assets into study-ready datasets.

No minimum image count is universally sufficient. Required sample size depends on the unit of analysis, class prevalence, expected effect, variance, task complexity, number of sites/sessions and statistical power. Record a justified sample-size plan for each paper before final testing.

## 2. Global intake expansion — permitted source families

Search worldwide without a fixed country quota. China-origin real-world media remains eligible as data under the PUI89 media exception; China-origin/China-controlled models, weights, cloud/compute, hardware, sensors, robots and technology dependencies remain excluded.

Prioritise these source families in parallel:

- Government open-data portals, transport agencies, agricultural ministries, meteorological agencies, mapping/road authorities and public research programmes.
- Universities, laboratories, research consortia, doctoral repositories, institutional repositories and original project websites.
- Journal supplementary materials, data papers, DOI repositories and publisher-hosted datasets; verify the data licence separately from the paper licence.
- Manufacturer and fleet research programmes, vehicle/robot field trials, sensor evaluation campaigns and product test archives where free access and exact commercial AI-training rights are explicit.
- Open science repositories and recognised data registries, including Zenodo, Figshare, Dryad, Mendeley Data, institutional repositories, AWS Open Data Registry and Hugging Face dataset cards; repository presence alone is not a licence.
- Publicly funded camera, dashcam, road-scene, aerial, satellite, orchard, field-robotics and indoor mapping programmes, subject to capture authority and privacy review.
- Direct contributor and citizen-science datasets only where consent, rights-holder authority, retention, commercial ML scope and privacy are documented.
- Standards bodies and benchmark organisers for protocols, definitions, test procedures and non-media metadata. Standards text and benchmark data have separate rights.
- Open-source project communities for code and documentation only under separate software licensing; do not infer data rights from code licences.

**No-cost filter:** no purchase, subscription, paid sample, paid API, sales-led access, paid bespoke collection, cloud GPU or paid compute. A gated agreement may be reviewed only if access is genuinely free and the agreement permits PUI89's intended commercial research/training use. Do not contact sales or accept paid offers.

## 3. Intake stages and permissions

Keep the v3.1 D0–D8 gate model. Expand parallel processing, not permission assumptions:

- D0 Discover and D0.5 metadata intake may proceed for all 72 product-topic combinations concurrently.
- D1-L link-only is the default when copy/retention rights are unclear.
- D1-M/D1-S quarantine only where the exact access route and applicable terms permit copying and retention. Record exact release, files, date, byte size and SHA-256.
- D2 rights must cover the exact assets and the intended commercial AI/ML training, evaluation, fine-tuning and derivative/product use. Paper open access, public download, repository visibility or a code licence is not enough.
- D3 privacy, consent, sensitive location, faces, plates, voices, minors, private interiors and withdrawal obligations.
- D4 real-world authenticity, sensor provenance, integrity, duplicates, relevance and quality.
- D5 annotation protocol and annotator qualification.
- D6 frozen leakage-resistant splits and pre-specified experiment plan.
- D7 training/internal testing/external testing on the exact approved manifest only.
- D8 publication, model release, product deployment and media redistribution are separate decisions.

Statuses must be asset-specific: DISCOVERED, METADATA-INTAKE, HOLD-LINK-ONLY, QUARANTINE-ELIGIBLE, QUARANTINED, RIGHTS-PASS, PRIVACY-PASS, QUALITY-PASS, APPROVED-FOR-ANNOTATION, APPROVED-FOR-TRAINING, TRAINED, INTERNALLY-TESTED, EXTERNALLY-TESTED, PRODUCT-VALIDATED, PUBLICATION-READY, REJECTED. Never promote a whole dataset because one sample passed.

## 4. PUI89 twelve-topic research coverage

Use the following common perception/research taxonomy for each product. A topic may be marked NOT APPLICABLE only with a written rationale; it must not disappear silently.

| Topic | Research target | Minimum evidence to seek |
|---|---|---|
| P01 Detection & recognition | Identify task-relevant objects, events or states | Original frames, instance-level labels, class definitions, negative examples |
| P02 Segmentation & boundaries | Pixel/point-level object or region delineation | Masks/polygons, boundary quality, occlusion and ambiguous cases |
| P03 Metric geometry & 3D | Distance, size, depth, pose and spatial measurement | Calibrated RGB-D/stereo/LiDAR/3D, units, intrinsics/extrinsics, reference measurements |
| P04 Spatial reasoning & localization | Position relative to scene, route, object or target | Coordinate frame, map/pose reference, localization ground truth and uncertainty |
| P05 Temporal perception & tracking | Change, motion, event sequence and identity continuity | Continuous clips/sequences, timestamps, frame rate, track/event labels |
| P06 Sensor fusion | Combine complementary sensor modalities | Synchronized raw modalities, calibration, time offset, missing-sensor cases |
| P07 Uncertainty, OOD & failure detection | Know when model confidence is unreliable | Hard negatives, unseen domains, corruption, rare cases, confidence/reference labels |
| P08 Adverse conditions & robustness | Lighting, weather, occlusion, surface and environment shift | Stratified real captures across conditions, severity labels and paired comparisons |
| P09 Physical interaction & action context | Contact, manipulation, mobility and physical outcome | Real action/interaction sequences, state transitions, outcomes and safety context |
| P10 Safety, privacy & human-aware operation | Detect hazards and respect privacy boundaries | Authorised, privacy-minimised recordings; hazard/event labels; false alarm/miss costs |
| P11 Generalisation, data integrity & provenance | Cross-site/country/device/season performance and trustworthy data | Source/site/device metadata, immutable versions, duplicate groups, external domains |
| P12 Decision quality & system-level outcomes | Whether perception improves a defined operational decision | Decision labels, cost-sensitive errors, latency, resource use, human override and outcome evidence |

## 5. Product-specific ground-truth requirements

- **Coconut Harvest AI:** orchard/site/tree/bunch grouping; four user-facing appearance classes (Young Green, Mature Green, Yellow, Brown) with expert reference standard and uncertainty; bunch-level boxes/masks; visibility/occlusion; distance and height measured independently; RGB/depth/3D calibration where claimed. Citrus, apple, tomato, pomegranate, hickory and other fruit data are transfer-only, never coconut maturity ground truth.
- **PUI89 Sentinel:** real terrain/surface/obstacle labels; robot pose and sensor calibration; traversability and recovery outcomes; route/session grouping; real robot recordings are distinct from simulation. No narcotics, X-ray or excluded screening scope.
- **AI HOME:** privacy-authorised common-area recordings; room/obstacle/doorway/floor labels; safe navigation outcomes; no face identification, enforcement or private CCTV baseline.
- **AI NOMAD:** suitcase-height and wheel-height viewpoints; curb/ramp/pavement/crossing/crowd/luggage labels; mobility and stability outcomes; privacy-safe pedestrian handling.
- **PUI89 AI Global SUV:** real road-scene and vehicle sensor data; road users, road surface, standing-water/flood boundary, weather, visibility and hazard labels; sensor synchronisation/calibration; advisory-only decision framing.
- **PUI89 AI Step-Through Scooter:** real scooter/motorcycle/rider-view footage and modality-specific labels; pothole, surface, rain, night, intersection and traffic hazards; distinguish scooter/rider viewpoint from car-only transfer data.

## 6. Q1 study design and experimental gates

Before training, each paper must have a versioned study protocol containing:

1. A narrow research gap supported by a current, systematic literature map; explain what existing methods fail to solve.
2. One primary research question, explicit hypothesis, intended-use boundary and pre-specified primary endpoint.
3. Dataset eligibility criteria, provenance, rights, capture protocol, inclusion/exclusion rules and unit of analysis.
4. Reference-standard protocol, label ontology, annotator expertise, training, independent double annotation on a justified subset, adjudication and inter-/intra-annotator agreement where applicable.
5. A sample-size/power or precision justification appropriate to the endpoint; explain class imbalance and rare-event sampling.
6. A leakage-resistant split grouped by the true dependency unit: orchard/tree/fruit, site/building, robot/session/route, vehicle/drive, rider/session or source contributor as appropriate. Near-duplicate frames and augmented copies must remain in the same split.
7. A frozen test set and locked evaluation plan. Do not tune on the test set.
8. Credible baselines: simple/task-appropriate baseline, established published baseline, and relevant current method where reproducible and legally usable. Record unavailable baselines transparently.
9. Ablations isolating each claimed contribution; sensitivity analyses for key design choices.
10. Statistical analysis: confidence intervals, repeated-run variability where relevant, paired comparisons, effect sizes and appropriate tests; avoid relying on a single point estimate.
11. Error analysis: per-class/per-condition breakdown, false positives/negatives, calibration, OOD failures, worst-case examples and limitations.
12. External testing on an independent site, country, institution, season, device or collection programme whenever feasible. If unavailable, state this limitation and do not call an internal held-out test external.
13. Reproducibility package: code commit, environment/dependency versions, model/checkpoint provenance, random seeds, configs, preprocessing, exact manifest IDs/hashes, splits, metrics and run logs.
14. Data/code availability statement, rights-compatible access instructions, ethics/privacy statement, funding/conflict statement and transparent limitations.

## 7. Metrics — choose by task, do not cherry-pick

Report task-appropriate metrics and their definitions:

- Detection: precision, recall, AP/mAP at declared IoU thresholds, per-class AP and confidence intervals.
- Segmentation: IoU/mIoU, Dice/F1, boundary metrics where relevant, per-class results.
- Geometry/depth: MAE/RMSE, relative error, threshold accuracy, calibration and unit definitions.
- Localization/SLAM: translational/rotational error, trajectory metrics, drift and failure rate under a declared protocol.
- Tracking/temporal: HOTA/IDF1/MOTA or event-level precision/recall as appropriate; define matching rules.
- Sensor fusion: modality ablations, robustness to missing/degraded sensors, synchronisation sensitivity.
- Uncertainty/OOD: calibration error, Brier score, risk-coverage, AUROC/AUPR where appropriate; include prevalence and threshold choice.
- Safety/hazard detection: event-level recall, false alarms per hour/km/mission, detection latency and severity-weighted error.
- System-level: task success, intervention rate, time/energy/compute, latency, failure/recovery rate and human override; perception metrics alone do not establish product safety.

Do not compare scores across incompatible datasets, label definitions, splits or protocols without an explicit harmonisation analysis.

## 8. Evidence package required for every candidate dataset

Add or link a machine-readable record with:

- candidate ID; canonical title; original URL; DOI; original publisher/creator; rights holder; maintainer; capture country/region; source/control country; hosting location;
- immutable release/version/commit; exact files and modalities; access date; file count; total bytes; SHA-256; archive integrity report;
- exact licence text/URL and evidence that it covers the files; commercial use; AI/ML training; evaluation; fine-tuning; derivative model/product use; attribution; share-alike; redistribution; retention/deletion;
- capture protocol, camera/sensor make/model where known, calibration, synchronisation, resolution, frame rate, timestamps and missingness;
- real-world vs synthetic classification; source/site/session/subject/route groups; duplicate and near-duplicate checks;
- privacy/consent/legal basis, redaction/minimisation, sensitive location review;
- task fit per P01–P12 and product; reference labels and their limitations; annotator and adjudication plan;
- decision per gate, reviewer, evidence URL, date, unresolved condition and next action;
- approved manifest version, split IDs, experiment IDs and paper IDs.

Unknown values must be marked UNKNOWN, never inferred. A source lead is not a downloaded dataset; quarantine is not training approval.

## 9. Publication reporting framework

Select reporting checklists by research domain; do not force one medical checklist onto all engineering/robotics papers.

- For medical imaging research only, consider CLAIM 2024 and its scope-specific requirements.
- For systematic reviews, use the applicable PRISMA guideline.
- For observational, experimental, robotics, agricultural engineering and computer-vision research, follow the target journal's current author instructions and relevant field-specific reporting standards; include study design, acquisition protocol, reference standard, data splits, statistics, reproducibility and limitations.
- For every paper, create a checklist-to-manuscript map with each item marked YES / NO / NOT APPLICABLE and a page/section reference. Explain NO and NOT APPLICABLE.

CLAIM 2024 specifically emphasises acquisition protocol, reference-standard definition, annotator information, data partitioning and independent external testing; its medical-imaging scope must be respected.

## 10. Journal targeting and Q1 verification

- Build a shortlist only after the study contribution and field are clear.
- Verify journal scope, current quartile, subject category, indexing status, publisher, article type, open-access fees and current author instructions at the time of submission.
- Use the relevant current JCR or Scimago/Scopus category record; record database, category, year and access date. Quartile can differ by category and year.
- Do not call a journal Q1 based on an old screenshot, third-party marketing, or a different subject category.
- Do not pay submission, publication, editing or data fees without Founder approval. Prefer no-fee routes.
- Q1 ranking does not guarantee acceptance. Scientific novelty, evidence quality, journal fit and peer review determine the outcome.

## 11. Release and claims control

Separate these claims precisely:

- **DISCOVERED:** public source lead recorded.
- **METADATA-VERIFIED:** metadata and source record checked.
- **QUARANTINED:** lawful copy exists and its files/hashes are recorded.
- **RIGHTS-CLEARED:** exact files and intended use passed legal/rights review.
- **ANNOTATION-READY:** annotation protocol and reference standard approved.
- **TRAINING-APPROVED:** exact manifest, model, purpose and split approved.
- **TRAINED:** a real run completed and logs/artifacts exist.
- **INTERNALLY-TESTED / EXTERNALLY-TESTED:** named held-out or independent dataset was evaluated.
- **PRODUCT-VALIDATED:** product-level test protocol and real-world acceptance criteria passed.
- **PUBLICATION-READY:** protocol, evidence, analysis, reporting checklist and manuscript package independently reviewed.

Never describe a dataset as “ready to train” based only on a paper abstract, licence label, dataset card, repository listing or source queue entry.

## 12. Current baseline and next execution order

At adoption, preserve the verified baseline from the intake register; do not assume that the expanded queue means files have been acquired. For each of the 72 product-topic combinations:

1. Identify the most direct real-world data requirement and the reference standard.
2. Search official/global source families in parallel and add unique source leads.
3. Screen exact rights and zero-cost access before any media copy.
4. Acquire only the smallest lawful representative sample where permitted.
5. Verify file inventory, hashes, authenticity, privacy, duplicates and modality integrity.
6. Build annotation instructions and a small quality-controlled pilot.
7. Freeze a group-based split and preregister the experiment.
8. Train and test only after the exact gates pass.
9. Build the manuscript evidence map while experiments run; do not write results before they exist.

**This standard does not authorise any purchase, paid access, external outreach, unapproved automation, bulk download, model training, merge or deployment. It does not claim any PUI89 dataset or paper is currently Q1-ready.**
