# PUI89 Run 28 — Scene Split and Five-Seed Verification

**Date:** 2026-12-31  
**Repository:** `Pui89/PUI89-Research`  
**Branch:** `gpt/parallel-12topic-runner-20261230`  
**Verified head:** `4d6960deb7460fe5a37fba8365625e6662f00174`  
**GitHub Actions:** [Run #52816405176](https://github.com/Pui89/PUI89-Research/actions/runs/52816405176)  
**Artifact:** `pui89-five-seed-all-12-synthetic-evidence` (artifact ID `18267677604`)

## 1. Failure found and corrected

Run #27 (`52816255292`, head `486da78865c192f9fc8a92703615533c4000f900`) failed in the regression test `test_records_from_same_scene_never_cross_splits`. The test fixture mistakenly assigned `scene-a` to record r1 and `session-a` to r2 while asserting that they share a split. This was a fixture inconsistency, not a failure of the grouping implementation.

Corrected r2 to use `scene-a`, committed as `4d6960deb7460fe5a37fba8365625e6662f00174`. Run #28 then passed the same-scene split test and the complete configured pipeline.

## 2. Run #28 execution

- Workflow result: **SUCCESS**
- Configuration and dossier validators: passed
- Unit/contract test groups: 34 tests total, all passed (group counts: 5 + 5 + 2 + 8 + 7 + 7)
- Five canonical seeds completed: 8901, 18901, 28901, 38901, 48901
- 12 topics × 1,200 records × 5 seeds = **72,000 synthetic records**
- Artifact uploaded successfully; size 35,065,416 bytes
- Artifact SHA-256: `4a41654b2f4c229de15e3f481ba1c1a8193c46e83577a0c182e91c0793aab818`

## 3. Independent artifact audit performed after download

A separate local audit of the downloaded ZIP verified:
- All 5 per-seed summaries report 12 topics and 1,200 requested records/topic.
- All 60 JSONL files contain exactly 1,200 records.
- All 60 JSONL SHA-256 values match both the per-topic manifest `sha256_jsonl` and the seed portfolio summary `dataset_sha256`.
- Every record has a non-empty `scene_id`; no duplicate scene IDs were found within any topic/seed dataset.
- Structural and semantic validation report PASS for all 60 topic/seed datasets.
- Total verified records: 72,000.
- Audit errors: **0**.

## 4. Experiment results and gates

- Portfolio artifact integrity: **PASS** (5/5 seeds).
- Portfolio experiment status: **PARTIAL** (5/5 seeds), with 11 topic experiments passed per seed and M02 blocked per seed.
- M02 remains blocked because the anomaly residual label is directly computable from exposed yaw/reference inputs while the dynamics are simplified. No M02 model was trained or scored.
- The 11 other topics have scored synthetic holdouts for all five seeds.

Mean synthetic test metrics across five seeds:

| Topic | Accuracy mean | Accuracy sample SD | Macro-F1 mean | Macro-F1 sample SD |
|---|---:|---:|---:|---:|
| C01 | 0.8218 | 0.0300 | 0.6822 | 0.0572 |
| C02 | 0.9328 | 0.0168 | 0.9153 | 0.0229 |
| H01 | 1.0000 | 0.0000 | 1.0000 | 0.0000 |
| H02 | 0.7940 | 0.0468 | 0.6788 | 0.0585 |
| M01 | 0.8286 | 0.0654 | 0.6792 | 0.1048 |
| M02 | NOT SCORED | — | NOT SCORED | — |
| N01 | 0.7943 | 0.0340 | 0.7923 | 0.0332 |
| N02 | 0.2487 | 0.0300 | 0.2341 | 0.0212 |
| S01 | 0.8414 | 0.0276 | 0.6964 | 0.0487 |
| S02 | 0.6672 | 0.0584 | 0.6655 | 0.0511 |
| V01 | 0.7982 | 0.0254 | 0.7126 | 0.0152 |
| V02 | 0.9896 | 0.0148 | 0.9893 | 0.0151 |

## 5. Interpretation and limits

These are synthetic-only nearest-centroid baseline results. The independent-scene split groups records by deterministic scene IDs; this generator currently creates one independently sampled scene per record. It does not establish generalization to unseen sites, devices, routes, environmental distributions, or real-world data.

H01's perfect scores require a shortcut-learning / scenario-complexity audit before interpretation. N02's low scores require investigation of class separability, features, and simulator design. No metric is evidence of real-world performance.

No physical validation, independent real-data validation, patent/novelty clearance, data-rights approval, product safety certification, or journal acceptance is claimed. **Q1 submission readiness remains HOLD.**

## 6. Release decision

- Code/test gate for this exact head: **PASS**
- Five-seed artifact integrity gate: **PASS**
- Scientific portfolio gate: **PARTIAL**
- M02: **BLOCKED**
- Q1 submission readiness: **HOLD**
- PR #446: Draft/Open/Unmerged; do not merge until branch integration and remaining scientific evidence reviews are completed.
