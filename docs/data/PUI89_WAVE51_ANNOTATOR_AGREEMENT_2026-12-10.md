# PUI89 Wave 51 — Inter-Annotator Agreement

Date: 2026-12-10  
Status: IMPLEMENTED IN DRAFT BRANCH; TESTS ADDED, NOT EXECUTED.

## Purpose
Compute pairwise Cohen's kappa for nominal labels assigned independently by annotators to the same asset and task. This supports human review of label consistency before dataset acceptance.

## Input
JSONL rows require `asset_id`, `task`, `annotator_id`, and `label`. Task names and labels must exist in the reviewed schema. Each annotator may provide at most one label per asset/task.

## Run
```bash
python tools/data_intake/compute_annotator_agreement.py --annotations double_labeled.jsonl --schema data/annotations/PUI89_LABEL_SCHEMA_TEMPLATE.json --out agreement_report.json --min-pairs 2
python -m unittest tests.test_annotator_agreement -v
```

## Interpretation
- Cohen's kappa is calculated separately for each annotator pair and task, using only assets labeled by both.
- Comparisons below the minimum overlap are marked `INSUFFICIENT_OVERLAP`, not scored.
- Disagreement records identify assets requiring adjudication.
- Kappa is sensitive to prevalence and sample size; it must not be treated as a standalone pass/fail threshold or proof of ground-truth correctness.
- This initial implementation supports nominal categorical labels; it does not calculate weighted kappa for ordinal labels or multi-label/box agreement.

## Governance
Agreement review and training approval always remain false. A human adjudicator must resolve disagreements under a documented protocol. Rights, provenance, privacy, visual correctness, representativeness and Founder approval remain separate gates. No real annotations or media were processed for this change. Tests are authored but not run. No training/evaluation, Actions, paid services, cloud compute, merge or deployment occurred.
