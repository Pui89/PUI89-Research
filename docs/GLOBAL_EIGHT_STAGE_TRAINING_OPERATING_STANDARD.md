# PUI89 Global Eight-Stage Training Operating Standard

Status: IMPLEMENTED AS OPERATING SPECIFICATION; execution evidence is tracked per asset and per workstream.
Scope: six products x twelve research workstreams. Shared AI Core is common infrastructure, not a seventh product.
Cost policy: zero paid APIs, subscriptions, hosted GPU, or paid cloud. Start with local CPU. Use only non-China-origin/non-China-controlled technology resources. China-origin real media may be considered asset-by-asset under the Founder-approved exception; China-controlled, beneficially owned, or processed technology/data infrastructure remains excluded.

## The eight mandatory stages

1. **Discover** — search global sources (dataset publishers, universities, public institutions, manufacturers, robotics/AI organizations, journals and papers). Record canonical source, publisher, capture/source country, control/beneficial-owner/processing countries, modalities, sensor types, sample counts, access method, terms URL, and intended workstreams. Discovery catalogues are leads, not permissions.
2. **Preview** — inspect dataset card, metadata, representative samples, file formats, provenance, annotation schema, personal-data risks, quality, class balance, and data gaps. Prefer publisher-hosted samples or metadata; do not download full corpora merely to preview.
3. **Rights Gate** — verify at asset/dataset level: lawful access, commercial use, AI training/fine-tuning, adaptation/derivatives, frame extraction, retention, redistribution constraints, attribution, privacy/consent, and additional terms. Metadata/annotation licences do not automatically license underlying media. PASS only with authoritative evidence. HOLD ambiguous/custom terms; REJECT non-commercial, no-training, prohibited control/ownership/processing, unauthorized scraping, or access-control bypass.
4. **Intake** — only Rights-Gate PASS candidates may be downloaded. Record exact URL, timestamp, byte count, HTTP status, archive integrity, SHA-256, source evidence, and operator. Store in private quarantine; do not extract archives until format/safety checks pass. Quarantine is not training approval.
5. **Annotation** — define task-specific label ontology and version, annotator instructions, expert review, inter-annotator agreement, adjudication, label provenance, and quality sampling. Keep original and corrected labels traceable. Split by physical subject, location, recording session, or sequence to prevent leakage.
6. **Train** — require a complete TRAIN-READY manifest and explicit Founder approval. Start with deterministic CPU baselines; only then evaluate suitable deep-learning architectures using legally usable, non-China technology. Log code commit, environment, seeds, data manifest hash, model/config, duration, hardware, and checkpoints. Never promote a baseline as deep learning.
7. **Inference** — run only on held-out validation/test assets or separately authorized inference inputs. Preserve input IDs and model version. Prevent leakage from training samples; do not remotely activate cameras or collect private-area footage.
8. **Evaluation** — report separately for each of the 12 workstreams: dataset counts by split/class/modality, rights status, annotation quality, metrics, confidence intervals where feasible, error slices, failure examples, compute cost, limitations, and reproducibility. Keep synthetic/simulated results separate from real-world results. No product/safety/field-validation claims without corresponding trials.

## State machine and fail-closed rules

Allowed status progression:
DISCOVERED -> PREVIEWED -> RIGHTS_PASS -> QUARANTINED -> ANNOTATION_APPROVED -> TRAIN_READY -> TRAINED -> INFERRED -> EVALUATED

HOLD and REJECT are terminal for the current review cycle. Re-review requires new evidence and a new review record. A status cannot be advanced by changing a JSON boolean alone: every gate must reference evidence and reviewer identity. Dataset-level licences do not override file-level privacy, ownership, provenance, or contributor terms.

## Required evidence by stage

| Stage | Required evidence |
|---|---|
| Discover | canonical URL, publisher, provenance/control fields, modalities, intended T01-T12 mapping |
| Preview | sample/metadata review, format/quality summary, privacy and annotation feasibility |
| Rights Gate | licence/terms snapshot, commercial + AI-training + adaptation permission evidence, privacy/legal review |
| Intake | download log, file inventory, SHA-256, integrity scan, private-quarantine path |
| Annotation | ontology version, annotator/reviewer, QA sample, adjudication, agreement report |
| Train | TRAIN-READY manifest, Founder approval, code/config/environment/seed/checkpoint records |
| Inference | held-out input manifest, model version, prediction outputs |
| Evaluation | per-workstream metrics/report, split integrity, limitations and sign-off |

## Workstream map

| ID | Product | First evaluation focus |
|---|---|---|
| T01 | Coconut Harvest AI | coconut fruit detection and four maturity stages |
| T02 | Coconut Harvest AI | fruit localization, reach/pose and RGB-D geometry |
| T03 | PUI89 Sentinel | terrain/obstacle perception |
| T04 | PUI89 Sentinel | traversability, recovery cues and sensor fusion |
| T05 | AI HOME | common-area object/scene understanding |
| T06 | AI HOME | safe activity/event recognition in non-private common areas |
| T07 | AI NOMAD | near-field obstacle and environment perception |
| T08 | AI NOMAD | navigation cues and personal-safety event perception |
| T09 | PUI89 AI Global SUV | road-scene and obstacle perception |
| T10 | PUI89 AI Global SUV | low-visibility/flood-scene perception and sensor fusion |
| T11 | PUI89 AI Step-Through Scooter | road/vehicle/obstacle perception |
| T12 | PUI89 AI Step-Through Scooter | shallow-flood scene and surface-condition perception |

## Global discovery starting points (not rights approvals)

- Agriculture dataset directory: https://aiinagriculture.org/datasets/
- Physical AI dataset directory: https://truelabel.ai/datasets
- Licensed video dataset catalogue: https://github.com/Thordata/awesome-licensed-video-datasets
- Follow research papers and dataset records to the original publisher and authoritative terms page.

Third-party directories are discovery indexes only. Verify underlying media rights at the original source. Do not ingest automatically from a directory.

## Current verified execution boundary (2026-12-13)

The repository contains a gated CPU handcrafted-feature pipeline and registry. Earlier download attempts for listed candidates failed due DNS/network resolution in the execution environment. No real dataset binary, verified SHA-256 inventory, Gate B clearance, expert annotation approval, real-media training run, held-out inference, or real-data evaluation has been evidenced. The eight-stage workflow is therefore opened as an operating path, not falsely marked completed. Run only in an approved environment with actual source access and private quarantine.
