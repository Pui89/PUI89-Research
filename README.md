## Preliminary prior-art screen — all 12 topics (28 December 2026)

[Open the 12-topic preliminary prior-art screen](docs/q1-publication/PUI89_PRELIMINARY_PRIOR_ART_SCREEN_12_TOPICS_20261228.md). Records initial literature and patent leads, overlap risks, differentiation tests and G1 actions for C01–M02. **All topics remain G1 HOLD; this is not a systematic review, novelty clearance or freedom-to-operate opinion.**

## PUI89 Zero-Omission Control Register — Q1 2027 / 12 Topics

[Master control register](docs/q1-publication/PUI89_ZERO_OMISSION_CONTROL_REGISTER_20261228.md) — mandatory no-omissions register for all 12 canonical topics: 84 topic work-package controls (12 × WP-A…WP-G), 15 shared portfolio controls, evidence/status vocabulary, release gates, V02 warning investigation, N02 thermal/novelty guardrails and pre-handoff completeness audit. This is a control and planning artifact; it does not claim tests, experiments, novelty, physical validation or submissions are complete.

---



## 360° Engineering — Seven Mandatory Gates

Product-specific engineering workflow covering component/datasheet verification, origin and usage rights, circuit/PCB, CAD, firmware, simulation/testing and physical validation: [Open implementation record](docs/engineering/PUI89_360_ENGINEERING_PARALLEL_EXECUTION_STANDARD_20261226.md). **DOCUMENTED; gate evidence and physical implementation remain NOT YET VERIFIED.**

## Independent-reference coverage — 12 analytical candidates

- [Machine-readable 12-topic reference register](config/independent_reference_gaps.v1.json), [reference implementations](src/pui89_core/independent_references.py), [limiting-case tests](tests/test_independent_reference_coverage.py), and [validator](tools/validate_independent_reference_gaps.py). 12/12 analytical reference candidates have passed CI limiting-case tests and a 144,000-record synthetic consistency audit (Run 52769274275): 113,328 evaluable, 113,090 agreements, 238 disagreements; 99.79% agreement on evaluable records. C02/S02 synthetic candidate checks now agree on all evaluable records; V02 coverage is 59.89% under stratified test scenarios. This is not model accuracy or physical validation; M01 and V01 disagreements remain open. Physical references remain unavailable and physical validation remains unperformed for all 12 topics.

## Q1 full-text research pipeline — free/open and local-first

- [PUI89 Q1 Free Full-Text Research Pipeline](docs/q1-publication/PUI89_Q1_FREE_FULL_TEXT_RESEARCH_PIPELINE_20261224.md) — lawful full-text acquisition, free metadata sources, rights ledger, 12-topic search strategy, systematic-review evidence, manuscript package and Q1 zero-fee verification gates.
- [Free Literature Metadata Harvester](research_tools/harvest_open_literature.py) — Crossref + Europe PMC metadata discovery (no API key) for all 12 canonical topics; exports CSV/JSONL/report; no paywall bypass or automatic PDF reuse. **Source implemented; runtime/API tests NOT YET VERIFIED.**

- [Canonical 12-Topic Technical Implementation Blueprint](docs/q1-publication/PUI89_12_TOPIC_TECHNICAL_IMPLEMENTATION_BLUEPRINT_20261221.md) — implementation map for C01–M02, existing generator/GT modules, dataset contracts, parallel execution and evidence gates; source/test execution is explicitly not claimed.
- [Q1 Experiment Config Validator](tools/validate_q1_experiment_configs.py) — dependency-free, fail-closed structural check of all 12 YAML specifications against the canonical registry and labeling/evidence policies.
- [Q1 Portfolio Fast-Track Runner](research_tools/run_q1_portfolio.py) — local CPU-only orchestrator for governance, dossier/config preflight, 72-workstream planning/screening and five-seed synthetic-only execution. No GitHub Actions or paid compute is started.

**Engineering standard:** [PUI89 AI-First Engineering Adoption Profile](docs/PUI89_AI_FIRST_ENGINEERING_ADOPTION_V1_2026-12-20.md)

