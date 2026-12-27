# PUI89 Zero-Omission Control Register — Q1 2027 / 12 Topics

**Register ID:** PUI89-Q1-ZOC-20261228  
**Revision:** 1.0  
**As-of date:** 28 December 2026  
**Authority:** Canonical 12-topic registry dated 19 December 2026; parallel Q1 sprint specification dated 20 December 2026; this register adds completeness control and does not change scientific scope.  
**Status:** CONTROL REGISTER IMPLEMENTED; execution evidence remains item-specific and must not be inferred from documentation or source presence.

## 1. Non-negotiable control rule

No PUI89 research item may be silently omitted, assumed complete, or advanced without evidence. Every requirement, source file, dataset, simulator, ground-truth rule, model, experiment, metric, figure, manuscript section, citation, licence, provenance record, hash, risk, test, dependency, approval, and release artifact must have an identifiable register entry.

A status is only as strong as its retained evidence. A source file or test definition is not proof that code ran; a synthetic output is not physical validation; a manuscript draft is not a submission; a journal quartile is not permanent.

### Status vocabulary

| Status | Meaning |
|---|---|
| NOT_ASSESSED | Item has not yet received an evidence review. |
| MISSING | Required item is absent. |
| BLOCKED | Cannot proceed until a named dependency is resolved. |
| HOLD | Deliberately stopped pending a scientific, legal, safety, or governance decision. |
| DOCUMENTED | Written specification exists; implementation is not implied. |
| IMPLEMENTED_UNTESTED | Source implementation exists; execution is not verified. |
| TEST_DEFINED_NOT_RUN | Test exists; no retained run evidence. |
| RUN_FAILED | Executed and failed; retain logs and issue reference. |
| TESTED_PASS | Executed against a recorded revision/environment and passed. |
| VALIDATED | Independent validation evidence and approval are retained. |
| NOT_APPLICABLE | Excluded with a written rationale and approval. |

Never use a generic "complete" state. Record revision/commit, evidence URI, test command/result, reviewer, date, and approval reference for every promoted status.

## 2. Canonical topic lock — exactly 12

The canonical registry remains the only authority for topic ID, product ownership, title, scope, automatic ground truth, and exclusions. This register intentionally uses the canonical working titles.

| ID | Product | Canonical research topic | Source/generator status observed in repository | Execution / scientific status |
|---|---|---|---|---|
| C01 | Coconut Harvest AI | Automatic Coconut Appearance-Group Classification under Visual Variations | Topic generator branch present; topic test definitions present | TEST NOT RUN; grouped-shift validity, novelty, baseline and manuscript evidence NOT VERIFIED |
| C02 | Coconut Harvest AI | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | Topic generator branch present; topic test definitions present | TEST NOT RUN; calibrated multi-view geometry/depth/instance GT vertical slice and validation NOT VERIFIED |
| S01 | PUI89 Sentinel | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | Topic generator branch present; topic test definitions present | TEST NOT RUN; declared robot envelope, terrain physics and uncertainty validation NOT VERIFIED |
| S02 | PUI89 Sentinel | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | Topic generator branch present; topic test definitions present | TEST NOT RUN; synchronized dynamics, attribution and fault-injection validation NOT VERIFIED |
| H01 | AI HOME | Privacy-Preserving Identity-Free Occupancy Estimation | Topic generator branch present; topic test definitions present | TEST NOT RUN; privacy threat model, occupancy validity and leakage evaluation NOT VERIFIED |
| H02 | AI HOME | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | Topic generator branch present; topic test definitions present | TEST NOT RUN; hazard/fault/contradiction coverage and evidence-sufficiency validation NOT VERIFIED |
| N01 | AI NOMAD | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | Topic generator branch present; topic test definitions present | TEST NOT RUN; contact/event timing, sensor synchronization and physical correlation NOT VERIFIED |
| N02 | AI NOMAD | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | Simplified thermal-RC generator branch and scope/fault/determinism tests present | TEST NOT RUN; physical calibration NOT VERIFIED; NOVELTY HOLD |
| V01 | PUI89 AI Global SUV | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | Topic generator branch present; topic test definitions present | TEST NOT RUN; geometry, scale, adverse-condition and real-world validity NOT VERIFIED |
| V02 | PUI89 AI Global SUV | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | Topic generator branch and fault/abstention tests present | TEST NOT RUN; prior warning-rate concern requires reproduction and diagnosis before advancement |
| M01 | AI Step-Through Scooter | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | Topic generator branch present; topic test definitions present | TEST NOT RUN; camera/road/water calibration and uncertainty validation NOT VERIFIED |
| M02 | AI Step-Through Scooter | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | Topic generator branch present; topic test definitions present | TEST NOT RUN; declared dynamics envelope, model validity and fault discrimination NOT VERIFIED |

