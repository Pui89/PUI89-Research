# PUI89 Q1 Research Quality & Evidence Standard

**Version:** 1.0  
**Date:** 2026-12-21  
**Applies to:** all 12 canonical research topics across the six active PUI89 products  
**Authority:** subordinate to the Canonical 12-Topic Registry and topic-specific approved protocols  
**Status:** IMPLEMENTED AS DOCUMENTED STANDARD; execution, dataset generation, training, benchmarking, physical validation and novelty clearance remain separate evidence gates.

## 1. Purpose and non-negotiable rules

This standard converts the PUI89 Q1 research ambition into a testable, auditable research-engineering workflow. It supplements (does not replace) the Canonical 12-Topic Registry, topic-specific protocols, dataset rights policy, model governance, experiment schemas and publication policy.

Non-negotiable rules:

- Preserve the exact canonical topic IDs, titles, product ownership and scope. Do not create a thirteenth topic or treat Shared AI Core as a product.
- No human annotation, manual label correction or AI pseudo-labels. Ground truth may come only from deterministic simulator state, analytic geometry, physics, sensor measurements, known synthetic scene construction or verified metadata. Unsupported values are UNKNOWN.
- AI predictions are never promoted to ground truth.
- Synthetic and physical evidence must be stored, evaluated and reported separately.
- A successful software test is not a scientific result; a synthetic result is not physical validation.
- A method, model, dataset, result or journal is not approved merely because it appears in a registry.
- Zero-cost publication remains mandatory: verify $0 APC, $0 submission fee and no mandatory page or publication charges for the actual publication route before submission.
- No unsupported Q1, novelty, safety, generalisation or product-readiness claims.

## 2. Required research dossier for every topic

Every topic must maintain its own dossier. Shared tools and model families may be reused, but research questions, mathematical assumptions, sensor models, dataset schema, ground-truth derivation, baselines, split groups, metrics, configurations, failure modes and conclusions must be topic-specific.

| ID | Required component | Minimum evidence / acceptance condition |
|---|---|---|
| Q01 | Research question and hypotheses | One primary testable question; measurable primary endpoint; null and alternative hypotheses; scope and assumptions stated. |
| Q02 | Literature and novelty review | Search strategy, date, databases, inclusion/exclusion criteria, closest prior work, claim-level comparison and unresolved gaps. |
| Q03 | Mathematical / physical model | Defined variables, units, equations, assumptions, parameter ranges, boundary conditions and derivation or authoritative basis. |
| Q04 | Sensor forward model | Signal-generation path from latent scene/state to sensor observation; coordinate/time conventions; sampling, quantisation, calibration and noise assumptions. |
| Q05 | Synthetic validity | Generator specification, parameter distributions, physical/geometry plausibility checks, label invariants, coverage and known sim-to-real limitations. |
| Q06 | Automatic ground truth | Deterministic provenance for each target; label schema and units; UNKNOWN handling; no prediction-derived labels. |
| Q07 | Baselines | Appropriate classical, statistical and learned baselines; fair input, split, tuning budget and compute conditions. |
| Q08 | Ablations | Predefined component removals/additions and controlled comparisons that isolate each claimed contribution. |
| Q09 | Negative controls | Cases where the target should be absent, irrelevant signals, shuffled or null conditions where scientifically valid, and expected null behaviour. |
| Q10 | Leakage audit | Feature/label/latent-state dependency review, duplicate and near-duplicate checks, preprocessing fit boundaries and split integrity. |
| Q11 | Group-disjoint evaluation | Train/validation/test separation by scenario, environment, object/subject instance, route/session or generator seed as appropriate; no frame-level random split as the sole evaluation. |
| Q12 | OOD and robustness | Held-out domains and controlled shifts; noise, dropout, calibration drift, missing modality and sensor-fault tests where relevant. |
| Q13 | Uncertainty and abstention | Calibration and selective prediction; risk–coverage or equivalent; explicit UNKNOWN/abstain behaviour and failure thresholds. |
| Q14 | Statistical analysis | Independent experimental units, sample-size rationale, repeated seeds where relevant, confidence intervals, effect sizes and suitable tests with assumptions checked. |
| Q15 | Reproducibility | Code revision, data and model identifiers, SHA-256, seeds, parameters, environment, hardware, logs, commands and immutable run record. |
| Q16 | Physical validation boundary | Separate protocol and evidence for real sensors/hardware; report synthetic-only status honestly when physical work is unavailable. |
| Q17 | Ethics, privacy and rights | Asset-level provenance, commercial-use and AI-training permission, privacy screening, origin/control policy, retention and redistribution restrictions. |
| Q18 | Failure analysis and limitations | Error taxonomy, representative failure cases, subgroup/domain breakdowns, known unsupported conditions and claim boundaries. |
| Q19 | Independent verification | A clean rerun or independent evaluator checks the artifact, metrics, split and conclusions; discrepancies are recorded. |
| Q20 | Publication readiness | Topic-specific manuscript, traceable claims, verified journal scope/indexing/quartile and zero-cost route; no guarantee of acceptance. |

