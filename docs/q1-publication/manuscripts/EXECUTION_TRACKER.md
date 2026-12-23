# PUI89 January 2027 — 12-Topic Manuscript and Evidence Tracker

| Topic | Draft file | Draft foundation | Generator/test run | Dataset + SHA-256 | Audit PASS | Baseline | Robustness/statistics | Literature/novelty | Submission gate |
|---|---|---|---|---|---|---|---|---|---|
| C01 | [Draft](C01_FULL_PAPER_DRAFT_V0.1.md) | CREATED | NOT RUN | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT RUN | NOT CLEARED | HOLD |
| C02 | [Draft](C02_FULL_PAPER_DRAFT_V0.1.md) | CREATED | NOT RUN | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT RUN | NOT CLEARED | HOLD |
| S01 | [Draft](S01_FULL_PAPER_DRAFT_V0.1.md) | CREATED | NOT RUN | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT RUN | NOT CLEARED | HOLD |
| S02 | [Draft](S02_FULL_PAPER_DRAFT_V0.1.md) | CREATED | NOT RUN | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT RUN | NOT CLEARED | HOLD |
| H01 | [Draft](H01_FULL_PAPER_DRAFT_V0.1.md) | CREATED | NOT RUN | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT RUN | NOT CLEARED | HOLD |
| H02 | [Draft](H02_FULL_PAPER_DRAFT_V0.1.md) | CREATED | NOT RUN | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT RUN | NOT CLEARED | HOLD |
| N01 | [Draft](N01_FULL_PAPER_DRAFT_V0.1.md) | CREATED | NOT RUN | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT RUN | NOT CLEARED | HOLD |
| N02 | [Draft](N02_FULL_PAPER_DRAFT_V0.1.md) | CREATED | NOT RUN | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT RUN | HOLD | HOLD |
| V01 | [Draft](V01_FULL_PAPER_DRAFT_V0.1.md) | CREATED | NOT RUN | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT RUN | NOT CLEARED | HOLD |
| V02 | [Draft](V02_FULL_PAPER_DRAFT_V0.1.md) | CREATED | NOT RUN | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT RUN | NOT CLEARED | HOLD |
| M01 | [Draft](M01_FULL_PAPER_DRAFT_V0.1.md) | CREATED | NOT RUN | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT RUN | NOT CLEARED | HOLD |
| M02 | [Draft](M02_FULL_PAPER_DRAFT_V0.1.md) | CREATED | NOT RUN | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT RUN | NOT CLEARED | HOLD |

**Additional implementation notes (2026-12-23):**
- **Remote static content review (2026-12-23): PASS 12/12** for canonical manuscript title/product alignment, required full-paper headings, explicit no-results state and current generator-boundary disclosure.
- **Remote static experiment-contract review (2026-12-23): PASS 12/12** for required sections, no-human/no-manual/no-pseudo/no-model-GT flags, group-disjoint split, sealed test, rights/provenance gate and separate physical-evidence boundary; N02 remains HOLD.
- These are source-content inspections, **not execution of the Python validators or tests**. The new QA script and regression test remain NOT RUN in this session.
- M01 and M02 YAML were aligned with the current experiment contract: exact false flags for human/manual/pseudo/model-derived labels, GROUP_DISJOINT split, sealed test, asset rights/provenance and separate physical-evidence gate.
- Local environment preflight now checks Python >=3.10, matching `pyproject.toml`.
- Added `research_tools/check_12topic_manuscript_readiness.py` and `tests/test_12topic_manuscript_readiness.py`; not executed in this session.
- Current generator output is structured procedural JSON only; it does not create rendered RGB/video, CAD/mesh or physical sensor captures. The 12 manuscript drafts disclose this boundary.

- Added a post-run independent persisted-artifact verification stage to the January programme orchestrator. It checks all 12 manifest entries and record counts, each topic JSONL SHA-256, audit status/count, 72-cell matrix shape, and every file/size/SHA-256 listed in the pipeline execution report. This is source-implemented but **NOT YET EXECUTED OR TESTED**; dataset, audit, baseline and submission statuses remain NOT RUN / HOLD.

**Rule:** Update a cell only when its evidence artifact exists, is inspectable, and supports the status. Draft creation does not advance implementation, dataset, audit, training, testing, validation or submission gates.
