# PUI89 Canonical 12-Topic Cross-Repository Alignment Audit

**Date:** 20 December 2026  
**Branch:** implementation/canonical-12-topic-alignment-20261220  
**Status:** IMPLEMENTED IN BRANCH / STATIC STRUCTURAL CHECKS PASSED

## Authority and invariants
- Canonical topic IDs: C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01, M02.
- Canonical title, product owner, scope, automatic ground truth and boundary are controlled by the canonical 12-topic registry.
- Six products remain the portfolio scope. Shared AI Core is infrastructure, not a seventh product.
- 72 product-by-topic workstream slots remain infrastructure mappings; they do not create additional research topics or change canonical topic ownership.
- N02 remains PROPOSED / DOCUMENTED and NOVELTY HOLD.

## Changes in this tranche
1. Updated portfolio_12x6.json titles and topic scope from the canonical registry; retained 72 infrastructure slots and marked cross-product mappings for adaptation review.
2. Migrated model_registry.json workstream topic IDs from legacy P01-P12 to canonical C01-M02 and recorded the canonical topic owner.
3. Updated Tiny AI mode registry active topic count to 12 and synchronized no-human-annotation / no-pseudo-label controls.
4. Added canonical topic and synthetic-GT policy references to Q1 submission dossiers.
5. Updated pipeline routing keys to canonical IDs.
6. Replaced legacy task contracts with 12 canonical task contracts and topic-specific modalities, metrics and outputs.
7. Added a canonical C01-M02 synthetic ground-truth schema and rebuilt its register.
8. Marked the old P01-P12 human-annotation schema DEPRECATED_DO_NOT_USE_FOR_ACTIVE_RESEARCH.
9. Replaced the annotation validator so it rejects human/pseudo-label provenance and requires deterministic GT provenance and UNKNOWN reasons.

## Evidence and limitations
- File changes are committed to this branch only.
- Static consistency checks must confirm exact 12-ID coverage, 72 infrastructure mappings, canonical titles and owner mapping.
- No GitHub Actions, tests, training, dataset download, checkpoint generation, merge or deployment was run.
- The schema and validator are source changes, not proof that a dataset has been admitted or that training has occurred.
- No novelty clearance is claimed; all topics remain subject to their documented evidence gates.

## Static structural check results
- PASS: canonical ID sequence appears in the portfolio, Q1 dossier and synthetic-GT schema/register.
- PASS: portfolio and model registry each contain 72 workstream slots.
- PASS: all 72 slots use only canonical C01-M02 topic IDs.
- PASS: Tiny AI Mode registry reports 12 active research topics.
- PASS: task registry defines all 12 canonical task IDs.
- PASS: pipeline routing contains canonical IDs and no legacy P01-P12 routing keys.
- PASS: legacy P01-P12 annotation schema is explicitly deprecated.
- PASS: legacy annotation test was removed and canonical alignment test added.
- NOT RUN: Python unit tests, GitHub Actions, model training and runtime validation.