## 3. Research question and hypothesis contract

Each topic must define:

1. **Problem:** the operational or scientific problem, not a solution description.
2. **Gap:** what the closest existing methods do not adequately address, supported by literature and patent review.
3. **Primary RQ:** a single answerable question with a defined population/domain and outcome.
4. **Hypotheses:** H0 and H1 in measurable terms. Avoid vague claims such as "better", "robust" or "intelligent".
5. **Primary metric:** one prespecified metric or a justified small set; secondary metrics are clearly labelled.
6. **Practical significance:** a minimum meaningful effect or engineering threshold, justified before inspecting test results.
7. **Failure boundary:** conditions under which the system must return UNKNOWN, abstain or declare the task unsupported.

Do not select hypotheses, metrics or test subsets after viewing final test outcomes without marking the analysis exploratory.

## 4. Mathematical and sensor forward-model contract

For each topic, specify a causal forward path:

`latent state / scene → physical interaction → sensor response → sampling and noise → observed input → estimator`

The dossier must identify:

- State vector, coordinate frames, units, timestamps and transformations.
- Governing geometry, kinematics, dynamics, thermal or statistical equations as relevant.
- Sensor response function and observation equation, for example `y_t = h(x_t, θ) + ε_t`, with the meaning and assumptions of every term.
- Noise distribution and parameters, quantisation, clipping, missingness, latency, drift and calibration uncertainty where applicable.
- Parameter source: measured, manufacturer-specified, literature-derived, analytically fixed or assumed. Assumptions must never be represented as measured facts.
- Identifiability limits: which latent quantities cannot be uniquely inferred from available observations.

Use the simplest model that is scientifically adequate. A complex physical model is not automatically more rigorous.

## 5. Baseline and comparison rules

A baseline suite should include, where appropriate:

- **Classical:** thresholding, morphology, geometric rules, nearest-neighbour, optical-flow, signal-processing or established task-specific algorithms.
- **Statistical:** majority/prior predictor, linear/logistic or generalised linear models, regression, state-space or probabilistic models.
- **AI:** a compact CNN/ViT/TCN/GRU/Transformer or other task-appropriate candidate.
- **Ablation/reference:** no-sensor, single-modality, no-temporal-context, no-physics or no-uncertainty variants as appropriate.

Do not force an irrelevant baseline into a topic. Document why each selected baseline is appropriate and why any common baseline is excluded.

All comparisons must use the same eligible examples, group split, target definition and evaluation protocol. Tune only on training/validation data. Record parameter counts, inference latency, memory and compute budget when relevant. Report both absolute performance and paired differences against the strongest fair baseline.

## 6. Ablation, negative controls and leakage

### Ablation

Predefine a component matrix before the final test run. Change one factor at a time where possible; use factorial designs when interactions are a research question. Include repeated seeds or paired scenarios so differences are interpretable.

### Negative controls

Use scientifically meaningful controls, such as:

- Target-absent or event-absent scenarios.
- Irrelevant sensor channels or physically impossible cue combinations.
- Null/no-signal inputs and controlled background-only cases.
- Label-independent permutations or sham features, where permutation preserves the relevant data structure.
- Known invariants that should remain unchanged under transformations.

State the expected result before execution. A negative control that produces a positive detection or confident estimate is a failure signal, not a result to hide.

### Leakage audit

Audit at least these pathways:

