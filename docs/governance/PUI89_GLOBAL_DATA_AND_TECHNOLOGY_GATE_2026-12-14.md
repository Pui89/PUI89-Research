# PUI89 Global Data Intake and Technology Exclusion Gate
**Effective:** 2026-12-14
**Scope:** All six PUI89 products, all 12 research topics, and the Shared AI Core.
**Status:** Governance implementation; this document does not grant approval to download, train, merge, or deploy.

## 1. Data geography is not technology origin
Real-world images, videos, datasets, and raw sensor records may be sourced from anywhere worldwide, including China. The location where data was captured, the publisher's country, and the country of the people depicted do not by themselves determine eligibility.
Every exact file, subset, or version must independently pass the rights, privacy, provenance, integrity, and intended-use gates below.

## 2. Prohibited China-origin or China-controlled technology
Do not use technology originating in, operated by, or controlled by a China-based entity in these categories:
- Hardware and physical equipment: cameras, sensors, processors, boards, robots, vehicles, communications modules, and components.
- Cloud and infrastructure: hosted compute, GPU services, cloud storage, managed infrastructure, and equivalent hosted services.
- AI technology: models, model weights, checkpoints, hosted model APIs, and equivalent model services.
If origin, ownership, operational control, or supply-chain provenance is unclear, mark **HOLD**. If China origin/control is verified for a prohibited category, mark **REJECT**. Do not infer origin solely from a dataset's capture location or publisher country.

## 3. Exact-file commercial-use gate
A dataset's public availability, research publication, repository visibility, or generic open-source label is not sufficient. For each exact file/subset/version, record evidence that expressly permits:
1. Commercial use;
2. AI/ML model training for commercial products;
3. Download, local storage, processing, and evaluation;
4. Any redistribution or derivative use that the proposed workflow requires.
Record the license/contract URL, version/date, applicable clauses, attribution obligations, restrictions, and evidence reviewer. If commercial model training rights are ambiguous, mark **HOLD**. If explicitly non-commercial or incompatible with PUI89 use and no separate commercial permission exists, mark **REJECT**.

## 4. Privacy, provenance, and integrity
Before approval, record source/publisher, original URL, capture geography if known, file identifiers, collection/version, consent or lawful basis where relevant, privacy restrictions, provenance chain, file format, byte size, and SHA-256 after download. Do not identify, track, profile, or infer sensitive attributes about people unless a separately approved lawful basis and purpose exists. Apply data minimization and access controls.

## 5. Mandatory state machine
Use only these states, in order where applicable:
DISCOVERED → RIGHTS_SCREENED → DOWNLOAD_APPROVED → DOWNLOADED → QUARANTINED → TEST_USE_APPROVED / TRAIN_USE_APPROVED → PREFLIGHT_PASSED → TRAINED → CHECKPOINT_VERIFIED → RUNTIME_TESTED → VALIDATED
- Approval is exact-file/subset/version and purpose-specific. Test approval does not imply training approval.
- Downloading does not imply rights approval.
- Quarantine is not permission to train.
- A stage may be reported only with recorded evidence and an artifact/reference.
- If a gate fails, stop progression and record HOLD or REJECT with the reason.

## 6. Annotation and evidence rules
No human annotation or manual labeling. Do not treat model-generated predictions or pseudo-labels as ground truth. Prefer deterministic rules, sensor measurements, geometry, physics, and independently verifiable metadata. Where independent reference evidence is insufficient, label the result **UNKNOWN** and do not claim ground-truth validation.

## 7. Resource and change controls
No Kaggle. No paid services, paid cloud GPU, or purchases. No unapproved GitHub Actions. Do not edit/merge the main branch or deploy without explicit Founder approval. Work may proceed on the authorized execution branch and Draft PRs only.

## 8. Required intake record fields
For every candidate, record:
- Product(s) and topic(s);
- Dataset name, publisher, source URL, exact file/subset/version;
- Capture geography (if known) separately from publisher country;
- License/contract and explicit commercial AI-training evidence;
- Privacy/consent and use restrictions;
- Hardware/cloud/model dependency and origin/control evidence;
- Decision: PASS, CONDITIONAL/HOLD, or REJECT;
- Approval purpose: test, train, or both;
- Download status, byte size, SHA-256, quarantine location;
- Preflight, training run, checkpoint, runtime-test, and validation evidence;
- Reviewer, review date, and unresolved risks.

## 9. Reporting rule
Report counts separately for discovered candidates, rights-screened candidates, approved exact files, downloaded files with verified hashes, quarantined files, test-approved files, train-approved files, completed training runs, verified checkpoints, runtime-tested models, and validated results. Never conflate candidate counts, product-topic applicability cells, model candidates, trained models, or research papers.