**Important:** "generator branch present" and "test definitions present" are repository-source observations only. They do not assert that all topic-specific high-fidelity simulators, calibrated sensors, models, experiments, or tests have been executed. The existing fast-track runner produces structured procedural synthetic records; it explicitly does not create rendered RGB/video, CAD/mesh, physical sensor captures, or simulator-fidelity evidence.

## 3. Per-topic work-package register — 84 control cells

Create and maintain the following seven work-package records for **each** topic ID above. The stable work-package IDs are `<TOPIC>-WP-A` through `<TOPIC>-WP-G`. All twelve topics must have all seven records; a missing row is a control failure.

| Work package | Required contents | Acceptance evidence | Current portfolio baseline |
|---|---|---|---|
| WP-A Novelty / prior art | Atomic claims; closest papers, preprints, theses, standards, datasets and patent claims/families; search strings/date; full-text review; negative evidence; differentiation and falsification | Claim-level literature + patent matrix; reproducible search log; signed PASS/HOLD/REJECT decision | HOLD / NOT CLEARED for all 12 until topic-specific review proves otherwise |
| WP-B Research design | Research question, hypothesis, unit of analysis, assumptions, operating envelope, endpoints, controls, exclusions, statistical plan, preregistration and stopping rule | Approved protocol revision; traceable hypothesis-to-metric mapping | NOT_ASSESSED per-topic approval |
| WP-C Data rights / provenance | Source and origin; exact file/asset; commercial-use, AI-training, derivative and publication rights; privacy/ethics; supplier/model ownership/control where applicable; SHA-256; retention and exclusion | Approved asset manifest; source evidence; file hash verification; privacy/rights review | NOT_APPROVED until file-level evidence exists; no unknown rights admitted |
| WP-D Generator / deterministic GT | Topic-specific simulator; sensor model; units/coordinate frames/time; latent truth separation; deterministic seeds; UNKNOWN behavior; physical/geometry invariants; scenario coverage | Versioned generator; GT rule specification; schema validator; deterministic rerun; invariant and oracle-leakage tests | Structured generator branches present; complete topic-specific fidelity/GT audit NOT RUN |
| WP-E Baseline / experiments | Rule/geometry/physics baseline; learned method only if justified; locked grouped splits; ablations; negative controls; OOD/fault tests; calibration; uncertainty; selective risk; compute and failure analysis | Reproducible run manifests, raw outputs, metrics, confidence intervals/effect sizes, plots and independent rerun | NOT RUN / NOT VERIFIED |
| WP-F Manuscript / evidence | Title/abstract; introduction; claim-level related work; methods; data/GT; protocol; results only from outputs; discussion; limitations; reproducibility; references; claim-to-evidence ledger | Versioned manuscript; citation audit; all quantitative claims linked to retained outputs; figure/table source files | NOT_ASSESSED per-topic; no submission-ready claim |
| WP-G Journal / submission | Scope fit; current category/year-specific Q1 verification; article type; fees/APC/waiver; ethics, data/code, authorship and declarations; cover letter; supplements; submission checklist | Dated journal evidence; fee feasibility; completed checklist; final author approval; submission receipt if submitted | NOT_ASSESSED; no submission claimed |

### 3.1 Explicit 84-row topic × work-package ledger

Each row below is an individually addressable control record. Statuses are conservative repository-level baselines as of 28 December 2026, not proof of scientific completion. Update a row only with exact revision, evidence URI, date, reviewer and acceptance result.

