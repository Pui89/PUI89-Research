# PUI89 AI Training Pipeline — v1.0

**Status:** Specified / validator implemented; no model trained and no dataset approved by this document.

## Objective
Provide one reusable, local-first, fail-closed preparation and evidence pipeline for all six PUI89 products and twelve research workstreams. Product-specific trainers remain separate adapters because classification, detection, segmentation, depth, temporal prediction, navigation and control have different targets and evaluation protocols.

## Non-negotiable gates
1. **Rights:** written, attributable permission explicitly covers commercial ML training, validation/testing, fine-tuning, model deployment and any required derivative/redistribution rights.
2. **Provenance:** identify original creator/source, data collection country, beneficial ownership/control, hosting and processing countries. Unknown rights or provenance is HOLD. Lawful media/data from any country, including China, may be considered only after file-level commercial-use and AI-training rights pass. China-origin or China-controlled hardware, sensors, robotics, compute, components, AI models/weights, cloud/compute infrastructure and platform dependencies are excluded under PUI89 policy.
3. **Privacy and safety:** consent, property permissions, personal-data minimisation, retention/deletion, sensitive-scene handling and product safety review must pass.
4. **Data quality:** schema, corruption, duplicates, label quality, class coverage, capture conditions and leakage checks.
5. **Reproducibility:** immutable dataset snapshot/hash, split manifest, code/config version, seed, environment and model checkpoint hash.
6. **Compute/cost:** local/free resources only; no paid API, cloud GPU, subscription, purchase or Actions run without Founder approval. No Kaggle.

> **CANONICAL SCOPE UPDATE — 17 December 2026:** The P01–P12 product/topic table in this v1.0 document is superseded. Use [Canonical 12-Topic Registry](../q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md), [Research Alignment Matrix](../q1-publication/PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md), and [Topic Migration Index](../q1-publication/PUI89_TOPIC_MIGRATION_AND_ARCHIVE_INDEX_20261217.md). Do not use legacy N01/N02 wheel–terrain scopes or coconut maturity labels. Current GT policy prohibits human annotation, manual correction and pseudo-labels; only deterministic geometry, physics, simulator state, direct sensor measurements and traceable metadata are permitted. Unsupported targets are UNKNOWN. Legacy schema fields such as d5_annotation and annotation_version mean deterministic Ground Truth provenance/generator validation only; they do not authorize human annotation.

## Canonical 6 products / 12 research topics
| Product | Topic ID | Canonical research scope | Candidate task family |
|---|---|---|---|
| Coconut Harvest AI | C01 | Observable coconut appearance-group classification | image classification |
| Coconut Harvest AI | C02 | Occlusion-aware 3D coconut localization and geometric reconstruction | detection / geometry |
| PUI89 Sentinel | S01 | Robot-conditioned terrain traversability with uncertainty | geometry / segmentation |
| PUI89 Sentinel | S02 | Separate terrain-induced vibration from robot anomalies | temporal / signal analysis |
| AI HOME | H01 | Privacy-preserving identity-free occupancy estimation | occupancy / sensor fusion |
| AI HOME | H02 | Sensor-fault-aware multimodal home hazard evidence assessment | multimodal event classification |
| AI NOMAD | N01 | Luggage handling-event reconstruction | inertial / contact temporal analysis |
| AI NOMAD | N02 | Privacy-preserving travel environment perception | scene / free-space perception |
| PUI89 AI Global SUV | V01 | Vehicle-centric road and water-hazard perception | visual / geometric perception |
| PUI89 AI Global SUV | V02 | Asynchronous multimodal risk estimation with fault-aware abstention | temporal sensor fusion |
| PUI89 AI Step-Through Scooter | M01 | Rider-view floodwater depth and two-wheel hazard assessment | geometry / depth estimation |
| PUI89 AI Step-Through Scooter | M02 | Physics-guided two-wheel stability anomaly detection under sensor faults | dynamics / temporal anomaly |

## Pipeline stages
DISCOVER -> RIGHTS_HOLD/PASS -> INGEST -> PROFILE -> AUTO_GT_GENERATION -> GT_VALIDATION -> DEDUPLICATE -> GROUP_SPLIT -> BASELINE -> TRAIN -> EVALUATE -> MODEL_CARD -> RELEASE_REVIEW

- No sample enters training unless its manifest row passes the metadata gate.
- Split by capture session/site/vehicle/person/orchard/sequence group_id, never randomly across near-duplicate frames.
- Keep a locked test set. No tuning against test data.
- Establish simple baselines before complex VLM/world-model training.
- Report per-class metrics, calibration/uncertainty, subgroup/environment performance, failure cases and confidence intervals where appropriate.
- For safety-critical outputs, require abstention/uncertainty handling and safe-hold behaviour; model output is advisory until separately verified.
- No direct model-to-actuator path.

## Local commands
Validate the JSONL manifest using only Python's standard library:

    python tools/training/validate_dataset_manifest.py data/manifests/approved_samples.jsonl

Exit codes: 0=PASS, 1=HOLD (one or more records fail), 2=missing manifest. This is a fail-closed metadata check, not legal advice or an independent licence audit.

## Current status
- Pipeline specification: SPECIFIED
- Rights/provenance manifest validator: IMPLEMENTED
- Real dataset ingestion: NOT STARTED
- Rights-cleared dataset: NONE VERIFIED
- Model training: NOT STARTED
- Model evaluation: NOT STARTED
- Product validation: NOT STARTED

## Next execution sequence
1. Resolve primary-source licensing for DOA coconut records 2359/2361 and KU project leads; no transfer or ingestion before written authority.
2. Prepare deterministic automatic-GT generators and evaluation protocols for canonical C01/C02/S01/S02/H01/H02/N01/N02/V01/V02/M01/M02; no human annotation or pseudo-labels.
3. Select the first task only when at least one lawful dataset passes the rights gate; run a small local baseline, record compute constraints, then expand.
4. Add trainer adapters only after the model family, dataset schema and permitted compute are known.