- [PUI89 Integrated 12-Topic Synthetic Baseline](research_tools/integrated_synthetic_baseline.py) — schema-aligned, leakage-aware nearest-centroid baseline for the canonical integrated generator; UNKNOWN labels remain excluded and model fitting requires explicit SYNTHETIC_ONLY acknowledgement.
- [Integrated Baseline Operator Note](docs/execution/PUI89_INTEGRATED_SYNTHETIC_BASELINE_OPERATOR_NOTE_20261220.md).
- [Legacy Synthetic Baseline Benchmark Runner](research_tools/synthetic_centroid_baseline.py) — supports the earlier structured_v1 schema; do not use it with the integrated sequence_id/ground_truth.value dataset.
- [PUI89 Synthetic Structured Dataset Engine v1](research_tools/parallel_synthetic_engine.py) — dependency-free deterministic synthetic records and automatic ground truth for all 12 topics, with scenario-group splits, SHA-256 manifests and integrity/leakage audit.
- [PUI89 Governance Guard](research_tools/PUI89_GOVERNANCE_GUARD_README.md) — dependency-free local preflight for canonical topic identity, document links, evidence-stage records and dataset-rights manifests.
- [Mandatory Topic Naming and Scope Lock Policy](docs/q1-publication/PUI89_TOPIC_NAMING_AND_SCOPE_LOCK_POLICY_20261219.md) — the canonical registry is the only naming/scope authority for all future documents, code, datasets, experiments and reports.
- [Tiny AI & Robotics Mode Registry](docs/PUI89_TINY_AI_ROBOTICS_MODE_REGISTRY_20261219.md) — capability modes for perception, temporal sensing, 3D, VLM, localisation, planning, action policies, bounded control and independent safety; includes Hugging Face model leads and a machine-readable registry. **Candidates only; no weights approved or downloaded.**
- [PUI89 12-topic Research Protocols](docs/q1-publication/PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md) — detailed methods, automatic ground truth, candidate models, evaluation, ablations, risks and publication gates for all 12 topics.
- [PUI89 Q1 Research Quality & Evidence Standard](docs/q1-publication/PUI89_Q1_RESEARCH_QUALITY_AND_EVIDENCE_STANDARD_20261221.md) — 20 required quality components, mathematical/sensor forward-model contract, baselines, ablations, negative controls, leakage/OOD/statistics, reproducibility, physical-evidence ladder and per-topic implementation matrix.
- [PUI89 Twelve-Topic Research Dossier Index](docs/q1-publication/PUI89_12_TOPIC_RESEARCH_DOSSIER_INDEX_20261221.md) — 12 independent research dossiers and machine-readable experiment configurations; design specifications only.
- [Section 1 — Six-Product / Twelve-Topic Coverage Matrix](docs/q1-publication/PUI89_SECTION1_6_PRODUCT_12_TOPIC_COVERAGE_MATRIX_20261221.md) — complete 6 × 12 coverage, canonical topic ownership, existing baseline channels, candidate sensor intake and deferred technologies.
- [Section 1 — Parallel Sensor Experiment Protocol](docs/q1-publication/PUI89_SECTION1_SIX_PRODUCT_SENSOR_EXPERIMENT_PROTOCOL_20261221.md) — deterministic per-topic synthetic proxies, parallel execution, coverage audit and explicit physical-validation limits.
- [Section 1 — Executable Validation Diagnostics](docs/q1-publication/PUI89_SECTION1_EXECUTABLE_VALIDATION_DIAGNOSTICS_20261221.md) — ground-truth invariance, noise × dropout robustness sweep and sensor-availability ablation; synthetic diagnostics only.

- [Unified Fast-Track Launcher — 72 workstream plan + 12-topic local CPU pipeline](docs/execution/PUI89_UNIFIED_FAST_TRACK_LAUNCHER_20261220.md) — one local command creates the 72-pair screening plan and runs all 12 topic generators with up to 12 CPU workers; synthetic classical fitting remains explicitly gated.
- [Fast-Track Parallel Control Plane — 6 Products × 12 Topics](docs/execution/PUI89_FAST_TRACK_PARALLEL_6_PRODUCT_12_TOPIC_CONTROL_PLANE_20261220.md) — six product portfolios, twelve canonical topic work packages, four concurrent execution lanes, and a machine-readable ownership manifest. Plan generation does not claim experiments completed.
- [Six-Product/Twelve-Topic Portfolio Manifest](research/pui89_6_product_12_topic_portfolio.json) · [Parallel Plan Validator](research_tools/pui89_parallel_portfolio.py).

# PUI89-Research

**Independent research programme | English · ภาษาไทย**

PUI89-Research develops evidence-based, resource-aware and reliable AI research across six product-oriented projects and 12 active research topics. The goal is to turn research questions into reproducible methods, measurable experiments and transparently reported evidence.

**ภาษาไทย:** [อ่านภาพรวมภาษาไทย](README.th.md)

> **Status notice:** These are research directions, not claims of completed experiments, validated field performance, commercial readiness or confirmed novelty.

## Canonical 12 research topics — authoritative names

The following IDs, product assignments and titles are copied from the [Canonical 12-Topic Registry](docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md). This table is a navigation aid, not a separate authority. Use the registry for the full scope, automatic ground truth and explicit boundaries.

| ID | Product | Canonical working title |
|---|---|---|
| C01 | Coconut Harvest AI | Automatic Coconut Appearance-Group Classification under Visual Variations |
| C02 | Coconut Harvest AI | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| S01 | PUI89 Sentinel | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| S02 | PUI89 Sentinel | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| H01 | AI HOME | Privacy-Preserving Identity-Free Occupancy Estimation |
| H02 | AI HOME | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| N01 | AI-Mobile-Assistant-Robot | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| N02 | AI-Mobile-Assistant-Robot | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage |
| V01 | PUI89 AI Global SUV | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| V02 | PUI89 AI Global SUV | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| M01 | AI Step-Through Scooter | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| M02 | AI Step-Through Scooter | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

N02 remains PROPOSED / DOCUMENTED and Novelty HOLD. All 12 topics remain research candidates; no novelty clearance, training, testing or physical validation is implied.


## Free/open 3D–6D+ image, video and simulation toolchain

- [PUI89 Free/Open 3D–6D+ Image, Video & Simulation Toolchain](docs/engineering/PUI89_FREE_OPEN_3D_4D_5D_6D_PLUS_IMAGE_VIDEO_SIMULATION_TOOLCHAIN_2026-12-24.md) — local-first, zero-cost-by-default architecture; PUI89 3D/4D/5D/6D+ capability definitions; candidate tools, license gates, all 12 topic mappings, image/video/GT data contract and hardware-aware execution plan. **DOCUMENTED only; installations, per-tool admission, generators and simulation runs remain NOT YET VERIFIED.**

## Industrial AI & Digital Twin Platform

- [Synthetic Industrial Digital Twin Demo](industrial_digital_twin/README.md) — Blender scene generator, synthetic telemetry, advisory anomaly baseline, MQTT → Telegraf → InfluxDB → Grafana local demo and standard-library tests. Runtime remains NOT YET VERIFIED.


- [PUI89 Industrial AI & Digital Twin Platform — Architecture Standard v1.0](docs/PUI89_INDUSTRIAL_AI_DIGITAL_TWIN_PLATFORM_V1.0.md) — shared 3D Digital Twin, SCADA/HMI, industrial connectivity, AI analytics, telemetry contracts, DT fidelity levels, safety/cybersecurity boundaries and G0–G5 verification gates for the six products and canonical twelve topics.
- [ภาษาไทย](docs/PUI89_INDUSTRIAL_AI_DIGITAL_TWIN_PLATFORM_V1.0.th.md).

