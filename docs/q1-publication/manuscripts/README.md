# PUI89 — January 2027 Full-Paper Draft Programme

**Programme target:** 12 evidence-gated full-paper drafts by 31 January 2027.  
**Execution mode:** 12 topics in parallel; maximum speed within zero-cost and evidence-integrity controls.  
**Current status:** DRAFT SCAFFOLDS CREATED / EMPIRICAL EXECUTION NOT VERIFIED.  
**Branch:** `docs/full-spectrum-section1-camera-free-section2-policy-20261221`

## 1. Manuscript set

| Topic | Working title | Draft |
|---|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations | [Draft](C01_FULL_PAPER_DRAFT_V0.1.md) |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | [Draft](C02_FULL_PAPER_DRAFT_V0.1.md) |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | [Draft](S01_FULL_PAPER_DRAFT_V0.1.md) |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | [Draft](S02_FULL_PAPER_DRAFT_V0.1.md) |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation | [Draft](H01_FULL_PAPER_DRAFT_V0.1.md) |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | [Draft](H02_FULL_PAPER_DRAFT_V0.1.md) |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | [Draft](N01_FULL_PAPER_DRAFT_V0.1.md) |
| N02 | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | [Draft](N02_FULL_PAPER_DRAFT_V0.1.md) |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | [Draft](V01_FULL_PAPER_DRAFT_V0.1.md) |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | [Draft](V02_FULL_PAPER_DRAFT_V0.1.md) |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | [Draft](M01_FULL_PAPER_DRAFT_V0.1.md) |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | [Draft](M02_FULL_PAPER_DRAFT_V0.1.md) |

## 2. Work completed in this documentation tranche

- Created 12 topic-specific manuscript draft files using the existing approved research dossiers.
- Preserved each topic's canonical research question, scope boundary, mathematical formulation, sensor forward model, deterministic synthetic-GT strategy, baseline plan, ablations, negative controls, group split, OOD plan and statistical plan where present in its dossier.
- Added full-paper sections for Abstract, Introduction, Related Work, Methods, Experimental Design, Results, Discussion, Conclusion, Reproducibility, Ethics, Declarations and References.
- Results are explicitly marked NOT YET AVAILABLE; no metrics, citations, performance claims or conclusions have been fabricated.
- Added `research_tools/check_12topic_manuscript_readiness.py` and a regression test; these have been committed but not executed in this session.
- Normalized M01/M02 experiment YAML to the canonical no-annotation/no-pseudo-label, group-disjoint, rights and physical-evidence gate schema.
- Corrected the local environment preflight to match the project Python minimum of 3.10.
- Kept N02 novelty status HOLD; its draft is not novelty clearance.
- Kept synthetic and physical evidence separate. No physical-validation claim is made.

## 2A. Current synthetic-generator boundary

The currently implemented `src/pui89_core/topic_generators.py` emits structured procedural JSON records with inputs and deterministic ground truth. The current integrated pipeline does **not** emit rendered RGB/video, CAD/mesh files or physical sensor captures. It can support structured synthetic-protocol checks and a classical nearest-centroid baseline on permitted fields; it cannot yet establish image-based perception performance, sensor fidelity, simulator fidelity or real-world accuracy. C01/C02/V01/M01 image-based claims and any raw physical sensor claims require modality-faithful generators or rights-approved measured data and separate audits. This limitation is now disclosed in all 12 manuscript drafts.

## 3. Parallel execution lanes

| Lane | Topics | Immediate work package |
|---|---|---|
| Agriculture / 3D perception | C01, C02 | Verify topic generators, scene/appearance assumptions, deterministic GT and geometry tests |
| Quadruped robotics | S01, S02 | Verify terrain/contact and vibration/fault forward models; check simulator assumptions |
| Home sensing | H01, H02 | Verify privacy-preserving occupancy and fault-aware hazard-state generators |
| Mobile luggage | N01, N02 | Verify rigid-body event simulator and thermal-network assumptions; N02 novelty HOLD |
| Vehicle perception | V01, V02 | Verify road/water geometry, timestamp alignment, sensor-fault and abstention logic |
| Two-wheel mobility | M01, M02 | Verify rider-view depth geometry and two-wheel dynamics/fault model |

