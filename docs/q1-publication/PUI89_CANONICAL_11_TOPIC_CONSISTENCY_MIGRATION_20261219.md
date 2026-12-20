> **SUPERSEDED (19 December 2026):** This 11-topic registry/migration record is retained for historical traceability only. The proposed successor is [PUI89 Canonical 12-Topic Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md). The proposed N02 replacement is a thermal-model residual research topic; it remains NOVELTY HOLD and is not evidence of implementation or validation.

# PUI89 Canonical 11-Topic Consistency Migration

**Date:** 19 December 2026  
**Status:** DOCUMENTED / IMPLEMENTED ON REVIEW BRANCH / NOT TESTED  
**Authority:** [Canonical 11-Topic Registry](PUI89_CANONICAL_11_TOPIC_REGISTRY_20261218.md)

## Canonical portfolio invariant

PUI89 has **11 active research topics across six products**. AI NOMAD has **N01 only**. N02 is **RETIRED**, has no replacement and must not be used in current research planning, datasets, synthetic labels, experiments, manuscripts or public portfolio lists. Shared AI Core is infrastructure, not a research topic.

## Changes in this migration

- Subsequent H01 scope migration: replaced the former occupancy-focused research question with **Adaptive Household Activity and Appliance-State Estimation**; updated the canonical registry, protocol, English/Thai READMEs, Shared AI Core H01 contracts and bilingual website research-scope sections. The new H01 novelty gate remains HOLD / NOT YET SCREENED.

- Updated English and Thai research repository READMEs to state the 11-topic portfolio and point to the canonical registry.
- Updated the public website's English and Thai READMEs, homepage portfolio lists and NOMAD product page to remove N02 from the active scope.
- Replaced the legacy runtime topic registry with the exact 11 active IDs and canonical working titles.
- Disabled the legacy synthetic topic generator because it encoded obsolete task definitions and included N02. It now fails closed until topic-specific canonical ground-truth contracts are implemented and reviewed.
- Replaced the old generator tests with tests that assert the 11-ID allowlist, explicit N02 rejection and fail-closed behavior. **These tests have not been executed in this migration.**
- Added supersession notices to legacy 12-topic research frameworks, label standards, synthetic methodology, model mapping and product planning documents. Their old filenames are retained for link stability; they are not current scope authority.

## Evidence and limits

This migration aligns portfolio identity and blocks the known obsolete generator. It does **not** implement new topic-specific synthetic ground-truth generators, prove novelty, approve datasets or licenses, train models, run tests, validate a physical product, or establish Q1 readiness. The legacy generator remains disabled pending a separate implementation and evidence review.

## Review checklist

- [ ] Review the canonical IDs, titles and scope boundaries against the registry.
- [ ] Review website English and Thai rendering.
- [ ] Implement canonical topic-specific GT contracts before re-enabling synthetic generation.
- [ ] Execute tests locally or in an explicitly authorized test environment; record evidence.
- [ ] Review remaining legacy references before merging.