Status: DOCUMENTED / PROPOSED architecture. Documentation only; no live factory connectivity, control integration, physical validation or certification is claimed.

## Shared AI Core capability — Single-Image 3D Engineering Intelligence

- [English specification](docs/q1-publication/PUI89_SINGLE_IMAGE_3D_ENGINEERING_INTELLIGENCE_V0.1.md) · [ข้อกำหนดภาษาไทย](docs/q1-publication/PUI89_SINGLE_IMAGE_3D_ENGINEERING_INTELLIGENCE_V0.1.th.md) — reliability-aware 2D-to-3D reconstruction, CAD-derived automatic ground truth, dimensional metrology, uncertainty, six-product mapping and validation gates. **DOCUMENTED + SYNTHETIC PROTOTYPE IMPLEMENTED.** [Dependency-free prototype](research_tools/single_image_3d.py), [11 unit tests](research_tools/test_single_image_3d.py), [demo](research_tools/single_image_3d_demo.py). Local unit-test run: 16/16 passed. A 90-image synthetic CAD-box smoke dataset was generated; grouped leakage audit passed. [Run record](docs/q1-publication/PUI89_SINGLE_IMAGE_3D_SYNTHETIC_BENCHMARK_RUN_2026-12-17.md). No learned image reconstruction model, training, physical validation or CI run is claimed.

## Six research projects

### 01 — Coconut Harvest AI
**Agricultural computer vision and automatic coconut appearance-group classification.** Studies image-based classification of defined maturity classes, dataset quality, automatic-ground-truth integrity, evaluation and lightweight CPU inference.

### 02 — PUI89 Sentinel — All-Terrain Inspection Robot Dog
**Multimodal perception, evidence-aware AI and decision support.** Studies permitted information modalities, uncertainty communication, evidence provenance and human review. Each study must define its application scope and verify data rights before use.

**Scope exclusion:** Narcotics detection and screening, related datasets, X-ray screening and associated forensic spectral research are outside the active scope of this programme.

### 03 — PUI89 AI HOME — Indoor Assistance Robot
**Indoor assistive robotics and reliable embodied AI.** Studies indoor perception, environmental understanding, human-aware assistance, safe action proposals and dependable operation for a compact mobile assistant.

### 04 — AI-Mobile-Assistant-Robot — Compact Four-Wheel Mobile Assistant
**N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data.**  
**N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage.** PROPOSED / DOCUMENTED only; novelty remains HOLD pending claim-level patent and literature review. No implementation, training, testing or physical validation is claimed.

### 05 — PUI89 AI Global SUV
**Smart mobility, vehicle perception and safety-aware intelligence.** Studies road-scene understanding, obstacle and hazard awareness, environmental context, warnings and reliable edge inference. This research does not imply autonomous steering, throttle or braking.

### 06 — PUI89 AI Step-Through Scooter
**AI-assisted two-wheel mobility and road-safety intelligence.** Studies rider-support information, road and obstacle awareness, environmental warnings, vehicle condition monitoring and edge AI. This research does not imply autonomous throttle, steering or braking.

## Canonical product register

- [Canonical Product Register — English](docs/CANONICAL_PRODUCT_REGISTER.md)
- [ทะเบียนผลิตภัณฑ์ฉบับภาษาไทย](docs/CANONICAL_PRODUCT_REGISTER.th.md)

The register defines the six active product identities, shared platform boundaries, retired historical scope and evidence-status rules. It does not claim that any product is built or validated.

## Shared AI Core implementation

- [Unified 11-Stage Master Specification](docs/q1-publication/SHARED_AI_CORE_11_STAGE_MASTER_SPEC.th.md)
- [Synthetic Vertical Slice — Stages 01–03](tools/shared_ai_core/SYNTHETIC_VERTICAL_SLICE_README.md) — offline procedural RGB/depth frame sequence, scene geometry, LiDAR-like points, idealized IMU signals, deterministic geometry-derived ground truth and manifest validation.
- [Shared Runtime Implementation — portfolio tranche](tools/shared_ai_core/SHARED_RUNTIME_IMPLEMENTATION.md) — reusable label validator, training/LoRA gates, sensor alignment, temporal windows, OOD screening, edge-package preflight, local safety interlock and evaluation metrics; covers the 12-topic × 6-product portfolio.

## Canonical research authority and active protocols

- [Canonical 12-Topic Registry](docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md) — authority for topic IDs, product mapping, canonical titles and scope.
- [Active Canonical 12-Topic Protocols v1.1](docs/q1-publication/PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md) — topic-specific synthetic-data and automatic-GT strategies, baselines, metrics, ablations and boundaries.
- [Full 12-Topic Consistency Audit](docs/q1-publication/PUI89_FULL_12_TOPIC_CONSISTENCY_AUDIT_20261220.md) — implemented documentation tranche and remaining audit work.

## Shared research method

Each project is expected to document:
1. Literature review and the state of the art.
2. A specific, testable research gap; novelty is not assumed.
3. Data provenance, ownership, licence, permitted use and limitations.
4. Research questions, methodology, baselines, metrics, data splits and hardware.
5. Evaluation results, uncertainty, failure cases and limitations.
6. Reproducibility materials where rights permit.
7. A clear distinction between concepts, hypotheses, planned experiments, measured results and independently verified evidence.

## Publication and responsible-use policy

- No unsupported performance, safety, field-validation or commercial-readiness claims.
- No guarantee of novelty or journal quartile; publication depends on completed work and peer review.
- Third-party datasets, images, models, code and publications require licence and rights checks.
- Do not publish personal, confidential, restricted or unauthorized information.
- Access to a dataset or model does not automatically grant redistribution rights.
- Record limitations and provenance for every study.

