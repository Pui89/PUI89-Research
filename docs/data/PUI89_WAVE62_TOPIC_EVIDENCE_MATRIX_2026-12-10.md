# PUI89 Wave 62 — Six-Product / Twelve-Topic Evidence Matrix
**Date:** 2026-12-10  
**Status:** IMPLEMENTED IN FEATURE BRANCH; NOT EXECUTED AGAINST LIVE DATA

## Portfolio mapping
- Coconut Harvest AI: P01–P02
- AI HOME: P03–P04
- PUI89 Sentinel: P05–P06
- AI NOMAD: P07–P08
- PUI89 AI Global SUV: P09–P10
- PUI89 AI Step-Through Scooter: P11–P12

The tool creates 72 product-topic rows from the Wave60 candidate manifest. Candidate IDs, preliminary dispositions, rights notes and source URLs are shown only where both product and topic are explicitly mapped in the manifest.

## Run
```bash
python tools/data_intake/build_topic_evidence_matrix.py \
  --candidates datasets/intake-manifests/PUI89_WAVE60_REAL_WORLD_CANDIDATE_MANIFEST.csv \
  --out topic_evidence_matrix.json
```

## Conservative status rule
Every row remains `NOT_ENOUGH`. A candidate record is not an exact released file; a paper/software licence is not the dataset licence; and a topic mapping does not establish annotation correctness, privacy, provenance, representativeness or commercial ML rights. No automated promotion to ENOUGH or training approval is possible.

Wave60 lists 12 candidate records. This matrix is a coverage index, not proof that raw image/video/telemetry was downloaded, decoded or inspected.

## Evidence boundary
No real binary dataset intake, archive scan, model training, test, validation or evaluation is claimed. Candidate-specific rights review and Founder approval remain mandatory. China-origin raw data may be considered under the current exception; China-origin/controlled models, cloud and hardware remain excluded. No paid services, purchases, cloud GPU, GitHub Actions, merge or deployment.