| Control ID | Topic ID | Work package | Initial status | Evidence / next required action |
|---|---|---|---|---|
| C01-WP-A | C01 | Novelty / prior art | HOLD | Canonical registry: G1 novelty HOLD; claim-level review evidence still required. |
| C01-WP-B | C01 | Research design | NOT_ASSESSED | Topic-specific approved protocol evidence not audited in this pass. |
| C01-WP-C | C01 | Data rights / provenance | NOT_ASSESSED | No asset-level approved rights manifest asserted. |
| C01-WP-D | C01 | Generator / deterministic GT | IMPLEMENTED_UNTESTED | src/pui89_core/topic_generators.py; structured branch present; fidelity and GT audit not run. |
| C01-WP-E | C01 | Baseline / experiments | TEST_DEFINED_NOT_RUN | tests/test_topic_generators.py and research_tools/run_q1_fasttrack_parallel.py exist; execution/results not verified. |
| C01-WP-F | C01 | Manuscript / evidence | NOT_ASSESSED | Topic-specific complete manuscript and claim-to-evidence packet not audited. |
| C01-WP-G | C01 | Journal / submission | NOT_ASSESSED | Current journal Q1 status, fees and submission package not verified. |
| C02-WP-A | C02 | Novelty / prior art | HOLD | Canonical registry: G1 novelty HOLD; claim-level review evidence still required. |
| C02-WP-B | C02 | Research design | NOT_ASSESSED | Topic-specific approved protocol evidence not audited in this pass. |
| C02-WP-C | C02 | Data rights / provenance | NOT_ASSESSED | No asset-level approved rights manifest asserted. |
| C02-WP-D | C02 | Generator / deterministic GT | IMPLEMENTED_UNTESTED | src/pui89_core/topic_generators.py; structured branch present; fidelity and GT audit not run. |
| C02-WP-E | C02 | Baseline / experiments | TEST_DEFINED_NOT_RUN | tests/test_topic_generators.py and research_tools/run_q1_fasttrack_parallel.py exist; execution/results not verified. |
| C02-WP-F | C02 | Manuscript / evidence | NOT_ASSESSED | Topic-specific complete manuscript and claim-to-evidence packet not audited. |
| C02-WP-G | C02 | Journal / submission | NOT_ASSESSED | Current journal Q1 status, fees and submission package not verified. |
| S01-WP-A | S01 | Novelty / prior art | HOLD | Canonical registry: G1 novelty HOLD; claim-level review evidence still required. |
| S01-WP-B | S01 | Research design | NOT_ASSESSED | Topic-specific approved protocol evidence not audited in this pass. |
| S01-WP-C | S01 | Data rights / provenance | NOT_ASSESSED | No asset-level approved rights manifest asserted. |
| S01-WP-D | S01 | Generator / deterministic GT | IMPLEMENTED_UNTESTED | src/pui89_core/topic_generators.py; structured branch present; fidelity and GT audit not run. |
| S01-WP-E | S01 | Baseline / experiments | TEST_DEFINED_NOT_RUN | tests/test_topic_generators.py and research_tools/run_q1_fasttrack_parallel.py exist; execution/results not verified. |
| S01-WP-F | S01 | Manuscript / evidence | NOT_ASSESSED | Topic-specific complete manuscript and claim-to-evidence packet not audited. |
| S01-WP-G | S01 | Journal / submission | NOT_ASSESSED | Current journal Q1 status, fees and submission package not verified. |
| S02-WP-A | S02 | Novelty / prior art | HOLD | Canonical registry: G1 novelty HOLD; claim-level review evidence still required. |
| S02-WP-B | S02 | Research design | NOT_ASSESSED | Topic-specific approved protocol evidence not audited in this pass. |
| S02-WP-C | S02 | Data rights / provenance | NOT_ASSESSED | No asset-level approved rights manifest asserted. |
| S02-WP-D | S02 | Generator / deterministic GT | IMPLEMENTED_UNTESTED | src/pui89_core/topic_generators.py; structured branch present; fidelity and GT audit not run. |
| S02-WP-E | S02 | Baseline / experiments | TEST_DEFINED_NOT_RUN | tests/test_topic_generators.py and research_tools/run_q1_fasttrack_parallel.py exist; execution/results not verified. |
| S02-WP-F | S02 | Manuscript / evidence | NOT_ASSESSED | Topic-specific complete manuscript and claim-to-evidence packet not audited. |
| S02-WP-G | S02 | Journal / submission | NOT_ASSESSED | Current journal Q1 status, fees and submission package not verified. |
| H01-WP-A | H01 | Novelty / prior art | HOLD | Canonical registry: G1 novelty HOLD; claim-level review evidence still required. |
| H01-WP-B | H01 | Research design | NOT_ASSESSED | Topic-specific approved protocol evidence not audited in this pass. |
| H01-WP-C | H01 | Data rights / provenance | NOT_ASSESSED | No asset-level approved rights manifest asserted. |
| H01-WP-D | H01 | Generator / deterministic GT | IMPLEMENTED_UNTESTED | src/pui89_core/topic_generators.py; structured branch present; fidelity and GT audit not run. |
| H01-WP-E | H01 | Baseline / experiments | TEST_DEFINED_NOT_RUN | tests/test_topic_generators.py and research_tools/run_q1_fasttrack_parallel.py exist; execution/results not verified. |
| H01-WP-F | H01 | Manuscript / evidence | NOT_ASSESSED | Topic-specific complete manuscript and claim-to-evidence packet not audited. |
| H01-WP-G | H01 | Journal / submission | NOT_ASSESSED | Current journal Q1 status, fees and submission package not verified. |
| H02-WP-A | H02 | Novelty / prior art | HOLD | Canonical registry: G1 novelty HOLD; claim-level review evidence still required. |
| H02-WP-B | H02 | Research design | NOT_ASSESSED | Topic-specific approved protocol evidence not audited in this pass. |
| H02-WP-C | H02 | Data rights / provenance | NOT_ASSESSED | No asset-level approved rights manifest asserted. |
| H02-WP-D | H02 | Generator / deterministic GT | IMPLEMENTED_UNTESTED | src/pui89_core/topic_generators.py; structured branch present; fidelity and GT audit not run. |
| H02-WP-E | H02 | Baseline / experiments | TEST_DEFINED_NOT_RUN | tests/test_topic_generators.py and research_tools/run_q1_fasttrack_parallel.py exist; execution/results not verified. |
| H02-WP-F | H02 | Manuscript / evidence | NOT_ASSESSED | Topic-specific complete manuscript and claim-to-evidence packet not audited. |
| H02-WP-G | H02 | Journal / submission | NOT_ASSESSED | Current journal Q1 status, fees and submission package not verified. |
| N01-WP-A | N01 | Novelty / prior art | HOLD | Canonical registry: G1 novelty HOLD; claim-level review evidence still required. |
| N01-WP-B | N01 | Research design | NOT_ASSESSED | Topic-specific approved protocol evidence not audited in this pass. |
| N01-WP-C | N01 | Data rights / provenance | NOT_ASSESSED | No asset-level approved rights manifest asserted. |
| N01-WP-D | N01 | Generator / deterministic GT | IMPLEMENTED_UNTESTED | src/pui89_core/topic_generators.py; structured branch present; fidelity and GT audit not run. |
| N01-WP-E | N01 | Baseline / experiments | TEST_DEFINED_NOT_RUN | tests/test_topic_generators.py and research_tools/run_q1_fasttrack_parallel.py exist; execution/results not verified. |
| N01-WP-F | N01 | Manuscript / evidence | NOT_ASSESSED | Topic-specific complete manuscript and claim-to-evidence packet not audited. |
| N01-WP-G | N01 | Journal / submission | NOT_ASSESSED | Current journal Q1 status, fees and submission package not verified. |
| N02-WP-A | N02 | Novelty / prior art | HOLD | Canonical registry: G1 novelty HOLD; claim-level review evidence still required. |
| N02-WP-B | N02 | Research design | NOT_ASSESSED | Topic-specific approved protocol evidence not audited in this pass. |
| N02-WP-C | N02 | Data rights / provenance | NOT_ASSESSED | No asset-level approved rights manifest asserted. |
| N02-WP-D | N02 | Generator / deterministic GT | IMPLEMENTED_UNTESTED | src/pui89_core/topic_generators.py; structured branch present; fidelity and GT audit not run. |
| N02-WP-E | N02 | Baseline / experiments | TEST_DEFINED_NOT_RUN | tests/test_topic_generators.py and research_tools/run_q1_fasttrack_parallel.py exist; execution/results not verified. |
| N02-WP-F | N02 | Manuscript / evidence | NOT_ASSESSED | Topic-specific complete manuscript and claim-to-evidence packet not audited. |
| N02-WP-G | N02 | Journal / submission | NOT_ASSESSED | Current journal Q1 status, fees and submission package not verified. |
| V01-WP-A | V01 | Novelty / prior art | HOLD | Canonical registry: G1 novelty HOLD; claim-level review evidence still required. |
| V01-WP-B | V01 | Research design | NOT_ASSESSED | Topic-specific approved protocol evidence not audited in this pass. |
| V01-WP-C | V01 | Data rights / provenance | NOT_ASSESSED | No asset-level approved rights manifest asserted. |
| V01-WP-D | V01 | Generator / deterministic GT | IMPLEMENTED_UNTESTED | src/pui89_core/topic_generators.py; structured branch present; fidelity and GT audit not run. |
| V01-WP-E | V01 | Baseline / experiments | TEST_DEFINED_NOT_RUN | tests/test_topic_generators.py and research_tools/run_q1_fasttrack_parallel.py exist; execution/results not verified. |
| V01-WP-F | V01 | Manuscript / evidence | NOT_ASSESSED | Topic-specific complete manuscript and claim-to-evidence packet not audited. |
| V01-WP-G | V01 | Journal / submission | NOT_ASSESSED | Current journal Q1 status, fees and submission package not verified. |
| V02-WP-A | V02 | Novelty / prior art | HOLD | Canonical registry: G1 novelty HOLD; claim-level review evidence still required. |
| V02-WP-B | V02 | Research design | NOT_ASSESSED | Topic-specific approved protocol evidence not audited in this pass. |
| V02-WP-C | V02 | Data rights / provenance | NOT_ASSESSED | No asset-level approved rights manifest asserted. |
| V02-WP-D | V02 | Generator / deterministic GT | IMPLEMENTED_UNTESTED | src/pui89_core/topic_generators.py; structured branch present; fidelity and GT audit not run. |
| V02-WP-E | V02 | Baseline / experiments | TEST_DEFINED_NOT_RUN | tests/test_topic_generators.py and research_tools/run_q1_fasttrack_parallel.py exist; execution/results not verified. |
| V02-WP-F | V02 | Manuscript / evidence | NOT_ASSESSED | Topic-specific complete manuscript and claim-to-evidence packet not audited. |
| V02-WP-G | V02 | Journal / submission | NOT_ASSESSED | Current journal Q1 status, fees and submission package not verified. |
| M01-WP-A | M01 | Novelty / prior art | HOLD | Canonical registry: G1 novelty HOLD; claim-level review evidence still required. |
| M01-WP-B | M01 | Research design | NOT_ASSESSED | Topic-specific approved protocol evidence not audited in this pass. |
| M01-WP-C | M01 | Data rights / provenance | NOT_ASSESSED | No asset-level approved rights manifest asserted. |
| M01-WP-D | M01 | Generator / deterministic GT | IMPLEMENTED_UNTESTED | src/pui89_core/topic_generators.py; structured branch present; fidelity and GT audit not run. |
| M01-WP-E | M01 | Baseline / experiments | TEST_DEFINED_NOT_RUN | tests/test_topic_generators.py and research_tools/run_q1_fasttrack_parallel.py exist; execution/results not verified. |
| M01-WP-F | M01 | Manuscript / evidence | NOT_ASSESSED | Topic-specific complete manuscript and claim-to-evidence packet not audited. |
| M01-WP-G | M01 | Journal / submission | NOT_ASSESSED | Current journal Q1 status, fees and submission package not verified. |
| M02-WP-A | M02 | Novelty / prior art | HOLD | Canonical registry: G1 novelty HOLD; claim-level review evidence still required. |
| M02-WP-B | M02 | Research design | NOT_ASSESSED | Topic-specific approved protocol evidence not audited in this pass. |
| M02-WP-C | M02 | Data rights / provenance | NOT_ASSESSED | No asset-level approved rights manifest asserted. |
| M02-WP-D | M02 | Generator / deterministic GT | IMPLEMENTED_UNTESTED | src/pui89_core/topic_generators.py; structured branch present; fidelity and GT audit not run. |
| M02-WP-E | M02 | Baseline / experiments | TEST_DEFINED_NOT_RUN | tests/test_topic_generators.py and research_tools/run_q1_fasttrack_parallel.py exist; execution/results not verified. |
| M02-WP-F | M02 | Manuscript / evidence | NOT_ASSESSED | Topic-specific complete manuscript and claim-to-evidence packet not audited. |
| M02-WP-G | M02 | Journal / submission | NOT_ASSESSED | Current journal Q1 status, fees and submission package not verified. |


