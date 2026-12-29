> **Topic identity lock:** all current and future topic names and scopes must follow [PUI89 Topic Naming and Scope Lock Policy](PUI89_TOPIC_NAMING_AND_SCOPE_LOCK_POLICY_20261219.md) and the [Canonical 12-Topic Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md). Do not derive topic definitions from historical artifacts.

# PUI89-Research — Q1 Publication Engineering Programme

> **Founder-approved execution profile (2026-12-14):** Strategy A — maximum-speed parallel execution across all 12 canonical topics, with independent paper release gates. See [PUI89 Q1 Maximum-Speed Execution Plan — All 12 topics](PUI89_Q1_MAXIMUM_SPEED_EXECUTION_PLAN_ALL_12_2026-12-14.md). This changes scheduling only; it does not relax scope, rights, ground-truth, safety, reproducibility or publication-integrity requirements.

**Status: Research framework and publication-readiness specification. No manuscript, experiment, Q1 acceptance, or product validation is claimed.**

PUI89-Research is the central research programme for the six active PUI89 projects. Its job is to turn each project into a defensible, reproducible scientific study: research question → literature gap → protocol → rights-cleared evidence → controlled experiment → statistical analysis → independently reviewable manuscript.

A Q1 journal target is an ambition, not a guarantee. Journal quartiles change by database, subject category and year. A paper is ready only when its evidence and reporting meet the selected journal's current requirements and it survives peer review.

## 1. Six project research tracks

| ID | Project | Research domain | Research boundary |
|---|---|---|---|
| `coconut-harvest-ai` | Coconut Harvest AI | Coconut appearance and 3D coconut localization | C01/C02 use the canonical registry scopes |
| `sentinel` | PUI89 Sentinel | Quadruped terrain/anomaly perception | S01/S02 use the canonical registry scopes |
| `ai-home` | AI HOME | Privacy-preserving occupancy and sensor-fault-aware home hazard evidence | H01/H02 use the canonical registry scopes |
| `ai-nomad` | AI NOMAD | Luggage handling-event reconstruction | N01 and proposed N02; N02 thermal scope remains Novelty HOLD |
| `ai-global-suv` | PUI89 AI Global SUV | Adverse-condition road/water hazards and asynchronous vehicle risk | V01/V02 use the canonical registry scopes |
| `ai-step-through-scooter` | PUI89 AI Step-Through Scooter | Rider-view floodwater and two-wheel stability | M01/M02 use the canonical registry scopes |

Each project must have its own protocol, dataset manifest, experiment records, analysis, failure register and manuscript. A shared method does not make the six studies one pooled experiment.

## 2. Reuse Shared AI Core — do not rebuild it

The research programme adopts a version-pinned snapshot of the research-relevant Shared AI Core contracts. The copied schemas are in `schemas/shared-ai-core/v0.1.0/`; their upstream file paths, blob SHAs and source commit are recorded in `schemas/shared-ai-core/upstream-manifest.json`.

| Shared Core asset | Research use |
|---|---|
| Observation | Standardise sourced sensor, human, dataset, simulation and software observations |
| WorldState | Record time-bounded estimates, evidence references, unknowns and conflicts |
| ActionProposal | Record advisory recommendations; execution remains disabled |
| FailureReport | Capture failures, near misses, degraded conditions and unexpected results |
| Evidence Passport | Trace each scientific conclusion to supporting, conflicting and missing evidence |
| Experiment record | Pin protocol, dataset, code, model, hardware, metrics, seeds and results |
| ProofBench | Test evidence-handling and fail-closed software behaviour using synthetic fixtures only |
| Cross-project conformance | Check project adapters against the pinned shared contracts |
| Dataset manifest / integrity gates | Track sample identity, rights, labels, split leakage and file hashes |
| CPU-first benchmark protocols | Compare edge configurations under controlled, repeatable conditions |

The research repository stores the pinned schema snapshots needed for independent review. Shared Core remains the upstream source of truth; do not silently edit a copied schema. Any update requires a new upstream pin, a documented diff, migration notes and conformance tests.

