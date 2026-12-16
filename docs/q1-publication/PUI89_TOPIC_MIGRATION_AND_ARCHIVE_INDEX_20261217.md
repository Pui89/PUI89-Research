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

## 6. Dataset, training and runtime migration

- `docs/ai-training/PUI89_AI_TRAINING_PIPELINE_V1.0.md` — updated canonical C/S/H/N/V/M topic table and automatic-GT stages; prior P01–P12 table is superseded.
- `docs/ai-training/PUI89_DATA_INTAKE_AND_RIGHTS_EVIDENCE_REGISTRY_V1.0.md` — intake routing now uses canonical topic IDs; legacy workstream IDs must not be reused.
- `datasets/intake-manifests/PUI89_6_PRODUCT_12_TOPIC_DATA_NEEDS_MATRIX_V1.0.csv` — all 12 old P01–P12 rows explicitly marked ARCHIVED with a superseding registry link.
- `datasets/intake-manifests/PUI89_72_WORKSTREAM_INTAKE_MATRIX_v1.0.csv` — 72 legacy generic capability rows explicitly marked as generic pipeline dimensions, not research topic IDs.
- `datasets/intake-manifests/README.md` — explains the identifier distinction and current intake policy.
- `docs/q1-publication/PIRB_12_TOPIC_MAPPING.md` — updated topic labels and N01 event/impact metrics; impact is not damage truth.
- `docs/q1-publication/PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.md` and Thai edition — corrected N01/N02 GT targets and sources.
- `tools/shared_ai_core/pipeline_registry.py` — pipeline routing now keys the canonical C/S/H/N/V/M topic IDs.
- `tools/shared_ai_core/portfolio_orchestrator.py` — evaluation contracts now define metrics for all 12 canonical topic IDs.
- `tools/shared_ai_core/task_adapters.py` — legacy P01–P12 are explicitly generic task-archetype IDs, not canonical research topics; topic-to-trainer mapping is NOT YET IMPLEMENTED.
- Pipeline/orchestrator tests updated to expect canonical topic IDs; tests have not yet been executed in this change.


- `docs/q1-publication/end-to-end/01-coconut-harvest-ai.md` — marked superseded because its biological maturity and human-annotation protocol conflicts with C01.
- `docs/q1-publication/end-to-end/04-ai-nomad.md` — rewritten as current N01 luggage-event and N02 privacy-preserving travel-perception plan.
- `docs/q1-publication/PROJECT_STUDY_BLUEPRINTS.md` — marked legacy; its older C01 and NOMAD study assumptions do not define current scope.
- `docs/q1-publication/TECHNOLOGY_BASELINE_AND_MODEL_MAP.md` — retained as a dated technology snapshot with canonical scope precedence and corrected C01 language.
- `docs/q1-publication/PIRB_6_PRODUCT_PROFILES.md` — updated NOMAD evaluation to handling-event and impact-exposure metrics, not damage inference.
- `docs/q1-publication/SHARED_AI_CORE_INTEGRATION.md` — human annotation removed as an admissible Observation/GT source; canonical research-scope precedence added.


- Legacy founder D7 approval IDs such as `PR01-P01` are not automatically mapped to current canonical workstream IDs. A scope migration does not carry training authorization forward; new D7 approval must explicitly name the canonical workstream after D2–D6 and model readiness gates pass.
- Legacy asset schema keys `d5_annotation` and `annotation_version` are retained for compatibility only; their active meaning must be deterministic Ground Truth provenance/validation, never human annotation or pseudo-label approval.


### Synthetic visual-scene scope correction (PR #162)

The draft visual-synthetic-scene branch `research/visual-synthetic-scenes-12topics-clean-20261217` was checked against this Registry. Its original H02 and N01/N02 definitions were inconsistent with the canonical scope. The branch has now been corrected:
- H02 uses sensor-fault-aware multimodal home-hazard evidence, not indoor robot navigation.
- N01 uses smart-luggage handling events, contact impulses and time-aligned inertial measurements; impact is not damage proof.
- N02 uses privacy-preserving travel free-space and dynamic-obstacle geometry; identity persistence is disabled.
- Scene geometry and regression tests were updated; generator version advanced to 0.2.0.
- PR #162 remains DRAFT. Tests remain NOT YET EXECUTED; no training authorization or real-world validation is granted.

- `datasets/intake-manifests/PUI89_CANONICAL_12_TOPIC_DATA_NEEDS_20261217.csv` — new active 12-row dataset needs matrix; replaces the archived P01–P12 matrix for all new intake.
- `docs/q1-publication/PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.md` — corrected C01 appearance groups and H02 multimodal home-hazard GT semantics.

### Canonical dataset intake migration

- `tools/training/task_registry.py` — canonical C01–M02 task contracts; candidate baseline families and GT sources are documented, but all model adapters remain NOT_IMPLEMENTED and training_authorized=false.
- `tools/training/run_canonical_task_contract_smoke.py` and `tools/training/test_all_workstream_smoke.py` — metadata-only contract smoke/tests; the former synthetic numeric P01–P12 smoke trainer has been retired as a compatibility wrapper. No model training or performance metrics are produced.