## Project status

Inclusion here means a project belongs to the research portfolio. It does not mean experiments are complete or a manuscript is ready for submission. Detailed project records will be added after scope, methodology, rights and evidence have been reviewed.

## Repository navigation

- [ภาษาไทย — ภาพรวม 6 โครงการ](README.th.md)

## Adaptive defensive AI engineering

- [PUI89 Adaptive Defensive AI Engineering & Runtime Security Architecture v1.0](docs/PUI89_ADAPTIVE_DEFENSIVE_AI_ENGINEERING_RUNTIME_SECURITY_V1.0.md) — defensive runtime reasoning, asset authorization, model governance, isolated verification, six-product boundaries, 12-topic integration and evidence gates. Architecture documented; runtime implementation and tests not yet verified.


### Initial offline implementation

- [Defensive runtime security module](tools/security/defensive_runtime.py) — authorization-gated, read-only validation of caller-supplied telemetry; timestamp/provenance/hash checks; conflict reporting; secret redaction; advisory-only remediation proposals.
- [Unit tests](tools/security/test_defensive_runtime.py) and [usage guide](tools/security/README.md).
- Status: code and tests committed; execution of the test suite is **NOT YET VERIFIED**.

## Research publication programme

- [End-to-End Research Plans — All Six Projects](docs/q1-publication/end-to-end/README.md) — six project-specific workflows from literature review and global data rights through train/test design, baselines, statistics, Shared AI Core, Thai edition and manuscript gates.
- [Six-Project Technology Baseline & Model Map](docs/q1-publication/TECHNOLOGY_BASELINE_AND_MODEL_MAP.md) — latest repository-defined stacks, candidate models, sensor modalities, robotics/simulation foundations, status and research comparisons for all six projects.
- [360-Degree Perception Validation & Benchmark Protocol](docs/q1-publication/360_DEGREE_PERCEPTION_VALIDATION_PROTOCOL.md) — measurable coverage, calibration, sensor-fusion baselines, fault injection, six-project metrics, statistical safeguards and edge benchmarks.\n- [Sentinel Paper 1 Metrics & Evaluation Standard](docs/q1-publication/SENTINEL_PAPER1_METRICS_AND_EVALUATION_STANDARD.md) — calibrated uncertainty, risk–coverage, OOD detection, leave-one-environment-out generalization and zero-human-labeling evidence rules.
- [Free/Open-Source Implementation Plan](docs/q1-publication/FREE_OPEN_SOURCE_IMPLEMENTATION_PLAN.md) — independent Q1 study plans, selected free tooling, baselines, ablations, metrics and staged implementation gates.
- [Lightweight Research Utilities](research_tools/README.md) — dependency-free dataset leakage audit and experiment-record tooling.
- [FreeCut Local Video Production Workflow](docs/FREECUT_LOCAL_VIDEO_PRODUCTION_WORKFLOW.md) — optional browser-based local-first video editing for research explainers and all six active product communication tracks; separate from research evidence, experiment tooling and validation.
- [Q1 Publication Engineering Programme](docs/q1-publication/README.md) — shared workflow and evidence gates for all six projects.
- [Founder-approved Q1 Maximum-Speed Execution Plan — All 12 topics](docs/q1-publication/PUI89_Q1_MAXIMUM_SPEED_EXECUTION_PLAN_ALL_12_2026-12-14.md) — Strategy A parallel execution, topic-specific method upgrades, zero-human-annotation/zero-pseudo-label evidence rules and independent paper release gates.
- [12-topic Q1 Research Portfolio & Academic Collaboration Framework](docs/q1-publication/PUI89_12_TOPIC_Q1_RESEARCH_AND_COLLABORATION_FRAMEWORK_2026-12-05.md) — two candidate studies per product, evidence gates, sequencing and authorship/collaboration rules.
- [กรอบหัวข้อวิจัย Q1 จำนวน 12 หัวข้อ (ภาษาไทย)](docs/q1-publication/PUI89_12_TOPIC_Q1_RESEARCH_AND_COLLABORATION_FRAMEWORK_2026-12-05.th.md).
- [Six Project Study Blueprints](docs/q1-publication/PROJECT_STUDY_BLUEPRINTS.md) — candidate research questions, methods, baselines, metrics and validation boundaries.
- [Manuscript and Statistical Standard](docs/q1-publication/MANUSCRIPT_AND_STATISTICAL_STANDARD.md) — literature review, statistical design, reproducibility, ethics and journal verification.
- [Why These Studies, Why Q1 & Reference Library](docs/q1-publication/WHY_Q1_AND_REFERENCE_LIBRARY.md) — research rationale, Q1 timing, journal verification and DOI/source links.
- [Research Lectures & Contributor Framework](docs/q1-publication/LECTURES_AND_RESEARCH_TEAM.md) — plain-language lecture series, expert roles and contributor standards.
- [Global Real-World Image & Dataset Protocol](docs/q1-publication/GLOBAL_IMAGE_DATA_AND_TRAIN_TEST_PROTOCOL.md)
- [Global Real-World Media Intake & AI Training Policy v2.0](docs/GLOBAL_REAL_WORLD_MEDIA_INTAKE_AND_AI_TRAINING_POLICY_V2.0.md) — quarantine-first intake, asset-level commercial training-rights gates, media-origin neutrality, separate non-China technology-origin/control screening, privacy and train eligibility.
- [Global Real-World Dataset Candidate Register — Wave 01](docs/GLOBAL_REAL_WORLD_DATASET_CANDIDATE_REGISTER_WAVE01_2026-12-11.md) — global leads and explicit PASS/HOLD/REJECT decisions; not an acquired-data inventory. — worldwide source discovery, image rights, automatic-ground-truth provenance, leakage-resistant splits and train/test gates.
- [Monthly & Annual Research Status](docs/q1-publication/RESEARCH_STATUS_AND_MONTHLY_LOG.md) — dated portfolio snapshot, evidence status and reporting templates.
- [Shared AI Core — Unified 11-Stage Research & Engineering Methodology (Thai)](docs/q1-publication/SHARED_AI_CORE_11_STAGE_MASTER_SPEC.th.md) — canonical 11-stage workflow, 12-topic mapping, rights/safety gates, registries and evidence requirements.
- [Shared AI Core Integration](docs/q1-publication/SHARED_AI_CORE_INTEGRATION.md) — pinned contract snapshots, PUI89 model governance and Thai-language evaluation requirements.
- [Experiment Record Template](docs/q1-publication/EXPERIMENT_RECORD_TEMPLATE.md) — versioned record for every experiment.
- [Research Experiment JSON Schema](schemas/research-experiment.schema.json) — machine-readable experiment record.
- [Q1 Experiment Record Schema](research_tools/experiment_record.schema.json) — records model revision, licence review, split, hardware, runtime, metrics, ablations and failures.

