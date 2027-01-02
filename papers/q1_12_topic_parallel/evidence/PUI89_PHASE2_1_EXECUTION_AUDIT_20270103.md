# PUI89 Phase 2.1 — Execution and Evidence Audit

**Audit date:** 2027-01-03  
**Repository:** `Pui89/PUI89-Research`  
**Branch:** `gpt/q1-first-H02-N01-full-execution-20270102`  
**PR:** #451 — OPEN / DRAFT / UNMERGED  
**Baseline HEAD at audit start:** `1661db15ba39f64701cf32250c1ddca62fff896b`  
**Disposition:** PARTIAL EXECUTION / SCIENTIFIC HOLD  
**AI policy:** GPT only; no external AI services used.

## 1. Scope and provenance

The canonical 12-topic registry remains authoritative for topic IDs, titles, scope and primary synthetic-rule ground truth. The cross-paper protocol `papers/q1_12_topic_parallel/EXPERIMENTAL_PROTOCOL.md` states that all 12 canonical topics use deterministic synthetic-rule GT derived from explicit rules, simulator state or physics and independently recomputed. AI predictions and unverified pseudo-labels are prohibited as GT.

Human annotation, expert taxonomy certification, real imagery/video, field trials and physical experiments are not universal prerequisites for a paper whose claims remain inside a tested synthetic envelope. Such evidence is required when claims extend to real-world, physical or product performance; it must not be imposed as a blanket gate on all synthetic-method papers.

This audit continues the current branch. It does not restart Phase 2 or treat evidence from older commits as current-HEAD execution.

## 2. Exact-HEAD workflow evidence available before the H02 corrections

The following successful workflows were verified on PR source HEAD `30262028b6f91812952d12c7cea2aa0cd0f75d68`:

