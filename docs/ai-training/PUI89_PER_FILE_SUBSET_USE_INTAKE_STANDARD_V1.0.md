# PUI89 Per-file, Per-subset, Per-use Intake Standard v1.0
**Status:** Policy and automated declaration validator implemented. No dataset is cleared by this document.

## Governing unit
The independently reviewable unit is **asset/file × subset × purpose/use**. The current P01–P12 schemas define 12 topic-level task archetypes across six products (two topics per product). The portfolio audit also specifies 120 lower-level perception tasks (20 per product, 10 per topic). Exact submitted Q1 title wording was not recovered; the 12-topic register preserves provisional task mappings without inventing titles. One JSONL record is required for each asset_id × subset_id × use_type. Rights for one image do not transfer to another image, video, annotation, modality, mirror, subset, release or use. Track access, download, quarantine, annotate, test, train, publish and redistribute separately.

## New Intake Pipeline
1. **DISCOVER** — global search, including unlabelled images/video, raw media, sensor logs and metadata.
2. **ACCESS CHECK** — verify lawful access and download, platform terms, rate limits and authentication. No bypass, circumvention or prohibited scraping.
3. **QUARANTINE** — only lawfully acquired files enter isolated read-only storage; preserve original bytes, checksum, source, acquisition time and provenance. Quarantine is not annotation/training permission.
4. **RIGHTS & PRIVACY GATE** — per file/subset/use: commercial use, AI training, evaluation, annotation/derivatives, publication, redistribution, retention, privacy/consent and third-party rights.
5. **ANNOTATE & PREPARE** — only with explicit annotation/derivative permission. Version labels, timestamps, calibration, units, coordinate frames, annotator, guide and QA. Preserve raw originals.
6. **TRAIN-READY APPROVAL** — approve only exact files/subsets and exact training purpose. No inherited approval.
7. **TRAIN → RUN → TEST → EVALUATE** — freeze dataset/code/model/config, grouped splits and locked test; log metrics, slices, failures and reproducibility. TEST-ONLY files cannot be used for gradient updates, pretraining, tuning or model selection.
8. **Q1 EVIDENCE** — provenance, rights, annotation protocol, agreement, splits, leakage checks, model card, logs, hashes and reproducible commands.

## Statuses (assigned independently per use)
| Status | Meaning | Permitted action |
|---|---|---|
| FREE-ACCESS-ONLY | View/access is lawful; reuse rights not established | Discover/access only; download only if separately allowed; no reuse |
| DOWNLOAD-READY | Lawful download is approved for this exact file/subset | Download within approved size/route limits, then hash and quarantine |
| QUARANTINE | File acquired lawfully; rights/use review pending | Isolated storage, hashing, inventory and non-substantive integrity checks |
| ANNOTATE-READY | Exact annotation/derivative permission confirmed | Annotate/prepare only within approved scope |
| TEST-ONLY | Explicit evaluation permission; no training permission | Locked evaluation only; no tuning/model selection |
| TRAIN-READY | Commercial AI-training rights and required derivative rights confirmed, privacy/provenance/technology checks pass | Approved training purpose only |
| HOLD | Missing, ambiguous or conflicting evidence | No reuse until resolved |
| REJECT | Unlawful access, incompatible rights or unmitigable risk | Do not use; dispose of copies as required |

A single asset can have different statuses by purpose. Never use one overall dataset status to imply all files and use types are cleared.

## Licence handling
- **CC BY:** verify attribution, exact file scope and permission for commercial AI training/derivatives.
- **CC BY:** verify attribution, exact file scope, contributor authority and rights for each intended use; do not infer that a landing-page licence covers every bundled component.
- **CC BY-SA:** assess separately. Commercial use may be possible, but ShareAlike obligations for annotations, adaptations, datasets and model derivatives require documented exact-use review.
- **CC BY-NC:** reject for PUI89 commercial annotation, evaluation, training, publication or product use. Lawful access/download does not grant commercial reuse.
- **CC BY-ND:** assess separately from SA and NC. Do not assume annotation, adaptation or model training is permitted; require documented exact-use review for derivative-producing actions. Non-derivative evaluation may be reviewed independently.
- **CC BY-NC-SA / combinations:** apply each relevant restriction independently; NC remains incompatible with PUI89 commercial reuse.
- **Custom/other:** HOLD until rights-holder authority, exact files, use scope, retention and derivative/model terms are documented.
- The validator distinguishes CC-BY, CC-BY-SA, CC-BY-NC, CC-BY-ND, CC-BY-NC-SA, CC0, CUSTOM and OTHER; these are not interchangeable legal permissions.
- Public domain/CC0 still requires authenticity, third-party content, privacy and provenance checks.
Paper licences do not automatically cover media files; image rights do not automatically cover video or sensor streams.

## Origin and technology
No country-origin restriction applies to real-world media/data if access and intended use are lawful and rights-cleared. China-origin media may be considered as data. This does not permit China-origin/controlled AI models/weights, software/tools, hardware/sensors/robots, cloud/compute or required dependencies. Record media origin separately from technology origin/control and processing country.

## Annotation and evidence
Raw originals are immutable; derivatives receive new IDs and parent hashes. Unlabelled data can be annotated only after annotation rights PASS. Record ontology/schema, annotator pseudonym, timestamps/frame intervals, coordinate frame, units, calibration, uncertainty and unknown/not-visible states. Double-annotate ambiguous/safety-critical samples, calculate agreement and adjudicate. Split by capture group/site/session/route/date; prevent adjacent frames and correlated sequences crossing splits.

## Run record
Record run ID, product/topic, exact asset IDs, manifest/dataset hashes, annotation version, split IDs, model/weights/source, code commit, dependency licences/origin, config, seed, environment, compute, command, UTC start/end, logs, checkpoints, metrics, per-class/domain slices, failures and reviewer. Keep TEST locked; report train/validation/test separately.

## Execution boundary
Repository already includes annotation structure validation, coverage profiling, annotator agreement, grouped split/leakage checks, training preflight and synthetic P01–P12 smoke. The new validator enforces use-specific status declarations. The per-file training preflight additionally requires human annotation QA, group-separated train/validation/test splits and an explicit approval record covering every exact train asset/subset pair; it never launches a trainer. Passing it is not legal approval. Real-data training remains blocked until exact assets pass rights/privacy/provenance/annotation/split gates and receive explicit approval.
