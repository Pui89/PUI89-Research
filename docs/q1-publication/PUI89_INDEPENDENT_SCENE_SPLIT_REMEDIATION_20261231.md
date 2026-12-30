# PUI89 — Independent Scene Split Remediation

**Date:** 2026-12-31  
**Branch:** `gpt/parallel-12topic-runner-20261230`  
**Scope:** C01–M02 synthetic record identity and holdout split semantics.

## Finding

The previous generator used the field name `sequence_id` while assigning a unique identifier to every independently sampled synthetic record. The generator did not create temporally linked multi-frame sequences. The previous runner warning correctly acknowledged that the generated groups were one-record groups, but the field name and split label were misleading.

## Change implemented

- Replaced the generated `sequence_id` field with `scene_id`.
- Each independently sampled record now carries a deterministic unique scene ID: `{topic}-scene-{seed}-{sample_index}`.
- Structural validation requires a non-empty `scene_id` and rejects duplicate scene IDs.
- The all-topic runner assigns train/validation/test splits by `scene_id`, checks group isolation using the same key, and reports `sha256_independent_scene_id_group_70_15_15`.
- The runner warning now explicitly states the scope: one independently sampled scene per record. It does not claim multi-frame sequence, site/route/device holdout, distribution-shift evaluation, or physical validation.
- Updated runner and generator tests; added a regression test that duplicate scene IDs fail structural validation.

## Verification status

- Source and test edits were committed to the PR branch and read back from GitHub.
- Python compilation and tests for this new head: **NOT RUN** in GPT runtime.
- GitHub Actions runs for the new head: **NOT FOUND** at the time of this record. The available GitHub connector in this session exposes run inspection and rerun actions but no workflow-dispatch action. The PR workflow is configured for pull-request events, but no run was returned for the new head.
- No PASS is claimed for this remediation until the exact head is executed and logs are retained.

## Scientific interpretation

The corrected split is an independent synthetic-scene split because the generator produces one independently sampled scenario per record. It is still not evidence of generalization to unseen sites, devices, routes, environments, or real-world data. Synthetic-only metrics remain exploratory. M02 remains blocked by its target/input derivability gate.

## Release decision

**HOLD — pending exact-head runtime tests and a fresh five-seed evidence bundle.** PR #446 remains Draft/Open/unmerged. No force-push, rebase, or merge was performed.