All 12 topic work packages remain independent for labels, splits, evaluation and claims. No cross-topic ground-truth inheritance is allowed.

## 4. January 2027 execution sequence

1. **Draft foundation:** confirm canonical titles, scope, RQ/H0/H1, primary endpoints and author metadata for all 12.
2. **Implementation verification:** run source/config validators and topic-level tests; resolve failures before data generation.
3. **Synthetic generation:** execute all 12 topic generators on local CPU; retain per-topic JSONL files, generator metadata, seeds and manifests.
4. **Independent audit:** verify schema, deterministic GT invariants, UNKNOWN semantics, SHA-256, group splits and leakage controls.
5. **Baseline evaluation:** only after dataset and audit gates pass; use predeclared CPU baselines, report synthetic-label agreement only, and retain code/metrics/logs.
6. **Robustness and statistics:** run frozen ablations, negative controls, OOD/fault sweeps, calibration, risk–coverage and scenario-level confidence intervals.
7. **Manuscript completion:** insert only measured results, revise discussion/conclusion, complete verified literature and claim-level novelty reviews.
8. **Submission screening:** verify current journal scope, category-specific JCR/Scopus quartile, indexing, peer-review practice and all author charges. Require $0 APC, $0 submission fee and no mandatory page/publication charges.

## 5. Hard evidence gates

| Gate | Required artifact | Advancement rule |
|---|---|---|
| DOCUMENTED | Protocol, equations, assumptions, config | Does not imply implementation |
| IMPLEMENTED | Source code, tests, reproducible run command | Do not advance on documentation alone |
| DATA GENERATED | Actual files, manifest, seed, generator version, SHA-256 | No placeholder files |
| AUDITED | Structural/semantic report, split/leakage report, hashes | Must PASS before baseline |
| BASELINED | Executed baseline report, code version, logs, metrics | Synthetic agreement is not real-world accuracy |
| TESTED | Ablations, negative controls, OOD, uncertainty, statistics | Include failures and UNKNOWN coverage |
| INDEPENDENTLY REPRODUCED | Independent rerun and comparison record | No self-attestation |
| VALIDATED | Evidence matched to claim; physical claims require physical evidence | No simulation-to-physical overclaim |
| Q1 SUBMISSION READY | Complete paper, novelty clearance, journal/fee verification | $0 total mandatory publication charges |

## 6. Non-negotiable controls

- Zero-cost only: no paid API, cloud/GPU, paid service, purchase or Kaggle.
- No GitHub Actions or unapproved workflows; local CPU execution only unless separately authorized.
- No human annotation, manual label correction, AI pseudo-labels or model predictions as ground truth.
- Unsupported or unobservable targets remain `UNKNOWN`.
- Synthetic, real-world measured and physical-validation evidence remain separately identified.
- Preserve raw generated files, exact commands, logs, manifests, SHA-256 and failures.
- Never fabricate metrics, sample sizes, citations, journal quartiles or completed stages.
- Cross-product transfer lanes are screening plans only; no inherited labels or validation.

## 7. Current honest status

- 12 manuscript draft scaffolds: **CREATED**.
- 12 topic dossiers and experiment configurations: **EXISTING / DOCUMENTED**.
- Full repository checkout in an executable local runtime: **NOT AVAILABLE IN THIS execution session**.
- Dataset generation, audit reports, execution logs and baseline results: **NOT YET VERIFIED**.
- Physical validation, independent reproduction, novelty clearance and Q1 submission readiness: **NOT YET VERIFIED**.

The current deliverable is a draft foundation and execution control plan. It is not 12 completed empirical papers.