- `datasets/intake-manifests/PUI89_CANONICAL_12_TOPIC_DATA_NEEDS_20261217.csv` — active 12-row modality, calibration, deterministic-GT, split-group and rights-gate matrix.
- `schemas/dataset_manifest.schema.json` — upgraded to v2.0 canonical topic IDs and topic/product ownership constraints. The manifest now writes authoritative `topic_id` plus a matching deprecated `workstream_id` alias; the alias is not a 72-row product-topic workstream ID.
- `tools/training/create_intake_record.py` — preferred `--topic-id` argument, with deprecated `--workstream-id` alias; rejects P01–P12 and topic/product mismatches.
- `tools/training/validate_dataset_manifest.py` — validates canonical topic IDs and exact product ownership.
- `tools/training/tests/test_create_intake_record.py` and `test_manifest_validator.py` — regression tests authored for legacy-ID rejection and topic/product mismatch. NOT YET EXECUTED.
- `schemas/PUI89_ASSET_INTAKE_v1.0.schema.json` and `tools/intake/validate_asset_manifest.py` explicitly marked legacy P01–P12; do not use for active C01–M02 intake.
- All 12 topics remain NOT DISCOVERED OR RIGHTS APPROVED; the new matrix does not approve datasets or authorize training.

## 7. Public website synchronization

Website changes are staged in the separate branch `feat/canonical-12-topic-alignment-20261217`; the website `main` branch remains unchanged. These changes are NOT YET PUBLISHED to the live website.

Updated website files on that branch:
- `ai-core.html` and `ai-core-th.html` — added the 12-topic canonical portfolio and corrected Coconut C01 and NOMAD N01/N02 descriptions.
- `index.html` — replaced all six product research cards with current canonical topic names and linked the canonical registry.
- `RESEARCH_PORTFOLIO.md` — added all 12 canonical topics and current GT boundaries.
- `PRODUCT_STATUS.md` — corrected Coconut appearance-group scope, NOMAD product form and no-human-annotation policy.
- `PUI89_AI_CORE_LEVEL_12_CONFORMANCE.md` — corrected rollout scope from seven to six active products and updated domain evidence boundaries.
- `data/product-details-v2/coconut.json` — replaced maturity claims with observable appearance-group language.


Additional public product pages and assets synchronized on website branch `feat/canonical-12-topic-alignment-20261217`:
- `coconut.html` / `coconut-th.html` — corrected C01 to observable appearance groups; removed pseudo-label/human-annotation instructions; clarified that appearance is not biological maturity or harvest readiness.
- `nomad.html` / `nomad-th.html` — added N01/N02 canonical research scope; clarified wheel/chassis mobility is product engineering, not the active N01/N02 paper scope.
- `sentinel.html` / `sentinel-th.html` — added S01/S02 canonical scope and corrected NOMAD product identity references.
- `home.html` / `home-th.html` — added H01/H02 canonical scope.
- `ai-global-suv.html` / `ai-global-suv-th.html` — added V01/V02 canonical scope.
- `ai-robot-motorcycle.html` / `ai-robot-motorcycle-th.html` — added M01/M02 canonical scope and replaced the superseded M02 working title.
- Coconut SVG workflow/assessment assets and `data/product-details-v2/coconut.json` — changed maturity/annotation language to appearance-group and deterministic-GT language.

The website branch requires review and a pull request before any change reaches `main` or the published website. No PR, merge or deployment was performed.

## 2026-12-17 — Automatic Ground Truth Engine pilot
- Added `tools/ground_truth/engine.py`, a standard-library-only metadata pipeline for C01, H02 and N01: generator/simulator state → deterministic topic adapter → SHA-256 ground-truth manifest → invariant validation → quality metadata report.
- Added `schemas/ground_truth_record.schema.json` and focused unit tests at `tools/ground_truth/tests/test_engine.py`.
- Synthetic and real evidence are stored in separate strata. Real records require explicit rights/provenance/privacy/China-control evidence fields and an independent non-AI reference; this is recorded evidence, not independent legal verification.
- UNKNOWN is retained for insufficient C01 visibility, H02 sensor evidence, and N01 missing contact events. Human annotation, pseudo-labels and AI predictions as GT are prohibited.
- The training gate is hard-coded CLOSED for every record. The pilot does not download data, generate visual scenes, train models, compute performance metrics, approve rights or run GitHub Actions.
- C01/H02/N01 registry adapter status is now `IMPLEMENTED_METADATA_PILOT_NOT_RUNTIME_VERIFIED`; the other nine topic adapters remain `NOT_IMPLEMENTED`.
- Evidence state: files committed and read-back pending; runtime tests NOT YET RUN; generated dataset NOT YET CREATED; training NOT AUTHORIZED.
