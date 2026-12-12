# PUI89 Intake → Annotation → Train → Run → Test → Evaluate Runbook v1.0
**Status:** Operational commands and gates. Real-data training is blocked until eligible files and task-specific trainers exist.

## A. Discover and access-check
- Record each source/release/version and each exact file/subset in the per-use rights JSONL.
- Metadata-only discovery is the default for scripts/internal_media_intake.py.
- Before any download, confirm the exact URL, file bytes, licence/permission, platform terms, contributor authority, privacy and zero-cost route.
- Exclude China-origin media, China-origin or China-controlled rights holders/beneficial owners, China-origin or China-controlled technology/dependencies, and China-based processing. Unknown origin/control is HOLD.
- Do not use scraping, access-control bypass, non-permitted automated access or unapproved external outreach.
- No large transfer without explicit approval; retain the existing PUI89 transfer cap and do not use paid storage/compute.

## B. Download and quarantine
1. Set the exact file/subset use record to DOWNLOAD-READY only after a human has verified lawful download permission and non-China origin/control.
2. Acquire the file through the permitted route; retain the original bytes read-only.
3. Compute SHA-256, byte size, source URL, access time and version; then record QUARANTINE.
4. Run the applicable quarantine integrity audit. Quarantine is not permission to annotate, test or train.

### Offline binary quarantine utility
The Wave 73 branch includes tools/intake/quarantine_binary.py. It is a local command-line utility, not a deployed network service or upload portal. Run only after the exact file has a lawful download/copy-retention evidence reference and verified non-China media origin, beneficial owner and processing country. Store the quarantine root outside the Git repository.

python tools/intake/quarantine_binary.py --source <local-file> --root <external-quarantine-root> --asset-id <unique-asset-id> --evidence-ref <rights-record> --media-origin-country <verified-country> --beneficial-owner-country <verified-country> --processing-country <verified-country>

The utility computes SHA-256, creates a read-only copy and receipt, refuses overwrite and does not extract archives. It deliberately records rights/privacy/training approval as false. A quarantine receipt is not TRAIN-READY and cannot start training.

Example rights check:
python tools/data_intake/validate_asset_use_rights.py --manifest datasets/intake-manifests/<per-use-records>.jsonl --out reports/intake/rights-check.json

## Current exact-file intake example
- INT-055-Coconutsfruits.jpg is one creator-declared original coconut photograph on Wikimedia Commons. The file page identifies Judgefloro, own work, CC0 1.0, and an original JPEG of 91,928 bytes.
- Per-use records are separate: download = DOWNLOAD-READY; annotate = HOLD; test = HOLD; train = HOLD.
- The direct binary transfer was attempted but did not complete in this environment. Therefore: **0 files acquired, 0 SHA-256 hashes recorded, 0 annotations, 0 training runs**. Do not count the source page or preview as an acquired image.
- The CC0 file is a one-image intake pilot only, not a representative coconut dataset or maturity ground truth. Visual/privacy inspection must occur after the exact original bytes are obtained.
- Any record whose capture origin or beneficial owner is China-linked or unknown is excluded from PUI89 intake under the Wave 73 policy, regardless of a permissive copyright licence.

## C. Rights by use
Create separate rows for each asset/subset and each intended use. Do not reuse one status across uses.
python tools/data_intake/validate_asset_use_rights.py --manifest <per-use-records>.jsonl --out <rights-report>.json

CC BY-SA, CC BY-ND and custom licences remain HOLD for derivative/training/evaluation use until exact-use review is recorded. CC BY-NC is REJECT for PUI89 commercial training/product use. A source paper's licence is not proof for media files.

