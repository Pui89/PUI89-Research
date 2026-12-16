# PUI89 Topic Migration and Legacy Archive Index

**Date:** 17 December 2026  
**Status:** DOCUMENTED — repository scope-control record.  
**Canonical source of truth:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`.

## 1. Active source-of-truth hierarchy

1. `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md` — stable IDs, product ownership, canonical working titles, scope boundaries and primary automatic GT.
2. `PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md` — research questions, hypotheses, variables, primary outcomes and falsification criteria.
3. `PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md` — operational methods and evaluation procedures.
4. `SHARED_AI_CORE_11_STAGE_MASTER_SPEC.th.md` — common 11-stage infrastructure and synchronized 12-topic mapping.
5. `tools/shared_ai_core/portfolio_12x6.json` and `src/pui89_core/topics.py` — machine/runtime metadata indexes; must match the canonical registry.

If an older file conflicts with these sources, the canonical registry and current protocols take precedence.

## 2. Explicitly superseded topic documents

The following are retained for historical traceability and must not be used as active topic definitions:
- `docs/portfolio/PUI89_SIX_PRODUCT_TWELVE_TOPIC_FULL_OPTIONS_V1.0.md` — P01–P12 planning snapshot from 9 December.
- `docs/q1-publication/PUI89_12_TOPIC_Q1_RESEARCH_AND_COLLABORATION_FRAMEWORK_2026-12-05.md` and `.th.md` — 5 December topic snapshot.
- `docs/q1-publication/PUI89_12_TOPIC_SHARED_AI_CORE_MODEL_AND_METHOD_MAPPING_2026-12-16.md` Version 1.0 — obsolete topic-specific methods; Version 2.0 now points to canonical scope.
- `docs/ai-training/PUI89_12_Q1_TOPIC_ANNOTATION_SCHEMA_REGISTER_V1.0.json` — legacy P01–P12 register; now explicitly archived.
- `docs/ai-training/PUI89_P01_P12_ANNOTATION_SCHEMAS_V1.0.json` — legacy annotation schema; now explicitly archived.
- `datasets/intake-manifests/PUI89_6_PRODUCT_12_TOPIC_DATA_NEEDS_MATRIX_V1.0.csv` — legacy P01–P12 intake planning matrix; do not treat its P08 four-wheel task as active N01/N02.
- `docs/portfolio/PUI89_72_PRODUCT_TOPIC_APPLICABILITY_MATRIX_V1.0.csv` — historical 6×12 applicability matrix using P01–P12 identifiers.
- `reports/shared_ai_core/PUI89_72_WORKSTREAM_EXECUTION_STATUS_2026-12-13.csv` and `PUI89_PORTFOLIO_READINESS_72_WORKSTREAMS_2026-12-13.csv` — historical execution snapshots with P01–P12 workstream identifiers, not the current C/S/H/N/V/M topic registry.
- `docs/PUI89_SIX_PRODUCT_TWELVE_TOPIC_SYSTEM_UPGRADE_MASTER_PLAN_2027_2028.md` — retained for engineering-system strategy; its older title register is not current topic authority.

Historical P01–P12 identifiers must not be silently equated with C01/C02/S01/S02/H01/H02/N01/N02/V01/V02/M01/M02. If a future migration requires a crosswalk, it must be explicitly justified and approved; do not infer a one-to-one mapping from product order alone.

## 3. AI NOMAD N01/N02 scope correction

The following definitions are deprecated for active AI NOMAD research:
- N01: Learning Adaptive Wheel–Terrain Interaction for a Compact Four-Wheel Mobile Assistant.
- N02: Uncertainty-Aware Traversability and Mobility-Failure Prediction for Four-Wheel Outdoor Robots.

Current active scope:
- N01: Luggage Handling-Event Reconstruction from Multimodal Sensor Data.
- N02: Privacy-Preserving Context-Aware Travel Environment Perception.

Wheel–terrain engineering remains a possible product engineering concern for the four-wheel NOMAD embodiment, but it is not the current N01/N02 paper scope. Do not reuse N01/N02 IDs for it.

## 4. Evidence and labeling safeguards

- Legacy human-review, expert-adjudication or manual annotation fields are not active instructions.
- Current PUI89 policy prohibits human annotation, manual correction and pseudo-labels.
- Active GT sources are deterministic geometry, physics, simulator state, direct sensor measurements and traceable metadata.
- Unsupported targets remain UNKNOWN.
- A metadata migration does not imply dataset rights approval, dataset acquisition, model training, testing, novelty clearance or physical validation.

## 5. Validation tooling

Run the standard-library metadata consistency checker from repository root:

```bash
python tools/shared_ai_core/validate_canonical_topic_registry.py
```

The checker verifies the registry, the 12 topic records, 72 portfolio workstream title references and the Python runtime index. It does not validate archived documents, scientific validity, data rights, GT physics, novelty or experiment results.