- H02 priority workflow [#53334243366](https://github.com/Pui89/PUI89-Research/actions/runs/53334243366), SUCCESS. Its report records the GitHub pull-request synthetic merge commit `95366ef55632b3d6dbfdd75a5bbb2880cc9fdf58`.
- Document build workflow [#53334243495](https://github.com/Pui89/PUI89-Research/actions/runs/53334243495), SUCCESS.

These runs predate the H02 manuscript/reviewer/source-metadata corrections recorded below. They do not verify those subsequent changes and do not constitute an all-12 experiment run.

## 3. H02 ten-seed artifact verification

- Artifact: `pui89-h02-ten-seed-priority-evidence`, ID `18479554130`.
- GitHub ZIP SHA-256: `019b9fecdb28257b0005f22f5a774949856d6227b519da6dd8cb0f8e09bf04d5`.
- Independently recomputed outer ZIP SHA-256: MATCH.
- Internal `SHA256SUMS.json`: **31/31 files verified**, zero mismatches.
- Ten deterministic seeds; 3,600 records per seed; 36,000 records total.
- All ten seed runs completed with `PASS_SYNTHETIC_EXECUTION_ONLY`.
- All ten seed-level permutation negative-control gates passed.
- Ten seed datasets, manifests and seed reports are byte-identical to the preceding exact-HEAD run #53332431646. Only the top-level execution report differs because the recorded synthetic merge commit changed. This is a deterministic reproducibility recheck, not an independent scientific replication.

### Recomputed seed-level results

| Measure | Mean | Sample SD | 95% seed-level t interval |
|---|---:|---:|---:|
| Nearest-centroid accuracy | 85.96% | 1.38 pp | 84.97–86.94% |
| Nearest-centroid macro-F1 | 85.35% | 1.46 pp | 84.30–86.39% |
| Gaussian Naive Bayes accuracy | 82.60% | 1.13 pp | 81.79–83.41% |
| Majority-class accuracy | 61.87% | 1.63 pp | 60.70–63.03% |
| Deterministic evidence-rule KNOWN coverage | 27.41% | 0.66 pp | 26.94–27.88% |

The evidence rule therefore returned approximately 27.41% KNOWN and 72.59% UNKNOWN. The H02 artifact itself records `scientific_gate=HOLD`, `journal_readiness=NOT_ESTABLISHED`, and no physical or real-world validation.

### Important estimand correction

The H02 source implementation uses simulator-only `ground_truth.evaluation_reference.latent_hazard_present` as a separate binary supervised target for both KNOWN and UNKNOWN evidence-state rows. The target is excluded from model inputs. The deterministic three-state evidence rule is a separate output with its own coverage. Thus the classical model's binary accuracy is not an end-to-end learned three-state home-hazard result.

The existing tests `test_supervised_hazard_target_uses_latent_truth_even_when_evidence_unknown` and `test_latent_hazard_ground_truth_is_not_in_model_feature_vector` assert this target/input separation. Those tests were inspected but were **not rerun after the documentation/source-metadata changes in this Phase 2.1 execution**.

## 4. H02 corrections committed on the continuing branch

The following changes were committed and read back from the branch:

1. `papers/q1_12_topic_parallel/H02.md` — corrected the false statement that the learned baseline is trained/evaluated only on KNOWN records; clarified the binary latent-hazard estimand, UNKNOWN-row inclusion, single-generator dependence and current run provenance. Commit: `c37fadefdad22ad729a9b93e767a908667fa1279`.
2. `papers/q1_12_topic_parallel/reviewer_reports/H02_REVIEW.md` — distinguished direct target leakage from generator-level dependence and separated binary latent-hazard prediction from the three-state evidence rule. Commit: `489088bd3b31fef2b9909f34db777f2c2b2d54c0`.
3. `research_tools/integrated_synthetic_baseline.py` — corrected the module description and generated-report limitation so they no longer incorrectly generalize the UNKNOWN-label rule to H02. No model algorithm, labels, features, split or estimand was changed. Commit: `32b14b39202644c724d44395c8bd457a6f42a4ce`.
4. `papers/q1_12_topic_parallel/evidence/H02_LATENT_HAZARD_TARGET_REPAIR_20270102.md` — added exact-HEAD recheck provenance, independent hash verification and seed-level summary. Commit: `0c83a0c19e7bd6896f109b79d8fd0f565129eef1`.

All four files were read back at current HEAD `1661db15ba39f64701cf32250c1ddca62fff896b`; their expected corrected content was present. The changes above are not represented as test-passed because no post-change test run was performed.

## 5. Twelve-paper document artifact audit

Document build [#53334243495](https://github.com/Pui89/PUI89-Research/actions/runs/53334243495) ran on PR source HEAD `30262028b6f91812952c7cea2aa0cd0f75d68`.

- Artifact ID: `18480945116`.
- Outer artifact ZIP SHA-256: `eafe2c01574ba35cc8df1482b5a75f70e0e30798a723394afcdf23e453b10f91`.
- Inner consolidated release ZIP SHA-256: `bc337a3eb6af1ea2a03e4d3e49640a0ae21e8d4f5772ab0ed8035b9221778b62`.
- Inner ZIP: 309 entries; ZIP integrity test PASS; 12 PDF, 12 DOCX and 102 Markdown files.
- Internal SHA-256 manifest: **308/308 entries verified**, zero mismatches.
- Internal generic A4 PDF page counts: C01 7; C02 8; S01 6; S02 7; H01 6; H02 7; N01 6; N02 6; V01 6; V02 6; M01 6; M02 6. All are within the internal eight-page ceiling.
- A contact-sheet visual pass covered all **77 rendered pages**. No obvious clipping or page-overlap defect was visible at contact-sheet scale. This is not high-resolution verification of every equation, table cell, citation, or journal-specific typesetting.

**Staleness warning:** this build was produced before the later H02 manuscript/reviewer/source-metadata updates and before subsequent C01/N01 advisor-review updates. Its DOCX/PDF and review package must not be described as synchronized to current HEAD. Rebuild only after the current manuscript/reviewer changes are ready for a consolidated release.

## 6. Current portfolio disposition already recorded on this branch

The existing Phase 5 advisor-review register classifies:
- C01: ADVISOR-READY WITH DISCLOSED LIMITATIONS — advisor critique only.
- C02, S01, S02, H01, H02, N01, V01, V02, M01, M02: MAJOR REVISION.
- N02: PROPOSED / DOCUMENTED ONLY.
- G1 novelty clearance: 0/12 established.
- Q1 journal-specific submission-ready: 0/12 established.

This is an advisor-review classification, not journal readiness. The register's C01/C02/N01 reviews and the H02 corrections are additive work on the continuing branch; do not recreate them.

## 7. Work not completed in this Phase 2.1 pass

- Fresh all-12 ten-seed experiments on current HEAD `1661db15ba39f64701cf32250c1ddca62fff896b`: **NOT RUN / NOT VERIFIED**.
- S01, S02, N01, M01, C01, C02, H01, N02, V01, V02 and M02 new experiment executions on current HEAD: **NOT RUN / NOT VERIFIED**.
- H02 post-correction test execution: **NOT RUN**.
- Independent H02 per-sensor, naive OR and sensor-majority baselines and complete risk–coverage analysis: **OPEN**.
- Independent-generator / mechanism-transfer tests: **OPEN**.
- Complete DOI/source-to-claim/retraction audit and novelty/patent clearance: **OPEN**.
- Journal-specific author instructions, page limits, indexing year/category and mandatory-fee checks: **OPEN**.
- Independent human advisor review: **PENDING**.
- Physical/field validation: **NOT PERFORMED**; not a universal prerequisite for synthetic-only claims, but required before claims of physical or real-world performance.

No new GitHub Actions workflow was launched in this pass. The remaining Actions quota could not be verified through the available read endpoints. No local Windows repository checkout was mounted in the execution runtime, so no claim is made that the user's local CPU environment ran the full source suite.

## 8. Fail-closed disposition

**Phase 2.1: PARTIAL / HOLD.**

The H02 estimand/reporting inconsistency has been corrected in source documentation, manuscript and reviewer report, and its existing exact-HEAD artifact has been independently rechecked. The 12-paper build artifact has integrity and page-count evidence but is stale relative to later branch edits.

No claim is made for all-12 experiment completion, Evidence-Complete, G6 Complete, novelty confirmation, physical validation, or Q1 Submission-Ready. PR #451 remains OPEN / DRAFT / UNMERGED. No publication or merge was authorized.
