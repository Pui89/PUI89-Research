# PUI89 Data Intake & Rights Evidence Registry v1.0

**Status: IMPLEMENTED INTAKE SCAFFOLD / NO DATA APPROVED**

> **CANONICAL SCOPE UPDATE — 17 December 2026:** This v1.0 intake document contains legacy P01–P12 routing. Active topic IDs and product scopes are governed by [Canonical 12-Topic Registry](../q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md). Historical P01–P12 identifiers are not aliases for current C/S/H/N/V/M IDs. Use the topic IDs below for new intake records. Current policy prohibits human annotation, manual correction and pseudo-labels. Legacy schema fields such as d5_annotation and annotation_version mean deterministic Ground Truth provenance/generator validation only; they do not authorize human annotation.

## Objective
Create one auditable intake path for six products and twelve workstreams. Each asset remains HOLD until written commercial rights, provenance, privacy/consent, ownership/control and processing-location evidence is reviewed. Approval of media rights is separate from approval to derive deterministic ground truth.

## Files
- `schemas/rights_evidence_registry.schema.json`: evidence record contract.
- `tools/training/create_intake_record.py`: computes SHA-256 for a user-designated local file and writes one HOLD-by-default JSONL manifest record.
- `data/rights/README.md`: registry operating rules and record template.
- `docs/ai-training/PUI89_DATA_INTAKE_AND_RIGHTS_EVIDENCE_REGISTRY_V1.0.md`: workflow and acceptance gates.

## Intake workflow
1. Identify the exact asset, source owner and legal licensor; do not assume the uploader, researcher, repository or PI owns licensing authority.
2. Preserve the original source URL, licence text/version, written permission and evidence that the licensor can grant the requested rights.
3. Record separate permission for commercial training, fine-tuning, evaluation, deployment, derived models, redistribution and sublicensing. Unclear or silent terms are HOLD.
4. Record asset origin, beneficial ownership/control chain, hosting and processing countries. Lawful images, videos and raw datasets from any country, including China, may be considered when exact file-level commercial-use and AI-training rights pass. The China-origin/control exclusion applies to hardware, sensors, robotics, compute/components, AI models/weights, cloud/compute infrastructure and platform dependencies, not automatically to media origin.
5. Review third-party rights, people/property releases, privacy, sensitive locations and data minimisation.
6. Assign immutable asset hash and capture/session group. Keep all related frames from a capture group in one split.
7. Only an authorized reviewer may change evidence status to PASS. Keep reviewer, date, evidence URI and limitations.
8. Run the dataset manifest validator. A code PASS is metadata validation only; it is not legal advice or independent verification.

## Generate a HOLD manifest record
```bash
python tools/training/create_intake_record.py ./local_asset.jpg \
  --sample-id asset-0001 \
  --product-id coconut-harvest-ai \
  --workstream-id C01 \
  --source-url https://source.example/item \
  --source-owner "Legal source owner" \
  --licence-name "Licence title and version" \
  --rights-evidence-url https://source.example/licence \
  --origin-country Thailand \
  --beneficial-owner-country Thailand \
  --processing-country Thailand \
  --group-id orchard-01-session-01 \
  --output data/manifests/intake.jsonl
```
The command refuses to overwrite an existing output. It reads the local file only to compute SHA-256; it does not copy or upload it. Replace example URLs only with real evidence URLs. A record is intentionally HOLD by default and will fail the training gate until review is complete.

## PASS / HOLD / REJECT
- **PASS**: documentary evidence supports every required commercial right and provenance/control/privacy gate; authorized reviewer records decision.
- **HOLD**: missing, ambiguous, conflicting, unverified or undisclosed evidence. No training.
- **REJECT**: explicit non-commercial restriction, absent authority, prohibited origin/control/processing, invalid consent, or incompatible rights.

## Canonical product intake routing

| Product | Topic IDs | Priority asset evidence |
|---|---|---|
| Coconut Harvest AI | C01–C02 | RGB/video appearance variations; calibrated camera/depth and 3D geometry; synthetic scene parameters |
| PUI89 Sentinel | S01–S02 | Terrain geometry/contact state; IMU/vibration sequences; simulator dynamics and injected faults |
| AI HOME | H01–H02 | Privacy-minimised occupancy signals; simulator occupancy/hazard states; sensor response and injected faults |
| AI NOMAD | N01–N02 | IMU/contact/impact telemetry; travel-scene geometry, free-space and dynamic-obstacle state |
| PUI89 AI Global SUV | V01–V02 | Road/water geometry; synchronized and asynchronous sensor streams; vehicle state and injected sensor faults |
| PUI89 AI Step-Through Scooter | M01–M02 | Rider-view calibrated road/water geometry; vehicle/rider dynamics, IMU and sensor-fault scenarios |

## Hard prohibitions
No Kaggle. No paid APIs, subscriptions, purchases, cloud GPUs or external compute without approval. Media/datasets worldwide, including China-origin media, are eligible for discovery only when file-level commercial-use and AI-training rights, provenance and privacy pass. Exclude China-origin/controlled hardware, sensors, robotics, compute/components, AI models/weights, cloud/compute infrastructure and platform dependencies. No scraping behind authentication or bypassing terms. Do not use government systems, data, equipment, work time or authority for PUI89 without formal permission and conflict/IP review.

## Current evidence status
No dataset is approved by this scaffold. No data ingestion, model training, evaluation, deployment, outreach or purchase is performed by these files.
