# Section 1 — Machine-Readable Protocol Registry

**Version:** pui89.section1.protocol-registry.v1  
**Scope:** 12 canonical topics / 6 owning products  
**State:** IMPLEMENTED ON FEATURE BRANCH; runtime tests NOT YET VERIFIED.

## Purpose

This registry makes each canonical topic's experimental unit, estimand, automatic-ground-truth source, baselines, ablations, metrics and prohibited claims machine-readable. It is a control layer for parallel research execution, not a model, dataset, scientific result, novelty clearance or publication approval.

## Implementation

- `src/pui89_core/section1_protocol_registry.py` contains the 12 topic contracts and a fail-closed structural validator.
- `tests/test_section1_protocol_registry.py` checks exact topic/product coverage, completeness, malformed contracts and false authorization states.
- The validator explicitly reports `experiments_executed=false`, `training_authorized=false`, and `novelty_cleared=false`.

## Portfolio coverage

| Product | Canonical topics |
|---|---|
| Coconut Harvest AI | C01, C02 |
| PUI89 Sentinel | S01, S02 |
| AI HOME | H01, H02 |
| AI NOMAD | N01, N02 |
| PUI89 AI Global SUV | V01, V02 |
| AI Step-Through Scooter | M01, M02 |

## Required use

1. Validate the registry before creating an experiment manifest.
2. Run each topic independently; never pool topic labels or estimands.
3. Use only complete independent scene/trajectory groups for split assignment.
4. Keep UNKNOWN distinct from negative and report coverage/abstention.
5. Compare the declared simple baselines before complex methods.
6. Freeze data fingerprints, code revision, generator configuration and split IDs before training.
7. Keep training disabled until rights, provenance, privacy, zero-cost resource and reproducibility gates are approved.
8. Treat synthetic results as simulator-bounded evidence only; do not claim physical product performance.

## Evidence boundary

The registry validator is a structural check only. It cannot determine whether a baseline is scientifically adequate, whether a ground-truth source is physically valid, whether a metric is statistically powered, whether novelty exists, or whether a paper is Q1-ready. All 12 topics remain subject to systematic claim-level prior-art review and independent validation.
