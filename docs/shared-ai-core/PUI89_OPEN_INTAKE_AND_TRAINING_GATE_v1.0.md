# PUI89 Open Intake → Shared AI Core → Model Training

## Scope
One intake system serves six products and all 12 perception topics (72 workstreams). Candidate media is tagged once, then mapped to eligible workstreams. Product-specific labels, calibration and validation remain separate; a shared asset does not automatically become valid ground truth for every product.

## Seven intake routes
1. Public-domain / CC0 / permissive open licences.
2. Universities, research labs and public institutions.
3. OEMs, manufacturers and operators under explicit written grants.
4. PUI89 field capture.
5. Opt-in contributors with documented authority and consent.
6. Open benchmarks and challenge datasets, including constituent dataset terms.
7. Licensed catalogues with explicit commercial AI-training rights.

Each candidate gets an asset-level record. Discovery is open globally. China-origin media is eligible for screening; China-origin/China-controlled technical dependencies, models, weights, hardware, SDKs and compute remain excluded.

## Status semantics
- PASS: rights/privacy/provenance evidence has been reviewed and verified; still must pass D2-D6 and D7.
- CONDITIONAL: potentially useful, but unresolved scope/terms; no training.
- HOLD: unknown or missing evidence; no training.
- REJECT: incompatible or prohibited terms; no ingestion.
- Quarantine is not training permission. Copy only when the source terms explicitly permit temporary retention.

## D0-D7 gates
- D0 discovery and source identity.
- D0.5 metadata capture: media type, source, date, licence, provenance, modality and sensor metadata.
- D1-L link-only hold; D1-M quarantine only where retention/copying is permitted.
- D2 exact commercial AI-training/evaluation and derivative rights.
- D3 privacy, consent, sensitive/private-area and third-party review.
- D4 byte integrity, SHA-256, provenance, file validity, calibration and modality checks.
- D5 task-specific annotation ontology, annotator instructions and QA.
- D6 group-aware train/validation/test split; prevent subject, scene, orchard, route, vehicle, sequence and near-duplicate leakage.
- D7 explicit run-specific Founder authorisation. No tool or manifest can infer this approval.

## Shared Core routing
Every accepted asset is tagged with modality, sensor, environment, geography, conditions, product relevance, topic relevance, licence, rights evidence, privacy class, provenance, hash, annotation version and split. It can be reused only where its label ontology, sensor geometry, population and domain are appropriate. Transfer data must be marked as transfer data, not product ground truth.

## Commands (offline, local files only)
```bash
python tools/shared_ai_core/intake_pipeline.py screen --candidate candidate.json --out screening.json
python tools/shared_ai_core/intake_pipeline.py ingest --candidate candidate.json --source-path ./local_media.mp4 --quarantine-root ./quarantine --out ingest.json
python tools/shared_ai_core/intake_pipeline.py gate-check --asset asset_manifest.json --out gate_report.json
python tools/shared_ai_core/intake_pipeline.py coverage --out reports/shared_ai_core/intake_coverage.csv
```

The CLI does not crawl the web, fetch remote URLs, create legal rights, label data, train models or approve D7. Human review and source-specific legal verification remain required.

## Product relevance examples
- Coconut Harvest AI: coconut bunch maturity, peduncle/cut point, canopy geometry, arm pose and orchard conditions. Other fruit datasets are transfer-only.
- Sentinel: legged locomotion, terrain, RGB/depth/LiDAR/IMU/force and recovery.
- AI HOME: non-private shared indoor spaces only; exclude bedrooms, bathrooms and private conversations.
- AI NOMAD: suitcase-scale navigation, obstacle avoidance, public-space human-aware interaction and stability.
- Global SUV: vehicle perception, road/weather/terrain, depth, localisation and sensor fusion; advisory-only safety boundary.
- Step-Through Scooter: two-wheel rider/vehicle/road perception, wet-road and shallow-flood conditions; motorcycle datasets require explicit rights and privacy review.

## Honest execution status
This PR implements the intake route registry, candidate schema, offline screening/quarantine/gate-check CLI and coverage report. It does not mean any source has been acquired or rights-cleared. Real-data training remains blocked until actual assets pass D2-D6 and Founder grants D7. Model training/evaluation must be reported per workstream and per dataset, with no synthetic-to-real performance claims.