## 4. Shared portfolio work packages — run in parallel

These shared controls support all 12 topics but do not replace topic-specific evidence.

| Shared ID | Control area | Required deliverable | Status at register creation |
|---|---|---|---|
| SH-01 | Canonical registry integrity | Exactly 12 unique IDs, product/title/scope/GT/boundary consistency across source, tests, docs and website | Registry source exists; full cross-artifact re-audit required |
| SH-02 | Generator inventory | One explicit generator-to-topic mapping for all 12; no retired scope; input/GT separation | 12 branches observed; full semantic review required |
| SH-03 | Test inventory | Unit, schema, deterministic, GT, UNKNOWN, leakage, physical/geometry invariant, grouped-split and regression tests | Definitions present; execution NOT VERIFIED |
| SH-04 | Synthetic data quality | Per-topic scenario coverage, boundary cases, distribution checks, class/condition balance and limitations | NOT RUN |
| SH-05 | Rights and origin gate | File-level rights and privacy; exclude China-origin/control restricted technology, models, weights, hardware, sensors, compute, cloud and critical dependencies | Policy documented; each asset still requires evidence |
| SH-06 | Provenance and integrity | SHA-256, immutable manifests, generator/version/seed, source and environment metadata | Tooling documented; actual run manifests NOT VERIFIED |
| SH-07 | Leakage and split integrity | Episode/family/group-level splits; duplicate and near-duplicate checks; no train/test scenario leakage | NOT RUN |
| SH-08 | Shared reliability evaluation | PIRB mapping, fault/abstention, recovery, calibration and reproducibility | DOCUMENTED / PROPOSED; benchmark execution NOT VERIFIED |
| SH-09 | Security and privacy | Threat model, data minimization, secrets/dependency review, cybersecurity-by-design | Documentation exists; per-topic/product implementation audit required |
| SH-10 | Reproducibility | Exact commands, Python/runtime/OS, dependencies, seeds, commit, outputs, logs and hashes | Standard documented; run evidence NOT VERIFIED |
| SH-11 | Manuscript portfolio | 12 paper folders/skeletons, reference ledger, figure/table source and claim ledger | Per-topic inventory NOT ASSESSED |
| SH-12 | Journal portfolio | Topic-to-journal fit, current Q1 evidence, fees, deadlines, author instructions | NOT ASSESSED |
| SH-13 | Website/repository parity | English/Thai parity, canonical topic IDs, valid local links, no stale N02 scope or unsupported status claims | Partial docs/source observed; full link/deployment check NOT VERIFIED |
| SH-14 | Independent review | Reviewer assignment, conflict disclosure, review checklist, findings and closure evidence | NOT ASSIGNED / NOT VERIFIED |
| SH-15 | Release/archive | Versioned source, manifests, reports, manuscript package, supplementary files and final checksum inventory | NOT READY |