## D. Annotation and preparation
- Only records with ANNOTATE-READY can be annotated or transformed.
- The current PUI89_P01_P12_ANNOTATION_SCHEMAS_V1.0.json defines 12 topic-level task archetypes across the six-product portfolio. The portfolio audit specifies 120 lower-level perception tasks (20 per product, 10 per topic); these are task specifications, not trained models. The 12-topic register is PUI89_12_Q1_TOPIC_ANNOTATION_SCHEMA_REGISTER_V1.0.json (two topics per product). Exact submitted Q1 titles were not recovered, so do not invent title wording or labels.
- The annotation validator accepts this P01–P12 schema and checks common provenance metadata.
python tools/data_intake/validate_annotations.py --annotations <annotations.jsonl> --schema docs/ai-training/PUI89_P01_P12_ANNOTATION_SCHEMAS_V1.0.json --out <annotation-validation.json>
python tools/data_intake/profile_annotation_coverage.py --annotations <annotations.jsonl> --schema docs/ai-training/PUI89_P01_P12_ANNOTATION_SCHEMAS_V1.0.json --out <coverage.json>
python tools/data_intake/compute_annotator_agreement.py --annotations <double-annotations.jsonl> --schema docs/ai-training/PUI89_P01_P12_ANNOTATION_SCHEMAS_V1.0.json --out <agreement.json>

Structural validity and class coverage are not visual correctness. Human QA/adjudication remains mandatory. Keep originals immutable; derived annotations/preprocessing have their own versions and parent hashes.

## E. Split and leakage audit
Create group-based splits by orchard/site/tree/session, building/room/session, robot mission, road route/day/vehicle or rider/session. Never split adjacent frames or correlated sequences across partitions.
python tools/training/grouped_split.py --manifest <files-and-group-ids.json> --out <split-plan.json> --seed pui89-v1
python research_tools/leakage_audit.py <split-manifest.csv> --output <leakage-report.json>

Inspect split counts and class/domain balance; freeze the test set before model selection.

## F. Per-file training preflight
The preflight requires all of:
- every training asset/subset record is TRAIN-READY for use_type=train;
- rights, commercial AI training, derivative permission, provenance, privacy, non-China origin/control and technology exclusion checks pass;
- human annotation QA is approved;
- train/validation/test assignments exist with no group leakage;
- an explicit approval record names the purpose/model/dataset version and covers every exact train asset/subset pair.
python tools/training/per_file_training_preflight.py --rights-manifest <per-use-records.jsonl> --annotation-review <human-annotation-review.json> --split-report <split-plan.json> --approval-record <founder-training-approval.json> --out <training-preflight.json>

A READY result is a handoff check only; the tool does not execute training. If any field is missing or any train-use record is not TRAIN-READY, training is blocked.

## G. Train, run, test and evaluate
- Use only a task-specific model adapter and legally cleared model/weights/dependencies that meet PUI89 technology-origin and commercial-use policy.
- The existing synthetic baseline is a plumbing smoke only; it is not an image/video perception model and is not a real-data run.
- For each real run, record model/weights version and hashes, code commit, dependency versions/licences/origin, dataset and annotation hashes, approved asset IDs, group splits, config, seed, compute environment, command, UTC timestamps, checkpoints/logs and metrics.
- Report train, validation and locked test separately. Never tune on test.
- Evaluate task metrics, class/domain slices, calibration, OOD/abstention, failure cases, robustness and resource use according to PUI89_P01_P12_REAL_DATA_EVALUATION_PROTOCOL_V1.0.md.
- Simulation, bench, controlled physical and field results are separate evidence tiers. Offline model scores do not prove physical product validation.

## H. Q1 evidence bundle
For each topic/run retain: exact source/release/file manifest; rights evidence and status by use; checksums; provenance; annotation guide and version; annotator agreement/adjudication; frozen splits and leakage audit; code/model/config hashes; run logs; metrics and confidence intervals; failure analysis; limitations; reproducible commands; reviewer and approval record.

## Current limitations
The portfolio has 12 current P01–P12 task archetypes, a 12-topic product mapping register (two topics per product), and 120 lower-level task specifications. The annotation validators/profiling/agreement tools, group split/leakage tooling and per-file rights/training preflight are present. The CPU baseline is limited to image classification and does not provide production trainers for all 12 tasks or 120 lower-level perception tasks. Real files must be lawfully acquired, screened and reviewed. No real-data training is to be claimed until task-specific adapters and TRAIN-READY assets exist.
