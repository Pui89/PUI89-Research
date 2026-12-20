# PUI89 Maximum-Speed Build — Canonical Registry and Generator Alignment (Batch 03)

**Date:** 20 December 2026  
**Branch:** `feat/canonical-12-topic-registry-sync-20261220`  
**Base:** `main`  
**Scope:** runtime topic registry mirror, canonical identity tests and synthetic-generator documentation.

## Implemented in source

1. Replaced stale `src/pui89_core/topics.py` entries with the exact 12 canonical topic IDs, product names and working titles from the 19 December 2026 canonical registry.
2. Aligned topic targets and ground-truth source descriptions with the current topic-specific generator outputs.
3. Added `tests/test_topic_registry.py` to enforce all 12 IDs, exact product/title mapping, the thermal-only N02 scope, case-insensitive lookup and fail-closed handling of unknown IDs.
4. Rewrote the synthetic-generator contract to describe the current 12 generator implementations and their limits, including UNKNOWN behavior, label policy, evidence separation and local commands.

## Current portfolio implementation baseline

The main branch already contains topic-specific synthetic generator source and focused invariant tests for all 12 topics. The preceding implementation batches added or strengthened C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01 and M02. Batch 03 removes a stale Python topic registry that contradicted the current canonical IDs and titles.

## Verification

- Source changes in this branch: **IMPLEMENTED**.
- New tests: **ADDED; NOT EXECUTED**.
- Existing topic generator tests: **PRESENT; NOT EXECUTED** in this batch.
- Dataset generation: **NOT RUN**.
- Model training: **NOT STARTED**.
- Novelty: **HOLD** for all 12 until claim-level literature and patent review is complete.
- Dataset rights: **NOT YET VERIFIED** for external assets.
- Physical validation: **NOT STARTED**.
- Q1 journal selection/submission: **NOT READY**; current quartiles and all mandatory fees must be rechecked at submission time.

## Safety and cost controls

No human annotation, manual label correction or AI pseudo-labels. Unsupported targets remain UNKNOWN. No paid API/cloud/GPU/service, Kaggle, purchase, GitHub Actions run, Codespaces session, merge or deployment was initiated by this batch.

## Remaining scientific work

- Execute local tests and archive complete stdout/stderr, environment and commit hash.
- Run deterministic generation and validation for all 12 topics; archive JSONL and SHA-256 manifests.
- Strengthen simulator assumptions, calibration and physical plausibility topic by topic.
- Freeze group-aware splits, baselines, ablations, robustness, uncertainty and statistical analysis plans.
- Complete claim-level literature and patent screening before any Novelty PASS.
- Admit external data only after file-level rights, provenance, privacy and hash checks.