## 5. Required per-topic evidence packet

Every topic must have its own evidence folder or equivalent versioned artifact set. Minimum index:

1. `00_scope_and_change_log` — canonical ID/title, product, boundary, revision, owner, approvals.
2. `01_novelty` — claim decomposition, literature search log, full-text review, patent-family/claim matrix, closest-work comparison, novelty decision.
3. `02_protocol` — hypotheses, assumptions, endpoints, scenario design, splits, metrics, statistical plan and preregistration.
4. `03_rights_and_provenance` — asset-level rights, source/origin, privacy review, ownership/control checks, SHA-256 manifest and exclusions.
5. `04_generator_and_ground_truth` — code revision, simulator assumptions, sensor model, coordinate/time/unit definitions, latent truth, observable inputs, UNKNOWN rules and validators.
6. `05_tests` — commands, environment, test output, deterministic reruns, leakage report, failure/issue references.
7. `06_experiments` — run manifest, baselines, ablations, fault/OOD, calibration, statistical outputs, compute and failure cases.
8. `07_figures_and_tables` — editable source, generation script, raw-data references, captions and checksum.
9. `08_manuscript` — complete manuscript, references, claim-to-evidence ledger, limitations and reproducibility.
10. `09_journal_and_submission` — current journal evidence, fees, author checklist, cover letter, declarations, approval and receipt.
11. `10_independent_review` — reviewer, review findings, responses and closure evidence.
12. `11_release_archive` — release manifest, checksums, version, provenance and final audit.

