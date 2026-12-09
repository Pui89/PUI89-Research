# PUI89 Wave 61 — Dataset Readiness Gate
**Date:** 2026-12-10  
**Status:** IMPLEMENTED IN FEATURE BRANCH; NOT EXECUTED

## Purpose
Combine four independently generated artefacts into one fail-closed decision report:
1. Intake manifest (rights, commercial ML, provenance, privacy, training-approval flags and file inventory).
2. Annotation coverage profile (valid records and per-task class counts).
3. Annotator agreement report (pairwise nominal-label Cohen's kappa).
4. Grouped split plan (train, validation and test group IDs).

## Output states
- `BLOCKED`: one or more machine-checkable gates failed or required evidence is absent.
- `READY_FOR_HUMAN_REVIEW`: machine-checkable checks passed; a qualified human must still review the underlying evidence.

The tool can **never** grant training approval. It does not require a prior `training_approved: true` flag to reach human review, because that would create a circular gate. Output `training_approved` is hard-coded false. Human approval must occur separately after review and does not authenticate itself merely by appearing in a manifest.

## Default thresholds
- At least 2 annotations per declared class.
- Pairwise nominal Cohen's kappa at least 0.60.
- No group overlap between train, validation and test.
- Non-empty intake inventory and annotation report; zero structural/profile/agreement errors.

Thresholds are configurable. They are screening defaults, not universal scientific standards. Kappa is sensitive to prevalence and class imbalance; inspect raw agreement, disagreements, class counts and confidence intervals in a separate human review. The current agreement tool supports nominal labels only, not weighted ordinal agreement, boxes, masks or multilabel tasks.

## Run
```bash
python tools/data_intake/dataset_readiness_gate.py \
  --manifest intake_manifest.json \
  --coverage annotation_coverage.json \
  --agreement annotator_agreement.json \
  --splits grouped_splits.json \
  --out readiness_report.json
```

Expected grouped split JSON:
```json
{
  "partitions": {
    "train": ["field_run_01", "field_run_02"],
    "validation": ["field_run_03"],
    "test": ["field_run_04"]
  }
}
```

## Important limits
- Does not download, extract, decode, inspect or upload media.
- Does not independently verify a licence, consent, provenance, commercial ML rights or reviewer identity.
- Does not determine whether annotations are visually correct or representative.
- Does not verify split membership against raw asset metadata; it checks only the supplied group-ID lists for overlap.
- Does not train, test, validate or evaluate any model.
- Does not authorize a product deployment or Q1 publication claim.

## Current PUI89 evidence status
No claim is made that real image/video datasets have been ingested or passed this gate. The gate and tests are authored only; tests have not been executed. All dataset candidates remain subject to their own source-specific rights, privacy, provenance and task-fit review. China-origin raw data may be considered under the current PUI89 exception, but China-origin/controlled models, cloud services and hardware remain excluded.

## Review
Draft PR only. No merge, default-branch change, GitHub Actions, paid service, purchase or cloud GPU use. Founder review is required before any merge or training approval.
