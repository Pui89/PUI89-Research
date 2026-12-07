# PUI89 AI Training Pipeline — v1.0

**Status:** Specified / validator implemented; no model trained and no dataset approved by this document.

## Objective
Provide one reusable, local-first, fail-closed preparation and evidence pipeline for all six PUI89 products and twelve research workstreams. Product-specific trainers remain separate adapters because classification, detection, segmentation, depth, temporal prediction, navigation and control have different targets and evaluation protocols.

## Non-negotiable gates
1. **Rights:** written, attributable permission explicitly covers commercial ML training, validation/testing, fine-tuning, model deployment and any required derivative/redistribution rights.
2. **Provenance:** identify original creator/source, data collection country, beneficial ownership/control, hosting and processing countries. Unknown is HOLD. China-origin, China-controlled or China-processed resources are excluded.
3. **Privacy and safety:** consent, property permissions, personal-data minimisation, retention/deletion, sensitive-scene handling and product safety review must pass.
4. **Data quality:** schema, corruption, duplicates, label quality, class coverage, capture conditions and leakage checks.
5. **Reproducibility:** immutable dataset snapshot/hash, split manifest, code/config version, seed, environment and model checkpoint hash.
6. **Compute/cost:** local/free resources only; no paid API, cloud GPU, subscription, purchase or Actions run without Founder approval. No Kaggle.

## 6 products / 12 workstreams
| Product | Workstreams | First model task family |
|---|---|---|
| Coconut Harvest AI | P01 maturity VLM; P02 fruit detection/counting and 3D target localisation | image classification, detection, localisation |
| AI HOME | P03 privacy-preserving indoor hazard perception; P04 human-aware navigation and safe-hold | detection/segmentation, depth, navigation |
| Sentinel | P05 terrain/obstacle/slip perception; P06 stability and balance-loss prediction | point-cloud/RGB-D perception, temporal prediction |
| AI NOMAD | P07 free-space/traversability; P08 wheel-terrain interaction and mobility-failure prediction | segmentation/depth, temporal regression |
| Global SUV | P09 multimodal temporal road-hazard world model; P10 ECHO-Safe evidence-conditioned risk | multimodal temporal prediction, calibration |
| Step-Through Scooter | P11 flood-hazard/water-depth estimation; P12 action-conditioned two-wheeler world models | segmentation/depth, temporal dynamics |

## Pipeline stages
DISCOVER -> RIGHTS_HOLD/PASS -> INGEST -> PROFILE -> LABEL_QA -> DEDUPLICATE -> GROUP_SPLIT -> BASELINE -> TRAIN -> EVALUATE -> MODEL_CARD -> RELEASE_REVIEW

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
2. In parallel, prepare product-specific annotation schemas and evaluation protocols for all P01–P12.
3. Select the first task only when at least one lawful dataset passes the rights gate; run a small local baseline, record compute constraints, then expand.
4. Add trainer adapters only after the model family, dataset schema and permitted compute are known.
