# PUI89 Integrated Execution Control — 6 Products × 12 Topics

**Date:** 24 December 2026  
**Status:** EXECUTION CONTROL DOCUMENTED; runtime execution NOT YET VERIFIED.  
**Authority:** Canonical 12-Topic Registry dated 19 December 2026 and Canonical Research Protocols v1.1 dated 20 December 2026.

## 1. Portfolio lock

The programme contains six products and exactly twelve research topics. Each product owns two topics. Shared AI Core is infrastructure, not a seventh product. FACX GPS/Navigation training is an engineering-learning module and is not a thirteenth research topic.

| Product | Topic IDs | Canonical research work |
|---|---|---|
| Coconut Harvest AI | C01, C02 | External appearance groups; occlusion-aware 3D coconut localization |
| PUI89 Sentinel — All-Terrain Inspection Robot Dog | S01, S02 | Robot-conditioned terrain traversability; terrain-vibration vs robot-anomaly separation |
| AI HOME | H01, H02 | Identity-free occupancy; sensor-fault-aware home hazard evidence |
| AI NOMAD | N01, N02 | Luggage handling-event reconstruction; thermal residual cooling-degradation detection and energy-aware control |
| PUI89 AI Global SUV | V01, V02 | Road/water hazard perception; asynchronous multimodal vehicle risk with abstention |
| AI Step-Through Scooter | M01, M02 | Rider-view floodwater depth and two-wheel hazard; physics-guided two-wheel stability anomaly detection |

The canonical registry controls exact titles, topic ownership, scope and exclusions. Do not rename, merge, split or add topics in downstream code, datasets, reports or manuscripts without approved change control.

## 2. Existing implementation inventory

The following paths are present in the repository and are the implementation starting point:

- `src/pui89_core/topics.py` — runtime mirror of the canonical 12-topic registry.
- `src/pui89_core/topic_generators.py` — deterministic topic-specific synthetic inputs and automatic-GT records for C01–M02.
- `src/pui89_core/synthetic_semantics.py` — topic-aware semantic and simulator-oracle leakage checks.
- `tests/test_topic_registry.py`, `tests/test_topic_generators.py`, `tests/test_synthetic_semantics.py` — registry, generator and semantic regression tests.
- `config/q1_experiments/{C01,C02,S01,S02,H01,H02,N01,N02,V01,V02,M01,M02}.yaml` — twelve topic experiment specifications.
- `docs/q1-publication/research_dossiers/{C01,C02,S01,S02,H01,H02,N01,N02,V01,V02,M01,M02}.md` — twelve research dossiers.
- `research/pui89_6_product_12_topic_portfolio.json` — six-product/twelve-topic portfolio manifest.
- `tools/validate_q1_experiment_configs.py` — fail-closed structural config check.
- `research_tools/run_q1_portfolio.py` — local CPU portfolio preflight, 72-workstream planning/screening and optional multi-seed synthetic execution.
- `research_tools/run_q1_multiseed_synthetic.py` — multi-seed runner for all twelve topics.
- `research_tools/parallel_synthetic_engine.py` — deterministic synthetic dataset engine and provenance/integrity outputs.

Presence of source files is not proof that code or tests have run. This control record does not mark any runtime test as passed.

## 3. Gate policy — fail closed

| Gate | Required evidence | Current status |
|---|---|---|
| G0 Scope/protocol | Canonical identity, approved methods and topic boundaries | DOCUMENTED |
| G1 Novelty | Claim-level closest-prior-art and patent/literature assessment | HOLD — all 12 topics |
| G2 Data rights | Per-asset commercial-use and AI-training rights, provenance, origin/control, privacy and SHA-256 | NOT YET VERIFIED |
| G3 Generator/GT | Reproducible generation, deterministic GT, semantic checks and leakage audit | NOT YET VERIFIED in this execution |
| G4 Baselines/experiments | Frozen splits, baselines, negative controls, ablations, OOD and statistics | NOT YET VERIFIED |
| G5 Independent verification | Independent reproduction and test evidence | NOT YET VERIFIED |
| G6 Physical validation | Separate instrumented physical protocol and measurements | NOT YET VERIFIED |
| G7 Publication | Claim-to-evidence audit, journal scope, Q1 status and all mandatory charges | NOT YET VERIFIED |

N02 remains PROPOSED / DOCUMENTED and NOVELTY HOLD. It must be rejected or redesigned if claim-level review cannot establish a defensible contribution. No topic is novelty-cleared by this document.

