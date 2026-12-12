# PUI89 Per-File / Per-Subset Intake, Annotation and Model Evidence Addendum v1.0

Status: Proposed controlled addendum on the Founder-review feature branch.
Applies to the six PUI89 products, P01–P12 and Shared AI Core.
Existing China-origin / China-controlled exclusion and all model, cloud, hardware, zero-cost and repository controls remain unchanged.

## 1. Required end-to-end pipeline

1. DISCOVER — worldwide discovery, including unlabelled media and raw sensor data. Metadata discovery does not imply download permission.
2. ACCESS CHECK — verify lawful access, site terms, download/copy permission, storage and retention rights. Never bypass access controls, paywalls, rate limits or terms.
3. QUARANTINE — only lawfully acquired files enter isolated quarantine. Create immutable source/asset IDs, SHA-256, byte size, MIME/format, timestamps, provenance and custody log. No ML access.
4. RIGHTS & PRIVACY GATE — review each asset and subset for commercial use, AI training, adaptation, evaluation, product deployment, redistribution, privacy/consent and origin/control. Distinct rights for video, extracted frames, audio, captions, annotations and sensor sidecars must be recorded separately.
5. ANNOTATE & PREPARE — only after annotation permission; version ontology, labelers, timestamps, calibration, coordinate frames, synchronization, transformations, quality checks and output hashes.
6. TRAIN-READY APPROVAL — approve exact file IDs, subset IDs, intended use, model/purpose and obligations. Do not infer approval for neighbouring files or the whole collection.
7. TRAIN → RUN → TEST → VALIDATE — record immutable dataset/model/code/environment versions, group-aware splits, seeds, configs, logs, metrics, error/robustness/calibration analysis and artifact hashes.
8. Q1 EVIDENCE — retain provenance, license evidence, annotation protocol, dataset card, split manifests, leakage controls, baselines, statistical plan, reproducibility and honest limitations.

Workstreams can progress independently. A topic may proceed when its own assets pass; no need to wait for all 12 topics.

## 2. Independent per-file and per-subset statuses

| Status | Meaning | Permitted next action |
|---|---|---|
| FREE-ACCESS-ONLY | Accessible, but reuse/copy/training rights not established | Metadata-only; no copying unless access/storage independently cleared |
| QUARANTINE | File lawfully acquired/stored; rights review pending | Isolated storage and permitted non-ML QA only |
| TEST-ONLY | Written permission covers specified evaluation/testing only, not training | Only the explicitly permitted test/evaluation; no training |
| TRAIN-READY | Exact asset and intended purpose have verified commercial AI-training and relevant processing rights; all gates approved | May enter only the approved manifest and experiment |
| HOLD | Evidence missing, ambiguous or conflicting | Seek evidence; no annotation/training |
| REJECT | Unlawful, prohibited, incompatible or unmitigable | No use; delete/retain only as lawfully required |

Status is assigned to each asset and subset, not just a dataset name. A parent collection can contain several statuses. Every transition records reviewer, evidence URL/document, date, reason and next action. Unknown is not PASS.

## 3. License-specific treatment

- CC BY: check that the licence applies to the exact files, identify licensor authority, preserve attribution/notice and assess third-party/privacy/database rights.
- CC BY-SA: mark CONDITIONAL/HOLD until adaptation, share-alike scope, database obligations and model/output distribution implications are reviewed and documented. Do not assume either that model weights are automatically covered or that they are automatically exempt.
- CC BY-NC: not eligible for PUI89 commercial training unless the actual rights holder provides separate written commercial permission.
- CC BY-ND: do not assume commercial permission allows transformation, frame extraction or model training. Hold the relevant use until qualified review/written permission establishes the intended processing and outputs are permitted.
- Custom/institutional terms: review purpose restrictions, internal-only clauses, non-transferability, sublicensing, derivative works, term/expiry, deletion, model weights, deployment and processor access.
- Mixed licence collections: split into separate subsets and apply the licence to each exact component. A dataset-level badge does not clear every file.
- Image permission does not automatically cover associated video, audio, annotations, captions, sensor files or metadata.

FREE-ACCESS-ONLY, TEST-ONLY, HOLD and REJECT are never train-ready. Rights permission for one purpose does not imply another.

## 4. Annotation and preparation controls

For each topic and subset, version:
- ontology and label definitions, inclusion/exclusion and unknown labels;
- annotation tool/version, annotator qualifications, double-labelling, adjudication and agreement;
- video source IDs, timestamps, clip boundaries, frame sampling and source-video linkage;
- sensor make/model, units, sampling rate, calibration, coordinate frame, synchronization and missing-data handling;
- every transformation's inputs, tool/version, parameters and output hash;
- grouped split key (orchard/site/person/vehicle/route/session/device/date), duplicate controls and leakage audit.

Sampled frames are not independent capture sessions. Never infer ground truth from filenames. No annotation, model inference, embeddings or ML preprocessing before the exact asset is approved for that processing.

## 5. Model and evaluation evidence

Each experiment records: topic, purpose, dataset release and exact asset/subset manifest, model architecture/version, code commit, environment/dependencies, seed, training configuration, group-aware split IDs, validation and test metrics, error analysis, robustness, calibration/uncertainty where relevant, limitations, logs and model artifact SHA-256.

Test-only assets may be used only in the test/evaluation purpose explicitly licensed. They must not be moved into training or used for fine-tuning. Keep benchmark-only, simulation-only, cleared-real-data evaluation and hardware field validation as separate evidence levels.

Q1 evidence is not a result label until the research protocol and actual experiments exist. Never report synthetic smoke metrics as real-world performance or hardware validation.

## 6. Shared AI Core routing

All six products and P01–P12 use one common intake ledger and model/evaluation registry, but each topic has its own annotation protocol, rights-approved asset manifest, splits and experiment record. Shared reuse is allowed only where each asset's licence and purpose scope cover the receiving product/topic. No blanket cross-product permission.

## 7. Existing PUI89 constraints retained

Worldwide sourcing subject to the existing no-China-origin/no-China-controlled rule; commercial-use requirement; zero-cost acquisition/compute; no Kaggle; no paid APIs/cloud/GPU; no unapproved GitHub Actions; no main-branch changes, merge or deployment without Founder approval. The pipeline does not relax any model, cloud or hardware restrictions.