- Ground-truth values, simulator-only latent state, future information or target-derived metadata entering model features.
- Frame/clip overlap, repeated scenes, object identities, sessions or near-duplicate files across splits.
- Normalisation, imputation, feature selection, calibration or threshold selection fitted using test data.
- Filename, directory, timestamp, generator seed or metadata shortcuts that encode the label.
- Temporal windows crossing group or split boundaries.
- Synthetic rendering artefacts that uniquely identify classes or labels.

Keep a machine-readable audit report with checks, counts, exceptions and disposition. Any unresolved critical leakage blocks benchmark acceptance.

## 7. Split design, OOD and robustness

The independent unit must match the intended generalisation claim. Split by scenario/scene seed, physical object, environment, session, route, capture day or device as appropriate. Keep all correlated frames and derived crops from one group in one partition.

Use validation data for model selection. Keep the test set sealed until configuration freeze. Report group counts and class/condition coverage per split. If data are too limited for a holdout, use a justified grouped cross-validation design and disclose its limitations.

OOD and robustness tests should vary plausible factors independently and jointly: illumination, weather, background, viewpoint, geometry, speed, load, material, sensor noise, missing channels, time synchronisation, calibration drift and sensor faults. Only include factors relevant to the topic. Report performance by shift severity and identify conditions outside the supported operating domain.

## 8. Uncertainty and abstention

Where a model emits confidence or probabilities, evaluate whether those values are calibrated. Report appropriate calibration metrics (e.g. Brier score, negative log-likelihood or expected calibration error with binning details) and selective metrics (risk–coverage, coverage at a target risk, or task-appropriate equivalent).

Define in advance:
- Conditions for a valid prediction.
- Conditions for UNKNOWN or abstention.
- Maximum accepted uncertainty or risk.
- Behaviour when sensors disagree, disappear or fail.
- Whether uncertainty reflects aleatoric, epistemic or combined uncertainty.

A confidence score alone is not evidence of correctness.

## 9. Statistical analysis and reporting

- Define the independent experimental unit; frames from one sequence are not independent replicates.
- Justify sample size using power analysis, precision targets or a transparent feasibility rationale.
- Report confidence intervals and effect sizes, not only point estimates or p-values.
- Select tests based on data type, pairing, distribution and experimental design; report assumptions and corrections for multiple comparisons where applicable.
- Use paired comparisons for matched scenarios when appropriate.
- Report all prespecified primary outcomes, failures and negative results. Clearly separate confirmatory from exploratory analysis.
- Avoid treating repeated random seeds on the same fixed dataset as independent real-world samples.

## 10. Synthetic-to-physical evidence ladder

Maintain explicit evidence classes:

- `SYNTHETIC_SPECIFIED`: generator and assumptions documented.
- `SYNTHETIC_GENERATED`: files actually generated and inventoried.
- `SYNTHETIC_TESTED`: generator, labels, integrity and diagnostics executed with recorded results.
- `SYNTHETIC_BENCHMARKED`: approved models/baselines evaluated on frozen group-disjoint data.
- `REAL_DATA_RIGHTS_CLEARED`: exact real assets passed provenance, privacy and commercial AI-training rights review.
- `REAL_DATA_TESTED`: real-data evaluation actually executed and recorded.
- `PHYSICAL_VALIDATED`: defined hardware/sensor configuration passed a documented physical protocol.
- `INDEPENDENTLY_VERIFIED`: an independent clean rerun or evaluator confirmed the specified evidence.

These are not interchangeable or automatically sequential. Synthetic success does not imply real-world performance. Physical validation does not automatically establish safety certification.

## 11. Reproducibility package

Every run must record, where applicable:

- Canonical topic ID and protocol revision.
- Repository URL, commit SHA and working-tree state.
- Dataset manifest, rights decision, split manifest and per-file SHA-256.
- Ground-truth generator version and label-schema revision.
- Model architecture/configuration, checkpoint hash, weight provenance and licence decision.
- Random seeds, deterministic settings, software/library versions, OS, hardware and runtime.
- Training/evaluation command, parameters, logs, metrics, confidence intervals and failure outputs.
- Test-set freeze identifier and leakage/negative-control audit reports.

If rights prevent publishing data or weights, publish permitted manifests, hashes, code, synthetic substitutes and exact reproduction instructions without violating restrictions.

## 12. Topic-level model configuration

Shared AI Core may supply reusable implementation modules, but every topic must own a configuration record containing:

- Canonical topic ID, RQ and hypothesis IDs.
- Input modalities and sensor forward model.
- Dataset version, group key and split manifest.
- Label schema, deterministic GT source and UNKNOWN policy.
- Model family, architecture, checkpoint provenance and trainable parameters.
- Baselines and tuning budget.
- Loss, optimiser, scheduler, batch size, epochs and seed where training applies.
- Metrics, confidence intervals, ablations, negative controls and OOD matrix.
- Uncertainty/abstention policy and compute budget.
- Evidence class, limitations and approval state.

No candidate architecture or pretrained weight is approved by inclusion in a shared list. Each weight must independently pass licence, provenance, origin/control, security and task-compatibility checks.

## 13. Twelve-topic implementation matrix

The following are mandatory topic-specific instantiations of the common standard, not new or replacement research topics. Exact canonical titles and scope remain controlled by the registry.

| Topic | Topic-specific model emphasis | Automatic GT / forward-model anchor | Essential evaluation emphasis |
|---|---|---|---|
| C01 | Vision classification | Procedural coconut appearance parameters and rendered pixels; labels only for defined observable appearance groups | Class balance, lighting/viewpoint OOD, confusion and abstention |
| C02 | Multi-view geometry / localisation | Known camera poses, calibrated projection and synthetic scene geometry | Pose/scale error, view-count ablation, occlusion and calibration shift |
| S01 | Terrain perception / traversability | Terrain geometry, contact/robot state and sensor observation simulation | Traversability error, uncertainty, terrain OOD and sensor fault |
| S02 | Topic-specific temporal/multimodal model | Deterministic simulator state and synchronized sensor streams per approved protocol | Temporal alignment, missing modality, drift and grouped environment split |
| H01 | Indoor perception | Known room/object geometry and procedural sensor placement | Room/layout OOD, false positives and privacy-preserving evaluation |
| H02 | Human-aware assistance / safe action proposal | Simulator-defined agent/object states and rule-verified action constraints | Negative controls, safe-hold/abstention and scenario generalisation |
| N01 | Multimodal handling-event reconstruction | Synthetic inertial/handling event states and sensor forward model | Event timing, class/sequence metrics, sensor orientation and dropout |
| N02 | Thermal residual modelling | Analytic thermal state/energy balance and synthetic sensor response | Parameter identifiability, residual detection, thermal drift and energy trade-off |
| V01 | Road/vehicle perception | Scene geometry, camera projection and defined vehicle/environment state | Weather/lighting OOD, distance/geometry error and false alarms |
| V02 | Topic-specific vehicle intelligence | Simulator-defined state and permitted vehicle/sensor telemetry | Fault/missing-signal robustness, calibration and advisory-only boundaries |
| M01 | Scooter/road perception | Road geometry, object state and camera/sensor forward model | Road-surface/weather OOD, detection/localisation error and latency |
| M02 | Scooter condition / mobility intelligence | Deterministic powertrain/vehicle state and sensor measurement model | Fault injection, sensor drift, uncertainty and advisory-only boundary |

**Important:** This matrix is a coverage checklist, not permission to redefine any topic. Before execution, reconcile every row against the exact registry title and its approved protocol. Where the existing canonical protocol assigns a different modality or task, the registry and approved protocol prevail; update this matrix through review rather than silently changing scope.

## 14. Publication and novelty gates

Before claiming novelty:
1. Search peer-reviewed literature, preprints, technical reports and patents using documented query strings and dates.
2. Identify the closest methods and compare claims element by element.
3. Separate a new application from a methodological contribution; application alone may not establish methodological novelty.
4. Check whether the claimed contribution is supported by controlled experiments and ablations.
5. Record unresolved overlap as HOLD; do not use "first", "novel" or "state of the art" without adequate evidence.

Before journal selection/submission, verify current category-specific JCR quartile and Scopus status, journal scope, editorial/review practices, and every fee for the selected route. The zero-cost requirement is a hard gate, not an assumption based on a journal's general policy.

## 15. Evidence status and release gates

Use the following states without skipping evidence:

- `DOCUMENTED`: requirements and protocol written.
- `IMPLEMENTED`: code/artifact exists in the repository.
- `TESTED`: execution occurred and logs/results are retained.
- `VALIDATED`: predefined acceptance criteria passed on the specified evidence class.
- `INDEPENDENTLY_VERIFIED`: independent rerun or review completed.