Missing folders or required artifacts must be recorded as MISSING or NOT_ASSESSED, never silently omitted.

## 6. Parallel execution order and critical-path policy

Start independent work immediately; do not serialize unrelated tasks:

- **Lane 1 — all 12:** canonical identity/scope and generator/test inventory.
- **Lane 2 — all 12:** literature + patent claim screening (WP-A), protocol review (WP-B), manuscript skeleton/index (WP-F) and journal-fee discovery (WP-G).
- **Lane 3 — all 12:** rights/provenance admission (WP-C), synthetic scenario/GT review (WP-D) and test design (WP-E).
- **Lane 4 — all 12:** deterministic pilot, regression tests, leakage checks and baseline execution once Lane 3 gates pass.
- **Lane 5 — all 12:** ablation, fault/OOD, statistical analysis and manuscript result generation after reproducible pilot outputs exist.
- **Lane 6 — rolling release:** independent review and journal submission for each topic only after every mandatory gate passes.

Implementation cohorts may be used to allocate attention, but all 12 novelty reviews and all 12 completeness registers must proceed concurrently. A blocker in one topic must not block unrelated topics. A shared infrastructure defect blocks only the dependent work packages and must be recorded with dependency links.

### Priority cohort (implementation efficiency only)

- Cohort A: N01, S02, M02, V02, H02.
- Cohort B: C02, S01, V01, M01.
- Cohort C: C01, H01.
- N02: thermal implementation, identifiability analysis and novelty review proceed independently; novelty remains HOLD until claim-level evidence supports a decision.