## 3. Publication workflow and gates

1. **P0 — Research question:** define the intended use, population/environment, unit of analysis, primary question and falsifiable hypothesis.
2. **P1 — Literature and gap:** search current peer-reviewed work; build a claim-to-source matrix; compare methods, datasets, limitations and reported baselines. Novelty remains unconfirmed until reviewed.
3. **P2 — Ethics and rights:** confirm data ownership, licence, consent/privacy, institutional ethics requirements, safety review and permitted publication. Unknown rights block use.
4. **P3 — Protocol freeze:** preregister or timestamp the protocol where appropriate; define inclusion/exclusion criteria, primary/secondary outcomes, sample-size rationale, splits, baselines, metrics and statistical plan before test-set access.
5. **P4 — Dataset readiness:** retain a manifest, provenance, annotation guide, quality review, leakage-resistant splits and a sealed test set.
6. **P5 — Implementation and conformance:** pin code/model/runtime versions; validate Shared AI Core contracts; retain test reports. Contract tests are not model-performance evidence.
7. **P6 — Controlled experiments:** run baselines, proposed method, ablations, robustness and resource tests; retain raw outputs, seeds, logs and failures.
8. **P7 — Statistical analysis:** report effect sizes, uncertainty intervals, appropriate paired/grouped analyses, multiple-comparison handling and negative results.
9. **P8 — Independent review:** a reviewer not responsible for implementation checks protocol deviations, data rights, analysis, figures, limitations and claim-to-evidence traceability.
10. **P9 — Manuscript and journal fit:** complete the reporting checklist, authorship/COI/ethics/data availability statements and journal-specific formatting; verify the current Q1 category and year using an authoritative database.
11. **P10 — Submission and response:** retain submitted version, reviewer comments, revisions, response-to-reviewers and final decision.

A gate may be marked `PASS`, `PARTIAL`, `BLOCKED` or `NOT ASSESSED`. No automated check can declare novelty, ethics approval, scientific validity, Q1 status or manuscript acceptance.

## 4. Minimum research package for every paper

- Research protocol and dated version history.
- Literature review matrix and explicit gap statement.
- Dataset manifest, source/rights evidence, automatic-label provenance record and split manifest.
- Shared-contract adapter fixtures and conformance report, where applicable.
- Experiment record for every run, including unsuccessful runs.
- Baseline and proposed-method configurations.
- Statistical analysis plan and analysis code.
- Raw, de-identified results and integrity hashes, subject to data rights and privacy.
- Model card / method description and exact model revision.
- Hardware, runtime, software, compute and energy measurement details where relevant.
- Failure, robustness, uncertainty and limitation analysis.
- Figures/tables generated from retained result files.
- Claim-to-evidence matrix linking each manuscript claim to a result and evidence record.
- Independent review record.
- Manuscript, supplementary material and journal submission checklist.

## 5. Scientific integrity rules

- Never invent results, sample counts, statistical significance, citations, novelty or journal rankings.
- Do not tune the final test set or change primary metrics after viewing results without clearly labelling the analysis exploratory.
- Separate synthetic, simulated, estimated and measured evidence.
- Avoid random frame-level splits when samples share a tree, orchard, camera, site, route, subject, session or time sequence.
- Report all exclusions, missing data, protocol deviations, negative findings and material limitations.
- A software test, simulation, demonstration or third-party benchmark does not prove field performance or physical safety.
- No data acquisition, download, installation, model execution, hardware purchase or paid service is authorised by this framework alone.

## 6. Current status

This framework and the pinned contract snapshots are research infrastructure. It does not mean that any dataset is rights-cleared, any experiment has run, any hypothesis is supported, or any manuscript is submission-ready. The first scientific priority is to complete one rigorous, independently reviewable study at a time while maintaining separate evidence registers for all six projects.


## 7. Mandatory automatic-label policy

