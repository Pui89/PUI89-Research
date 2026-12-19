# PUI89 Data Intake & Rights Evidence Registry v1.0

**Status: IMPLEMENTED INTAKE SCAFFOLD / NO DATA APPROVED**

## Objective
Create one auditable intake path for six products, 12 canonical research topics and 72 product-topic workstreams. The canonical topic IDs/titles are defined only by `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`. Each asset remains HOLD until written commercial rights, provenance, privacy/consent, ownership/control and processing-location evidence is reviewed.

## Files
- `schemas/rights_evidence_registry.schema.json`: evidence record contract.
- `tools/training/create_intake_record.py`: computes SHA-256 for a user-designated local file and writes one HOLD-by-default JSONL manifest record.
- `data/rights/README.md`: registry operating rules and record template.
- `docs/ai-training/PUI89_DATA_INTAKE_AND_RIGHTS_EVIDENCE_REGISTRY_V1.0.md`: workflow and acceptance gates.

## Intake workflow
1. Identify the exact asset, source owner and legal licensor; do not assume the uploader, researcher, repository or PI owns licensing authority.
2. Preserve the original source URL, licence text/version, written permission and evidence that the licensor can grant the requested rights.
3. Record separate permission for commercial training, fine-tuning, evaluation, deployment, derived models, redistribution and sublicensing. Unclear or silent terms are HOLD.
4. Record media origin, beneficial ownership/control chain, technology dependencies, hosting and processing countries. Media from any country, including China, may be considered subject to file-level rights, provenance and privacy review. China-origin/control non-media technology and China-based processing remain excluded; unknown technology control or processing location is HOLD.
5. Review third-party rights, people/property releases, privacy, sensitive locations and data minimisation.
6. Assign immutable asset hash and capture/session group. Keep all related frames from a capture group in one split.
7. Only an authorized reviewer may change evidence status to PASS. Keep reviewer, date, evidence URI and limitations. This is human review of rights/governance evidence, not human annotation of data labels.
8. Generate automatic ground truth only from synthetic scene geometry, simulator states, physics, direct sensor measurements, calibrated geometry, deterministic rules or traceable metadata. Human annotation, manual correction and pseudo-labels are prohibited; unsupported labels are UNKNOWN. 9. Run the dataset manifest and rights gate validators. A code PASS is metadata validation only; it is not legal advice or independent verification.

## Generate a HOLD manifest record
```bash
python tools/training/create_intake_record.py ./local_asset.jpg \
  --sample-id asset-0001 \
  --product-id coconut-harvest-ai \
  --workstream-id P01 \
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
`workstream_id` P01–P12 is a legacy intake-lane field, not a canonical research-topic ID; use the canonical C01–M02 topic ID in the topic-specific dataset and automatic-ground-truth manifests. The command refuses to overwrite an existing output. It reads the local file only to compute SHA-256; it does not copy or upload it. Replace example URLs only with real evidence URLs. A record is intentionally HOLD by default and will fail the training gate until review is complete.

## PASS / HOLD / REJECT
- **PASS**: documentary evidence supports every required commercial right and provenance/control/privacy gate; authorized reviewer records decision.
- **HOLD**: missing, ambiguous, conflicting, unverified or undisclosed evidence. No training.
- **REJECT**: explicit non-commercial restriction, absent authority, prohibited origin/control/processing, invalid consent, or incompatible rights.

## Product intake routing
| Product | Workstreams | Priority asset evidence |
|---|---|---|
| Coconut Harvest AI | C01–C02 | C01 synthetic appearance-group parameters/rules; C02 known 3D geometry, camera calibration and rendered depth |
| Sentinel | S01–S02 | Terrain geometry/height maps, simulator contact states, dynamics, vibration and injected robot faults |
| AI HOME | H01–H02 | Simulator occupancy geometry, hazard/event states, sensor response and injected sensor faults |
| AI NOMAD | N01–N02 | Handling/contact event simulator states; deterministic thermal-network states, heat inputs and cooling-fault injection |
| Global SUV | V01–V02 | Road/water geometry, vehicle/world simulator states, synchronized sensor timestamps and injected sensor faults |
| Step-Through Scooter | M01–M02 | Road/water geometry, rider-view camera calibration, two-wheel dynamics and injected sensor faults |

## Hard prohibitions
No Kaggle. No paid APIs, subscriptions, purchases, cloud GPUs or external compute without approval. No China-origin/control non-media technology dependencies (including models/weights, tools/platforms, hardware/sensors/robotics, compute and infrastructure) or China-based processing. Media datasets and recordings may originate in China if exact asset-level commercial AI-training rights, provenance and privacy pass. No scraping behind authentication or bypassing terms. Do not use government systems, data, equipment, work time or authority for PUI89 without formal permission and conflict/IP review.

## Current evidence status
No dataset is approved by this scaffold. No data ingestion, model training, evaluation, deployment, outreach or purchase is performed by these files.