This is not a novelty ranking or a predetermined publication order.

## 7. Mandatory release gates

| Gate | Required PASS evidence | Failure consequence |
|---|---|---|
| G0 Scope lock | Canonical ID/product/title/scope and boundaries agree | Stop affected work; change control required |
| G1 Novelty | Claim-level literature and patent review; defensible gap and falsification test | HOLD or REJECT; do not claim novelty |
| G2 Design | Approved protocol, GT source, metrics, splits and statistical plan | No result claims |
| G3 Rights / privacy | All used assets explicitly approved; privacy/ethics resolved | Exclude asset; block training/publication use |
| G4 Implementation / GT | Reproducible generator, input/GT separation, validators and UNKNOWN behavior | No baseline/model training |
| G5 Test | Recorded tests pass on exact commit/environment; deterministic and leakage audits pass | Fix and rerun; do not mark TESTED |
| G6 Experiment | Baselines, ablations, negative controls, robustness and statistics complete | No performance claim |
| G7 Manuscript | All claims trace to evidence; references, limitations and reproducibility complete | No submission |
| G8 Journal / fees | Current journal fit/Q1/category evidence and zero-budget fee route verified | Choose another eligible venue or HOLD |
| G9 Independent review | Findings resolved with evidence and approval | No release |
| G10 Submission | Final files, declarations, author approval and submission receipt | Do not claim submitted |

Gates are per-topic. A topic can progress independently; no portfolio-wide blanket PASS is permitted.

## 8. V02 warning investigation — P0

The earlier reported warning-eligible rate of 3/1,000 is a lead requiring reproduction, not a confirmed defect or an acceptable threshold.

Required sequence:
1. Locate the exact report, generator revision, seed, command and warning definition.
2. Reproduce the same run and retain raw records.
3. Stratify warning cases by sensor age, quality, modality count, timestamp skew, estimate spread, fault injection and true simulator state.
4. Verify no oracle leakage, hidden-state access, invalid label, or mismatch between warning eligibility and UNKNOWN/abstention rules.
5. Add a regression test for every confirmed failure mode.
6. Re-run the exact original seed and an independent seed set.
7. Record PASS/HOLD with evidence; do not suppress warnings by changing thresholds solely to improve the rate.

Until this investigation is complete, V02 remains BLOCKED for claims that depend on the affected warning behavior. Independent V02 work packages (literature, protocol and rights review) may continue.

## 9. N02 novelty and thermal-model guardrails