All 12 topics follow the [PUI89 Automatic Label Generation Standard](PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.md) and [Thai edition](PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.th.md): no human annotation, manual correction or pseudo-labels; only sensor-derived, geometry-based, deterministic rule-based, physics-based and traceable metadata-based labels. Use UNKNOWN when evidence is insufficient. Independent ground truth must be separately measured and traceable.

## 8. Q1 research quality standard

Apply the [PUI89 Q1 Research Quality Standard v1.0](PUI89_Q1_RESEARCH_QUALITY_STANDARD_V1.0.md) and [Thai edition](PUI89_Q1_RESEARCH_QUALITY_STANDARD_V1.0.th.md) to every topic. It defines ten mandatory quality dimensions, topic-specific contribution and evaluation criteria, leakage-resistant experimental design, independent validation, manuscript requirements and R0–R4 maturity gates.

The standard enforces the Founder-approved five permitted automatic-label sources only: direct sensor measurements, calibrated geometry, deterministic rules, physics-based constraints and traceable metadata. Human annotation and pseudo-labels are prohibited; insufficient evidence must produce UNKNOWN / ABSTAIN. Operational labels must remain separate from independent evaluation references.

## Q1 maximum-speed submission engineering pack (all 12 topics)

- [English submission engineering pack](PUI89_Q1_MAXIMUM_SPEED_SUBMISSION_ENGINE_ALL12_V1.0.md)
- [Thai submission engineering pack](PUI89_Q1_MAXIMUM_SPEED_SUBMISSION_ENGINE_ALL12_V1.0.th.md)
- [Machine-readable topic dossiers](../../config/q1_topic_submission_dossiers.v1.json)
- [Fail-closed dossier validator](../../tools/validate_q1_submission_dossiers.py)

These dossiers specify research plans and publication gates; they do not claim completed experiments, proven novelty, journal quartile or acceptance.


## Initial literature and novelty collision audit — all 12 topics

- [English Literature & Novelty Collision Audit](PUI89_LITERATURE_NOVELTY_COLLISION_AUDIT_ALL12_V0.1.0.md)
- [Thai Literature & Novelty Collision Audit](PUI89_LITERATURE_NOVELTY_COLLISION_AUDIT_ALL12_V0.1.0.th.md)

This is an initial targeted scan, not a completed systematic review. It records closest-work collisions, DOI/publisher links, preliminary novelty risks and narrowing requirements. No topic is declared novel; full-text screening, exhaustive search, rights review and experiments remain outstanding.


## Focused collision audit — H01, H02 and V02

- [English focused audit](PUI89_H01_H02_V02_FOCUSED_COLLISION_AUDIT_V0.1.0.md)
- [Thai focused audit](PUI89_H01_H02_V02_FOCUSED_COLLISION_AUDIT_V0.1.0.th.md)

This addendum inspects additional primary/publisher records for privacy leakage in residential sensing, uncertainty-aware social navigation and OOD/conformal safety filters. All three topics remain on novelty HOLD; full-text appraisal and claim-by-claim comparisons remain required.


## Full-text literature appraisal — Batch 1 (C01, C02, S01, S02)

- [English full-text appraisal](PUI89_FULL_TEXT_LITERATURE_APPRAISAL_BATCH1_C01_C02_S01_S02_V0.1.0.md)
- [Thai full-text appraisal](PUI89_FULL_TEXT_LITERATURE_APPRAISAL_BATCH1_C01_C02_S01_S02_V0.1.0.th.md)

This focused batch appraises accessible publisher full texts for coconut appearance/detection/localization and quadruped traversability/balance. It explicitly distinguishes full-text appraisal from abstract/metadata-only records. C01, C02, S01 and S02 remain on novelty HOLD; the review is not systematic, and no experiment, rights clearance or validation is claimed.


## Canonical topic naming authority

all 12 IDs, product assignments, canonical titles and scope boundaries are controlled by [PUI89 Canonical 12-topic Research Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md) (version dated 19 December 2026). AI NOMAD has two topics: N01 and N02. N02 uses the exact thermal-model-residual and energy-aware cooling-control title and scope in the registry; its status is PROPOSED / DOCUMENTED and Novelty HOLD.