No human annotation, manual label correction, AI pseudo-labels, or AI predictions as ground truth. Use simulator geometry, physics, calibrated measurements and deterministic metadata/rules for automatic GT. Unsupported observations remain UNKNOWN. Keep simulator oracle state out of model inputs.

## 4. Safe execution sequence

### Stage A — repository preflight only

From the repository root, use the existing dependency-free checks:

```powershell
python research_tools/pui89_governance_guard.py --root .
python tools/validate_q1_submission_dossiers.py
python tools/validate_q1_experiment_configs.py
```

Record complete stdout, stderr, exit code, Python version, repository commit and UTC timestamp. A structural PASS is not scientific validity, novelty clearance, data-rights approval or physical validation.

### Stage B — plan and evidence-readiness screen

```powershell
python research_tools/run_q1_portfolio.py --plan-only --output-dir runs/pui89_q1_plan_20261224 --workers 8
```

This stage creates the 72 product-topic infrastructure workstream plan and screens evidence readiness. It must not be described as 72 completed experiments.

### Stage C — synthetic execution, only after the applicable gates are approved

```powershell
python research_tools/run_q1_portfolio.py --output-dir runs/pui89_q1_synthetic_20261224 --count 1200 --seeds 8901 18901 28901 38901 48901 --workers 8
```

Do not start this stage while the programme's explicit hold on dataset generation remains in force. Do not pass `--authorize-synthetic-baseline` until the baseline scope is explicitly approved. Synthetic outputs are synthetic evidence only, never physical validation.

### Stage D — experiments, manuscripts and publication

Only after generator/GT, rights, split, baseline and statistical gates pass: run topic-specific experiments, record all failures and UNKNOWN coverage, produce claim-level tables/figures, and draft each paper from measured outputs. Do not populate results tables with simulated expectations or invented values. Q1 quartile and zero-fee publication routes must be checked at submission time; neither is guaranteed.

## 5. Resource and access constraints

- Zero-cost only: no paid API, cloud/GPU, service, purchase or Kaggle dependency.
- CPU/local-first; do not trigger GitHub Actions or other metered compute.
- GitHub web login is not a prerequisite for this repository-side control update; repository connector writes can create a review branch and draft PR. No merge or deployment is authorized.
- Do not require the user to download intermediate artifacts. Provide a final package only when it is complete and requested.
- Do not assume a product is physically built. Product status remains concept/research scope until physical evidence exists.

## 6. Completion definition

The portfolio is not complete when the plan or source code exists. Completion requires, for each of the twelve topics: rights-approved data, verified automatic GT, leakage-safe grouped splits, executed baselines and ablations, negative controls, OOD/fault tests, uncertainty and statistics, reproducible artifacts, independent verification, and topic-appropriate physical evidence where claims require it. Each of the six products then needs an integrated engineering evidence package that maps its two research topics to requirements, interfaces, safety boundaries and product-level tests.

**Current decision:** the repository already contains a substantial 12-topic software and research scaffold. The next truthful step is to execute the existing local preflight and plan-only commands in a permitted local environment; this session has not executed the repository code. No Q1 paper, product, model or physical system is claimed complete.


## 7. Factory-transfer framework

The six-product manufacturing handoff structure is documented in [PUI89 Six-Product Factory Transfer Framework](../manufacturing/PUI89_6_PRODUCT_FACTORY_TRANSFER_FRAMEWORK_20261224.md). It defines the required product-specific PRS, CAD/drawings, BOM, software/firmware baseline, safety and cybersecurity evidence, verification records, manufacturing quality controls, supplier feasibility and release gates.

**Status remains DOCUMENTED only.** The framework is not evidence that any product has completed engineering verification, prototype build, factory review or production release. Each product must pass the applicable gates using its own controlled evidence.


## 8. Factory outreach and prototype-to-manufacturing route

The factory-facing introduction, plain-language descriptions of all six intended products, product-specific manufacturing work packages, first-contact email, and staged route from initial capability discussion through prototype, verification, pilot production and commercial release are documented in [PUI89 Factory Partnership & Prototype-to-Manufacturing Roadmap](../manufacturing/PUI89_FACTORY_PARTNERSHIP_AND_PROTOTYPE_TO_MANUFACTURING_ROADMAP_20261224.md).

The roadmap explicitly states that PUI89 is not yet a registered company, does not claim signed factory partnerships or production-ready products, and is seeking feasibility discussions rather than placing an order. Coconut Harvest AI is last in the initial outreach sequence. All factory capabilities, interest, commercial terms and legal prerequisites remain subject to direct confirmation.