N02 remains the canonical thermal-model residual / cooling-degradation topic. The simplified thermal-RC generator is not a calibrated luggage thermal model. Required before advancement:
- derive parameter ranges from traceable non-China-origin component and system specifications or clearly label them as assumed;
- analyze identifiability between heatsink resistance, fan efficiency and airflow obstruction;
- test ambient/workload/fan-command confounding and residual false alarms;
- separate simulator-only latent degradation state and true temperature from model inputs;
- retain stale/faulty telemetry as UNKNOWN;
- compare claim-level novelty against thermal observers, RC models, residual fault diagnosis, fan/airflow monitoring and energy-aware cooling;
- reject or redesign if a defensible novel contribution cannot be established.

No physical thermal safety or product performance claim is permitted from this simplified simulation.

## 10. Q1 2027 rolling schedule

| Window | Parallel objective | Exit evidence |
|---|---|---|
| 28–31 Dec 2026 | Establish full register; audit source/docs/tests; open 84 WP records; reproduce known blockers | Register coverage, issue/dependency list and evidence inventory |
| Jan 2027 | Complete G1/G2/G3 screening; validate deterministic pilot/GT; fix critical generator/test defects | Topic-specific novelty decisions, approved protocols, rights manifests, reproducible pilot logs |
| Feb 2027 | Baselines, grouped splits, ablations, fault/OOD, uncertainty and statistical analysis | Complete run manifests, raw outputs, tables/figures and failure analysis |
| Mar 2027 | Manuscript completion, independent review, journal/fee verification and rolling submission | Per-topic G0–G10 evidence and submission receipts where submitted |

Dates are planning targets, not claims of completion or guaranteed acceptance. Submit only the first topic that independently passes all mandatory gates; continue other topics in parallel.

## 11. Pre-handoff completeness audit

Before any progress report, contractor handoff, paper submission, repository release or "complete" claim, check all boxes and attach evidence:

- [ ] Exactly 12 canonical topics; no duplicate, missing, retired or silently renamed ID.
- [ ] 84 topic work-package records exist (12 × WP-A…WP-G).
- [ ] All shared controls SH-01…SH-15 have status, owner, dependencies and evidence.
- [ ] Every required artifact in Section 5 is present or explicitly marked MISSING / NOT_ASSESSED / NOT_APPLICABLE with rationale.
- [ ] Every dependency and blocker has an ID, owner, impact and closure evidence.
- [ ] All used data/assets have file-level rights, origin, privacy and SHA-256 evidence.
- [ ] All generator inputs, latent truth, sensor models, units, frames, time and UNKNOWN rules are documented.
- [ ] Tests are tied to exact commit/environment and have retained logs; definitions alone are not passes.
- [ ] Train/validation/test splits are group/family leakage-resistant and independently audited.
- [ ] All quantitative claims, plots and tables trace to raw run outputs and scripts.
- [ ] All citations and patent references are claim-level checked.
- [ ] Limitations, synthetic-only boundaries and non-validation statements are explicit.
- [ ] Journal scope, Q1 category/year and all mandatory/optional fees are verified at decision time.
- [ ] Independent review findings are closed.
- [ ] Final release manifest and checksum inventory are complete.

**Audit result:** PASS only when every applicable item has evidence. Otherwise report the exact MISSING, BLOCKED, HOLD, NOT_ASSESSED and NOT_VERIFIED items. Never convert an unknown status into a pass.

## 12. Current evidence boundary at creation

Verified from repository source inspection for this register:
- canonical 12-topic registry file exists;
- structured topic generator source contains all 12 topic branches;
- topic-specific test definitions are present in the repository;
- local fast-track runner describes 12 synthetic topic artifacts and a 72-cell matrix (12 primary assignments + 60 transfer-review lanes);
- the runner documentation explicitly states that structured synthetic records are not rendered RGB/video, CAD/mesh, physical sensor captures or simulator-fidelity evidence;
- the parallel Q1 sprint specification PR #280 is merged.

Not verified by this register:
- local execution of the test suite or fast-track pipeline;
- successful dataset generation/audit on a current commit;
- all-topic simulator fidelity, calibrated geometry or physical parameter validity;
- claim-level novelty PASS for any topic;
- rights approval for any specific external asset;
- trained/validated models, real-world or physical validation;
- completed manuscripts, current Q1 journal eligibility, fee waiver or submission.

**This register is a completeness-control implementation, not evidence that research experiments or papers are complete.**