## AI NOMAD — N01 temporal model selection

- [N01 Temporal Model Selection and Experiment Plan](PUI89_NOMAD_N01_TEMPORAL_MODEL_SELECTION_AND_EXPERIMENT_PLAN_20261218.md)

This is a proposed, zero-cost/local-first comparison plan for deterministic rules, classical features, compact 1D CNN/TCN and selected temporal-model comparators. It is not evidence of model approval, implementation, training, testing, novelty clearance or physical validation.
\n\n- [S02 Synthetic Vibration Source Attribution Pilot v0.1.0](PUI89_S02_SYNTHETIC_VIBRATION_SOURCE_ATTRIBUTION_PILOT_V0.1.0.md) — deterministic synthetic signal pilot; source and test evidence only, no physical validation or training authorization.\n
## Latest 12-topic execution audit

See [PUI89 Q1 12-Topic Manuscript and Execution Readiness Audit — 29 December 2026](PUI89_Q1_12_TOPIC_MANUSCRIPT_AND_EXECUTION_READINESS_AUDIT_20261229.md) for the manuscript inventory, source-level contract checks, orchestration correction, prior-art holds and remaining execution gates.


## GPT documentation closeout — 29 December 2026

- [GPT Documentation Closeout Supplement](PUI89_GPT_DOCUMENTATION_CLOSEOUT_SUPPLEMENT_20261229.md)
- [GPT Documentation Closure Register](PUI89_GPT_DOCUMENTATION_CLOSURE_REGISTER_20261229.md)

The supplement consolidates topic-by-topic scope boundaries, methods requirements, non-claims, evidence blockers and release gates for all 12 canonical topics. It closes the available GPT drafting and cross-document control work only; it does not claim empirical completion or submission readiness.

## Preliminary literature and patent collision audit — all 12 topics

- [English targeted audit](PUI89_PRELIMINARY_LITERATURE_AND_PATENT_COLLISION_AUDIT_ALL12_20261229.md)

This public-source targeted screen records direct/adjacent literature and patent leads, narrowing decisions and unresolved novelty holds for all 12 canonical topics. It is not a systematic review, FTO opinion or novelty clearance.

## Ground-truth independence and pipeline static audit — 29 December 2026

- [Ground-Truth Independence and Pipeline Static Audit](PUI89_GROUND_TRUTH_INDEPENDENCE_AND_PIPELINE_STATIC_AUDIT_20261229.md)

This source inspection distinguishes deterministic synthetic-label consistency from independent GT, documents topic-level measurement gaps, and records that pytest, validators and experiments were inspected but not executed.


## Parallel execution and independent-GT gap audit — 30 December 2026

- [Parallel Execution and Independent-GT Gap Audit](PUI89_PARALLEL_EXECUTION_AND_INDEPENDENT_GT_GAP_AUDIT_20261230.md)

This audit records the current execution limitation, the topic-by-topic boundary between recomputable simulator rules and independent ground truth, and additional targeted literature/patent leads. It explicitly records that no pytest, validator or 10-seed run was executed in this environment.

## 9. GitHub Actions execution

The manual [PUI89 Q1 Research Validation and 10-Seed Execution workflow](../../.github/workflows/q1-research-validation.yml) runs governance checks, dossier/config validators and pytest. The full ten-seed synthetic portfolio is opt-in and starts only after validation succeeds. See the [execution guide](PUI89_GITHUB_ACTIONS_EXECUTION_GUIDE_20261230.md) for run steps, artifact retention and evidence limitations. Workflow implementation does not itself mean tests or experiments have run.

## 10. Verified fast-track execution record

The [2026-12-30 full fast-track execution report](PUI89_FAST_TRACK_EXECUTION_REPORT_20261230_RUN_52590086687.md) records the pinned-revision GitHub Actions run, 402 passing pytest tests, 72-workstream plan/screen, ten passing synthetic seeds, 144,000 verified synthetic records, artifact hashes and the remaining Q1 release gates. The result is synthetic/software-integrity evidence only; it is explicitly not Q1-ready or physically validated.
