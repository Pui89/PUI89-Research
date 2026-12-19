# PUI89 AI Training Pipeline — v1.0

**Status:** Specified / validator implemented; no model trained and no dataset approved by this document.

## Objective
Provide one reusable, local-first, fail-closed preparation and evidence pipeline for all six PUI89 products and twelve research workstreams. Product-specific trainers remain separate adapters because classification, detection, segmentation, depth, temporal prediction, navigation and control have different targets and evaluation protocols.

## Non-negotiable gates
1. **Rights:** written, attributable permission explicitly covers commercial ML training, validation/testing, fine-tuning, model deployment and any required derivative/redistribution rights.
2. **Provenance and origin policy:** identify the original creator/source, media capture/origin country, beneficial ownership/control, hosting and processing countries. Media images, videos and raw recordings may originate anywhere, including China, subject to exact asset-level commercial AI-training rights, provenance and privacy review. China-origin/control non-media technology dependencies and China-based processing are excluded; unknown control or processing is HOLD.
3. **Privacy and safety:** consent, property permissions, personal-data minimisation, retention/deletion, sensitive-scene handling and product safety review must pass.
4. **Data quality:** schema, corruption, duplicates, label quality, class coverage, capture conditions and leakage checks.
5. **Reproducibility:** immutable dataset snapshot/hash, split manifest, code/config version, seed, environment and model checkpoint hash.
6. **Compute/cost:** local/free resources only; no paid API, cloud GPU, subscription, purchase or Actions run without Founder approval. No Kaggle.

## 6 products / 12 workstreams
| Product | Workstreams | First model task family |
|---|---|---|
| Coconut Harvest AI | C01 appearance-group classification; C02 occlusion-aware 3D localization and geometric reconstruction | image classification, 3D geometry |
| AI HOME | H01 identity-free occupancy estimation; H02 sensor-fault-aware multimodal hazard evidence | occupancy estimation, multimodal detection |
| Sentinel | S01 robot-conditioned terrain traversability; S02 separation of terrain-induced vibration and robot anomalies | terrain perception, physics-guided temporal analysis |
| AI NOMAD | N01 luggage handling-event reconstruction; N02 thermal-model residual cooling-degradation detection and energy-aware control | multimodal temporal reconstruction, thermal modelling |
| Global SUV | V01 vehicle-centric road and water-hazard perception; V02 asynchronous multimodal vehicle-risk estimation with fault-aware abstention | road/water perception, multimodal risk estimation |
| Step-Through Scooter | M01 rider-view floodwater depth and two-wheel hazard assessment; M02 physics-guided two-wheel stability anomaly detection under sensor faults | depth estimation, dynamics and fault detection |

## Pipeline stages
DISCOVER -> RIGHTS_HOLD/PASS -> AUTHORIZED_INGEST -> INTEGRITY_VERIFY -> AUTOMATIC_GROUND_TRUTH -> DETERMINISTIC_QA -> DEDUPLICATE -> GROUP_SPLIT -> BASELINE -> TRAIN -> EVALUATE -> MODEL_CARD -> RELEASE_REVIEW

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


## Zero-Human-Labeling Dataset Rights Gate (v2)

The previous annotation/agreement-based readiness flow is retired for PUI89. Human annotation, manual label correction and pseudo-labels are prohibited. Ground truth may come only from synthetic scene geometry, simulator states, physics, direct sensor measurements, calibrated geometry, deterministic rules or traceable metadata. Use UNKNOWN when evidence is insufficient; AI predictions are never ground truth.

Run the focused tests:

    python -m pytest -q tests/test_dataset_readiness_gate.py

Run the local gate with three reviewed manifests:

    python tools/data_intake/dataset_readiness_gate.py --manifest path/to/assets.json --labels path/to/automatic_ground_truth.json --splits path/to/group_splits.json --out path/to/readiness_report.json

Each asset must carry exact source and rights-holder evidence, explicit lawful-access/download/commercial-use/AI-training/derivative permissions, rights/provenance/privacy/technology-exclusion review, SHA-256, group ID and split. Media origin is not restricted by country; China-origin/control non-media technology and China-based processing are prohibited. Train/validation/test groups must be disjoint.

The highest automated status is READY_FOR_FOUNDER_APPROVAL. It is not training approval. Training remains blocked until an authorized reviewer independently verifies the evidence and records separate approval. No data are approved by this specification.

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
2. In parallel, define automatic-ground-truth schemas and evaluation protocols for all 12 canonical topic IDs. Do not use human annotation, manual correction or pseudo-labels.
3. Select the first task only when at least one lawful dataset passes the rights gate; run a small local baseline, record compute constraints, then expand.
4. Add trainer adapters only after the model family, dataset schema and permitted compute are known.