For each component, use `NOT YET VERIFIED`, `PASS`, `CONDITIONAL/HOLD` or `REJECT` as appropriate. A documentation update must never upgrade a runtime, dataset, training, benchmark, physical or novelty status.

### Minimum release gates

- **G0 — Scope and protocol:** canonical identity, RQ, hypotheses, maths, forward model, GT and metrics reviewed.
- **G1 — Data integrity and rights:** source-level rights, privacy, provenance, hashes, schema and group split checked.
- **G2 — Generator and GT:** runtime tests, invariants, distributions, label consistency and leakage checks pass.
- **G3 — Benchmark:** baselines, ablations, negative controls, OOD, uncertainty and statistical analysis executed.
- **G4 — Independent verification:** frozen artifacts and conclusions independently rerun/reviewed.
- **G5 — Physical evidence:** only where the research claim requires real sensor/hardware validation; protocol and configuration recorded.
- **G6 — Publication:** novelty review, limitations, reproducibility package and zero-cost journal route verified.

A topic may be reported as synthetic-only research when G5 is not feasible, provided the claims are explicitly limited to synthetic evidence. It must not be represented as physically validated.

## 16. Current portfolio status at adoption

This document implements the **standard and acceptance framework**, not the experiments. Based on the status snapshot supplied for this adoption:

| Item | Status |
|---|---|
| Canonical 12 topics and technical methods | DOCUMENTED |
| Synthetic-only and automatic-GT policies | APPROVED |
| Generator prototype | IMPLEMENTED (prototype; scope-specific runtime not yet verified) |
| Generator runtime tests | NOT YET VERIFIED |
| Generated 12-topic datasets | NOT YET VERIFIED |
| Topic-level mathematical and sensor-forward-model dossiers | NOT YET VERIFIED as a complete 12-topic set |
| Approved model weights | NOT YET VERIFIED |
| Training and baseline benchmarks | NOT YET VERIFIED |
| Ablation, negative-control and OOD benchmark results | NOT YET VERIFIED |
| Independent benchmark verification | NOT YET VERIFIED |
| Physical validation | NOT YET VERIFIED |
| Claim-level novelty clearance | NOT YET VERIFIED |
| Q1 publication readiness | NOT YET VERIFIED |

The first execution priority is to instantiate and audit the topic dossiers, then run the generator/ground-truth integrity gates, then execute fair classical/statistical baselines before admitting learned model weights. Do not begin expensive or unapproved training before data, rights, split and leakage gates pass.

## 17. Required per-topic artifacts

Each topic should eventually contain:

1. `research_question.md` — gap, RQ, hypotheses and claims.
2. `mathematical_sensor_model.md` — equations, units, forward model and assumptions.
3. `dataset_and_ground_truth.md` — provenance, rights, schema and deterministic label derivation.
4. `model_config.yaml` — model, baselines, training and compute configuration.
5. `split_manifest.json` — group-disjoint split identities.
6. `evaluation_plan.md` — metrics, ablations, controls, OOD and statistics.
7. `leakage_audit.json` — checks and disposition.
8. `experiment_record.json` — immutable run details and results.
9. `limitations_and_failures.md` — error analysis and claim boundaries.
10. `novelty_review.md` — literature/patent search and claim-level comparison.

Templates and validators may be shared, but each topic's values and evidence must be independently populated.

---

**Adoption rule:** This standard is the common quality floor for all 12 PUI89 research topics. It does not promise Q1 publication. Q1 suitability can only be assessed after the relevant research is executed, independently checked, compared with prior work and submitted to an appropriate journal.


## 12. PUI89 360° Engineering quality overlay

All twelve topic dossiers and their experiment configurations also follow [PUI89 360° Engineering](../../PUI89_360_DEGREE_ENGINEERING_STANDARD_V1_2026-12-22.md). Research quality endpoints must be evaluated alongside robustness, fault tolerance, privacy/security where applicable, energy, compute, thermal behaviour and lifecycle durability. The non-regression rule requires preservation of primary task quality against a prespecified fair baseline; safety, cybersecurity, privacy and reliability remain hard constraints. This overlay adds engineering tests to the existing topics and does not create a new topic. All new checks remain PROPOSED_NOT_RUN until evidence is retained.