- [Prototype BOM & Cost Framework — All Six Products](docs/PROTOTYPE_BOM_AND_COST_FRAMEWORK.md) — component categories, origin/quotation evidence, cost worksheet and no-double-counting rules; unverified prices remain TBD.

## About

PUI89-Research is an independent research programme. Project names describe research directions and do not imply a registered company, institutional affiliation, endorsement or validated product capability. Use the GitHub Issues tab for research questions and corrections.


## Product Environmental, Material & Safety Qualification

All six product research tracks reference the [PUI89 Six-Product Environmental, Material & Safety Qualification Framework](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/standards/PUI89_SIX_PRODUCT_ENVIRONMENTAL_MATERIAL_SAFETY_QUALIFICATION_V1.0.md). Environmental ratings, material candidates, fire/battery requirements and product-specific test gates are proposed research requirements until exact hardware configurations are specified and independently tested. This reference does not establish physical performance or certification.


## Portfolio update — 28 November 2026

The latest repository activity confirms that the six-product register, environmental/material/safety qualification reference, preliminary Coconut Harvest AI literature review, and FreeCut communication workflow have been merged. The 360-degree perception framework and validation protocol are also merged. The Hybrid End-to-End Multimodal AI architecture remains an open pull request and is not treated as an adopted or merged baseline until review is complete.

- Merged research work: [PR #6](https://github.com/Pui89/PUI89-Research/pull/6), [PR #7](https://github.com/Pui89/PUI89-Research/pull/7), [PR #9](https://github.com/Pui89/PUI89-Research/pull/9), [PR #10](https://github.com/Pui89/PUI89-Research/pull/10), [PR #11](https://github.com/Pui89/PUI89-Research/pull/11), [PR #12](https://github.com/Pui89/PUI89-Research/pull/12).
- Under review: [PR #8 — Hybrid End-to-End Multimodal AI architecture](https://github.com/Pui89/PUI89-Research/pull/8).
- These are repository/documentation milestones, not evidence of completed experiments, model benchmarks, physical integration, field validation or certification.

**Portfolio boundary:** exactly six active products. Shared AI Core is common infrastructure, not a seventh product. Extreme Flood Rescue AI and the former Sentinel narcotics/X-ray screening scope are excluded from the active portfolio.


## Portfolio-wide engineering governance (28 November 2026)

- [Six-Product Engineering Governance](docs/PUI89_SIX_PRODUCT_ENGINEERING_GOVERNANCE_V1.0.md) — common requirements, human approval, evidence maturity, manufacturing readiness, standards, free-tool/model controls and change governance.
- [Thai version](docs/PUI89_SIX_PRODUCT_ENGINEERING_GOVERNANCE_V1.0.th.md).

These are proposed governance baselines. They do not establish product safety, certification, manufacturer acceptance, completed experiments or journal acceptance.


## Master engineering baseline

- [PUI89 Master Engineering Baseline v1.0](docs/PUI89_MASTER_ENGINEERING_BASELINE_V1.0.md) — portfolio-wide engineering reference for the six active products, AI/perception task families, hardware and material requirements, evidence metrics, safety, validation and stage gates.
- [ภาษาไทย](docs/PUI89_MASTER_ENGINEERING_BASELINE_V1.0.th.md).


## Product Requirements Specifications (PRS) — v0.1

Proposed, owner-review-required requirements for the six active products. AI metrics are provisional research targets; physical limits remain TBD until configuration, risk analysis and approved protocols exist. No prototype or validation is implied.

| Product | English PRS | ภาษาไทย |
|---|---|---|
| Coconut Harvest AI | [PRS](docs/prs/PUI89_COCONUT_HARVEST_AI_PRS_V0.1.md) | [ข้อกำหนดภาษาไทย](docs/prs/PUI89_COCONUT_HARVEST_AI_PRS_V0.1.th.md) |
| Sentinel Robot Dog | [PRS](docs/prs/PUI89_SENTINEL_PRS_V0.1.md) | [ข้อกำหนดภาษาไทย](docs/prs/PUI89_SENTINEL_PRS_V0.1.th.md) |
| AI HOME | [PRS](docs/prs/PUI89_AI_HOME_PRS_V0.1.md) | [ข้อกำหนดภาษาไทย](docs/prs/PUI89_AI_HOME_PRS_V0.1.th.md) |
| AI-Mobile-Assistant-Robot | [PRS](docs/prs/PUI89_AI_NOMAD_PRS_V0.1.md) | [ข้อกำหนดภาษาไทย](docs/prs/PUI89_AI_NOMAD_PRS_V0.1.th.md) |
| AI Global SUV | [PRS](docs/prs/PUI89_AI_GLOBAL_SUV_PRS_V0.1.md) | [ข้อกำหนดภาษาไทย](docs/prs/PUI89_AI_GLOBAL_SUV_PRS_V0.1.th.md) |
| AI Step-Through Scooter | [PRS](docs/prs/PUI89_AI_STEP_THROUGH_SCOOTER_PRS_V0.1.md) | [ข้อกำหนดภาษาไทย](docs/prs/PUI89_AI_STEP_THROUGH_SCOOTER_PRS_V0.1.th.md) |


## Six-Product AI Capability & Model Evaluation Matrix — v0.1

- [English matrix](docs/PUI89_SIX_PRODUCT_AI_CAPABILITY_MODEL_EVALUATION_MATRIX_V0.1.md) — product-by-product AI tasks, image/video evidence needs, candidate method families, metrics, compute tiers, failure handling, rights/origin gates and validation stages.
- [เมทริกซ์ภาษาไทย](docs/PUI89_SIX_PRODUCT_AI_CAPABILITY_MODEL_EVALUATION_MATRIX_V0.1.th.md).

All candidate resources remain on HOLD until their exact rights and provenance are verified. Media (images, video and sensor recordings) may originate in any country, including China, subject to asset-level commercial AI/ML rights, privacy and provenance review. The separate non-China-origin/control restriction applies to non-media technology resources PUI89 would acquire or depend on, including models/weights, software/tools, cloud/services, hardware, suppliers and technology partners. No benchmark or product validation is claimed.


## Dataset & Real-Image Evidence Register — v0.1

- [English register and workflow](docs/PUI89_SIX_PRODUCT_DATASET_REAL_IMAGE_EVIDENCE_REGISTER_V0.1.md).
- [ทะเบียนภาษาไทย](docs/PUI89_SIX_PRODUCT_DATASET_REAL_IMAGE_EVIDENCE_REGISTER_V0.1.th.md).
- Six product-specific, header-only CSV templates are in [datasets/register/](datasets/register/).

The register contains no acquired images/videos. Rights, commercial ML permission, media provenance, non-China technology-origin/control, privacy, SHA-256, automatic-ground-truth and split evidence must be reviewed per asset before use.

## 2027–2028 research alignment

The research programme supports the six active products with two candidate study tracks per product (12 topics total). Candidate directions include: uncertainty-aware four-stage coconut maturity assessment and reachability-aware crane-arm harvesting; quadruped balance recovery, terrain adaptation and evidence-grounded inspection; privacy-preserving indoor multimodal hazard awareness; adaptive wheel–terrain interaction and predictive mobility; evidence-grounded multimodal temporal road/flood hazard world modelling; and uncertainty-aware flood perception plus action-conditioned mild-hybrid two-wheel mobility modelling.

These are research directions, not confirmed novelty, completed experiments, validated results or guaranteed Q1 publications. Each study must independently establish its literature gap, permitted data, baseline, protocol, metrics, statistical plan, limitations and reproducibility package. Use only resources whose commercial-use rights and provenance are verified and which satisfy PUI89's origin restrictions. Candidate resources remain HOLD until checked.

**Research-to-product boundary:** research outputs may inform product requirements, but no model or method becomes an approved product capability until engineering integration, safety review and product-specific verification are documented.

## Unified System Upgrade Master Plan (2027–2028)

- [Six-Product × Twelve-Research-Topic System Upgrade Master Plan](docs/PUI89_SIX_PRODUCT_TWELVE_TOPIC_SYSTEM_UPGRADE_MASTER_PLAN_2027_2028.md)
- The Thai edition is available [here](docs/PUI89_SIX_PRODUCT_TWELVE_TOPIC_SYSTEM_UPGRADE_MASTER_PLAN_2027_2028.th.md).

This proposed plan maps 12 reusable engineering systems to the six active products and 12 candidate research topics, with interfaces, evaluation gates, metrics and governance constraints. It does not claim implementation, novelty, validation or Q1 acceptance.


## Global Dataset Discovery Expansion — Wave 45 (9 December 2026)

- [English discovery dossier](docs/global-data-intelligence/PUI89_GLOBAL_DATA_DISCOVERY_EXPANSION_WAVE45_2026-12-09.md) — cross-product robotics, Physical AI, agriculture, road, motorcycle, indoor and multimodal source candidates with evidence gates.
- [เอกสารภาษาไทย](docs/global-data-intelligence/PUI89_GLOBAL_DATA_DISCOVERY_EXPANSION_WAVE45_2026-12-09.th.md).
- [Machine-readable candidate register](datasets/global-source-register/pui89_global_dataset_candidates_wave45.csv) — 29 candidate leads mapped to products, modalities, reported characteristics, initial status and blocking checks.

All Wave 45 candidates are **HOLD** pending exact asset-level commercial ML rights, privacy, provenance and source-authority verification. Media origin is not a rejection criterion; media from any country, including China, remains subject to rights and privacy review. Separately screen non-media models, software, tools, cloud, hardware, suppliers and technology partners against PUI89's non-China-origin/control restriction. This is a discovery/documentation update only: no media downloaded, no training or evaluation run, and no main-branch change.


### Wave 45A — Primary-Source Rights Verification Sprint (9 December 2026)

- [English verification report](docs/global-data-intelligence/PUI89_WAVE45A_PRIMARY_SOURCE_RIGHTS_VERIFICATION_2026-12-09.md).
- [รายงานตรวจสอบสิทธิ์ภาษาไทย](docs/global-data-intelligence/PUI89_WAVE45A_PRIMARY_SOURCE_RIGHTS_VERIFICATION_2026-12-09.th.md).

Primary-source review identified conditional rights evidence for Zenseact Open Dataset (CC BY-SA), the Mendeley motorcycle helmet video dataset (CC BY 4.0), and BDRS2025 road images/videos (CC BY 4.0). NVIDIA PhysicalAI is gated by a restrictive AV-purpose agreement. Open X-Embodiment requires per-contributor screening; RawRipe's original image archive rights remain distinct from its GitHub scripts/repository licence. **All remain HOLD** pending PUI89-specific commercial-use, asset authority, non-China provenance/control, privacy and Founder approval. No downloads or training were performed.


## PUI89 Automatic Label Generation Standard — 12 topics

- [English standard and topic matrix](docs/q1-publication/PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.md)
- [มาตรฐานและเมทริกซ์ภาษาไทย](docs/q1-publication/PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.th.md)

All 12 topics use automatic labels only: no human annotation, manual correction or pseudo-labels. Allowed sources are direct sensor measurements, calibrated geometry, deterministic rules, physics-based constraints and traceable metadata. Use UNKNOWN when evidence is insufficient. Independent ground truth must be separately measured and traceable.

## PUI89 Q1 Research Quality Standard v1.0

- [English — Q1 Research Quality Standard for all 12 topics](docs/q1-publication/PUI89_Q1_RESEARCH_QUALITY_STANDARD_V1.0.md)
- [ภาษาไทย — มาตรฐานคุณภาพงานวิจัย Q1 ทั้ง 12 หัวข้อ](docs/q1-publication/PUI89_Q1_RESEARCH_QUALITY_STANDARD_V1.0.th.md)

Defines ten publication-quality dimensions, topic-specific novelty/evaluation targets, leakage-resistant experiments, independent validation, R0–R4 maturity gates and the Founder-approved zero-human-labeling / zero-pseudo-label policy.


## Master Gap Register — Execution Tracker

- [English execution tracker](docs/PUI89_MASTER_GAP_REGISTER_EXECUTION_TRACKER_20261216.md) — evidence-based backlog, current status baseline, dependencies, product engineering gates and zero-cost next actions.
- [ตัวติดตามการดำเนินงานภาษาไทย](docs/PUI89_MASTER_GAP_REGISTER_EXECUTION_TRACKER_20261216.th.md).

This tracker supplements the existing Six-Product Gap & Upgrade Register v1.0. It does not claim that planned work, tests, training, physical prototypes or product validation are complete.


## Physical Intelligence Reliability Benchmark (PIRB)

PIRB is the shared reliability-evaluation standard for all six products and twelve research topics; it is not a seventh product or a thirteenth topic. The documents below define seven reliability dimensions, topic/product mappings, metric rules, synthetic scenarios, fault/abstention tests and reproducibility requirements. **Status: DOCUMENTED / PROPOSED; benchmark implementation, experiments and independent validation are NOT YET VERIFIED. No PASS is claimed.**

- [PIRB Master Specification](docs/q1-publication/PIRB_MASTER_SPECIFICATION.md)
- [PIRB Seven-Dimension Test Protocol](docs/q1-publication/PIRB_7_DIMENSION_PROTOCOL.md)
- [PIRB Mapping — 12 topics](docs/q1-publication/PIRB_12_TOPIC_MAPPING.md)
- [PIRB Profiles — 6 Products](docs/q1-publication/PIRB_6_PRODUCT_PROFILES.md)
- [PIRB Metrics and Scoring](docs/q1-publication/PIRB_METRICS_AND_SCORING.md)
- [PIRB Synthetic Test Scenarios](docs/q1-publication/PIRB_SYNTHETIC_TEST_SCENARIOS.md)
- [PIRB Failure, Recovery and Abstention](docs/q1-publication/PIRB_FAILURE_AND_ABSTENTION.md)
- [PIRB Reproducibility and Independent Validation](docs/q1-publication/PIRB_REPRODUCIBILITY_PROTOCOL.md)


## Natural Rubber × AI & Robotics Integration

- [Six-Product Natural Rubber Application Matrix](docs/materials/PUI89_NATURAL_RUBBER_SIX_PRODUCT_APPLICATION_MATRIX_20261219.md) — product-by-product candidate uses, material families, zero-cost simulation-first workflow, physical test gates and explicit evidence status. **DOCUMENTED / PROPOSED; no material or product validation is claimed.**
- [PUI89 Natural Rubber × AI & Robotics Integration — six products × twelve research slots](docs/materials/PUI89_NATURAL_RUBBER_AI_ROBOTICS_INTEGRATION_6X12_20261219.md) — proposed material applications, existing research-topic mapping, physical/AI interfaces, test metrics, evidence gates and validation boundaries. **DOCUMENTED / PROPOSED; no material tests or product validation are claimed.**


## Cybersecurity — 6 products × 12 topics

- [English cybersecurity coverage matrix](docs/security/PUI89_CYBERSECURITY_COVERAGE_MATRIX_6X12_20261220.md) · [ตารางภาษาไทย](docs/security/PUI89_CYBERSECURITY_COVERAGE_MATRIX_6X12_20261220.th.md)
- [Repository security policy](SECURITY.md)

## Post-Patch Compromise Recovery

[Post-Patch Compromise Assessment & Persistence Recovery](POST_PATCH_COMPROMISE_ASSESSMENT.md) — privileged-identity review, persistence hunting, secret rotation, downstream investigation, integrity restoration and evidence-based recovery. Documentation baseline; operational verification is separate.

## Phase 2 Static Security Audit

[PUI89 Phase 2 Static Security Audit](docs/security/PUI89_PHASE2_STATIC_SECURITY_AUDIT_20261220.md) — static review of workflows and security controls; no Actions were run.


## Synthetic Dataset Engine and Classical Baseline — 12 topics

- [Synthetic Dataset Engine v1](docs/execution/PUI89_SYNTHETIC_STRUCTURED_DATASET_ENGINE_V1_20261220.md)
- [Synthetic Classical Baseline and Benchmark v1.1](docs/execution/PUI89_SYNTHETIC_CENTROID_BASELINE_V1_20261220.md)

The engine and nearest-centroid baseline are implemented as standard-library Python tools. They produce structured synthetic records and synthetic-only classification metrics; they do not constitute deep-network training, real-data evaluation, or physical validation. Execution and tests remain NOT YET VERIFIED until recorded outputs exist.


## Local Q1 Execution Pipeline — 12 topics

- [Operator guide](docs/execution/PUI89_LOCAL_Q1_EXECUTION_PIPELINE_OPERATOR_GUIDE_20261220.md)
- [One-command local runner](research_tools/run_q1_local_pipeline.py) — generate all 12 structured synthetic datasets, audit them, and optionally run the classical baseline with explicit acknowledgement. Local CPU / standard library; no Actions, cloud or paid services.


## Fast-Track Parallel Q1 Execution — 12 Topics × 6 Products

- [6×12 execution guide](docs/execution/PUI89_FAST_TRACK_PARALLEL_EXECUTION_12_TOPICS_20261220.md)
- [Integrated 6×12 local runner](research_tools/run_q1_fasttrack_parallel.py)
- [12-topic parallel generator](research_tools/generate_audit_12topic_dataset_parallel.py)
- [12-topic parallel classical baseline](research_tools/integrated_synthetic_baseline_parallel.py)

The local-CPU runner generates and audits all 12 canonical topic datasets, then creates a 72-cell evidence matrix: 12 primary topic-owner artifacts and 60 cross-product transfer-review lanes. Transfer lanes do not inherit labels or trigger duplicate training. Synthetic baseline fitting remains explicitly gated; no physical validation or Q1 readiness is implied.


## Multi-Dimensional Engineering — 12D (24 December 2026)

The new PUI89 Multi-Dimensional Engineering framework maps all twelve engineering viewpoints across the six active products and twelve canonical research topics. “12D” is a PUI89 engineering coverage taxonomy, not a claim about twelve physical spatial dimensions. This is a documentation standard; CAD, simulation, physical testing and manufacturing readiness are not implied.

- [PUI89 Multi-Dimensional Engineering 12D Standard](docs/engineering/PUI89_MULTIDIMENSIONAL_ENGINEERING_12D_STANDARD_V1_2026-12-24.md) — twelve engineering domains, free/open-source candidate toolchain, evidence gates, zero-cost and research-integrity rules.
- [6 Products × 12 Topics × 12D Coverage Matrix](docs/engineering/PUI89_6_PRODUCT_12_TOPIC_12D_COVERAGE_MATRIX_2026-12-24.md) — canonical topic mapping, dimension applicability and shared tool candidates.
- Product profiles: [Coconut Harvest AI](docs/engineering/PUI89_12D_COCONUT_HARVEST_AI_PROFILE_2026-12-24.md) · [Sentinel Robot Dog](docs/engineering/PUI89_12D_SENTINEL_ROBOT_DOG_PROFILE_2026-12-24.md) · [AI HOME](docs/engineering/PUI89_12D_AI_HOME_PROFILE_2026-12-24.md) · [AI-Mobile-Assistant-Robot](docs/engineering/PUI89_12D_AI_NOMAD_PROFILE_2026-12-24.md) · [AI Global SUV](docs/engineering/PUI89_12D_GLOBAL_SUV_PROFILE_2026-12-24.md) · [AI Step-Through Scooter](docs/engineering/PUI89_12D_STEP_THROUGH_SCOOTER_PROFILE_2026-12-24.md).

The canonical registry remains authoritative for topic identity, scope, automatic ground truth and exclusions. N02 novelty remains HOLD. All tool versions, licenses, dependencies and third-party assets require separate admission review.


## Variable-Dimensional Engineering (VDE) — extensible D01–D19 baseline

PUI89 now uses an extensible engineering-domain registry rather than a fixed 12D ceiling. The current baseline defines D01–D19; D20+ may be added through documented change control. Each of the six products and twelve canonical research topics uses only applicable dimensions, with PRIMARY / SUPPORTING / CONDITIONAL / NOT APPLICABLE status and rationale. “D” denotes an engineering domain, not a mathematical spatial dimension or a quality score.

- [PUI89 Variable-Dimensional Engineering Standard v2](docs/engineering/PUI89_VARIABLE_DIMENSIONAL_ENGINEERING_STANDARD_V2_2026-12-24.md)
- [6 Products × 12 Topics × Variable-D Coverage Matrix](docs/engineering/PUI89_6_PRODUCT_12_TOPIC_VARIABLE_D_COVERAGE_MATRIX_2026-12-24.md)

The earlier 12D standard remains a compatible subset. Canonical topic IDs, titles, automatic GT and exclusions remain governed by `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`. This update is a documentation and work-planning change; it does not claim that engineering execution, simulation, training or validation has completed.

## Latest 12-topic synthetic reference audit — 30 December 2026

- [GitHub Actions run 52775311816](https://github.com/Pui89/PUI89-Research/actions/runs/52775311816): 4/4 jobs SUCCESS; 450 tests + 46 subtests passed.
- 72 workstreams screened/planned (12 primary + 60 adaptation); 10-seed execution completed: 144,000 synthetic records.
- Independent-reference audit: 111,476 evaluable, 111,476 agreement, 0 disagreement, 0 runtime errors; 77.41% coverage.
- M01/V01 use three-sigma uncertainty abstention; boundary-overlap cases remain UNKNOWN. M01 coverage 61.85%; V01 coverage 63.39%.
- [Latest coverage register](docs/q1-publication/PUI89_INDEPENDENT_REFERENCE_GAP_REGISTER_20261230.md) and [machine-readable register](config/independent_reference_gaps.v1.json).

**Evidence boundary:** synthetic software-consistency only. Physical/real-world validation, deep-learning training, and classical baseline fitting were NOT_PERFORMED. Novelty, rights, independent physical references, locked-test statistics and Q1 readiness remain BLOCKED.
