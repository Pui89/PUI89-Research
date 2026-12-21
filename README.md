# PUI89-Research

**Independent research programme | English · ภาษาไทย**

PUI89-Research develops evidence-based, resource-aware and reliable AI research across six product-oriented projects. The goal is to turn research questions into reproducible methods, measurable experiments and transparently reported evidence.

**ภาษาไทย:** [อ่านภาพรวมภาษาไทย](README.th.md)

> **Status notice:** These are research directions, not claims of completed experiments, validated field performance, commercial readiness or confirmed novelty.

## Shared AI Core capability — Single-Image 3D Engineering Intelligence

- [English specification](docs/q1-publication/PUI89_SINGLE_IMAGE_3D_ENGINEERING_INTELLIGENCE_V0.1.md) · [ข้อกำหนดภาษาไทย](docs/q1-publication/PUI89_SINGLE_IMAGE_3D_ENGINEERING_INTELLIGENCE_V0.1.th.md) — reliability-aware 2D-to-3D reconstruction, CAD-derived automatic ground truth, dimensional metrology, uncertainty, six-product mapping and validation gates. **DOCUMENTED + SYNTHETIC PROTOTYPE IMPLEMENTED.** [Dependency-free prototype](research_tools/single_image_3d.py), [11 unit tests](research_tools/test_single_image_3d.py), [demo](research_tools/single_image_3d_demo.py). Local unit-test run: 16/16 passed. A 90-image synthetic CAD-box smoke dataset was generated; grouped leakage audit passed. [Run record](docs/q1-publication/PUI89_SINGLE_IMAGE_3D_SYNTHETIC_BENCHMARK_RUN_2026-12-17.md). No learned image reconstruction model, training, physical validation or CI run is claimed.

## Six research projects

### 01 — Coconut Harvest AI
**Agricultural computer vision and coconut maturity assessment.** Studies image-based classification of defined maturity classes, dataset quality, annotation consistency, evaluation and lightweight CPU inference.

### 02 — PUI89 Sentinel — All-Terrain Inspection Robot Dog
**Multimodal perception, evidence-aware AI and decision support.** Studies permitted information modalities, uncertainty communication, evidence provenance and human review. Each study must define its application scope and verify data rights before use.

**Scope exclusion:** Narcotics detection and screening, related datasets, X-ray screening and associated forensic spectral research are outside the active scope of this programme.

### 03 — PUI89 AI HOME — Indoor Assistance Robot
**Indoor assistive robotics and reliable embodied AI.** Studies indoor perception, environmental understanding, human-aware assistance, safe action proposals and dependable operation for a compact mobile assistant.

### 04 — PUI89 AI NOMAD — Compact Four-Wheel Mobile Assistant
**Outdoor mobile robotics and robust perception.** Studies outdoor context, perception under changing conditions, uncertainty handling and safe behaviour for a compact mobile assistant distinct from AI HOME.

### 05 — PUI89 AI Global SUV
**Smart mobility, vehicle perception and safety-aware intelligence.** Studies road-scene understanding, obstacle and hazard awareness, environmental context, warnings and reliable edge inference. This research does not imply autonomous steering, throttle or braking.

### 06 — PUI89 AI Step-Through Scooter
**AI-assisted two-wheel mobility and road-safety intelligence.** Studies rider-support information, road and obstacle awareness, environmental warnings, vehicle condition monitoring and edge AI. This research does not imply autonomous throttle, steering or braking.

## Canonical product register

- [Canonical Product Register — English](docs/CANONICAL_PRODUCT_REGISTER.md)
- [ทะเบียนผลิตภัณฑ์ฉบับภาษาไทย](docs/CANONICAL_PRODUCT_REGISTER.th.md)

The register defines the six active product identities, shared platform boundaries, retired historical scope and evidence-status rules. It does not claim that any product is built or validated.

## Founder-directed synthetic-only research policy — 21 December 2026

**New implementation tranche:** [12-topic synthetic generator v1](research_tools/generate_synthetic_12topic_v1.py), [unit tests](research_tools/test_generate_synthetic_12topic_v1.py), and [implementation note](docs/q1-publication/PUI89_SECTION1_12_TOPIC_SYNTHETIC_GENERATOR_V1_20261221.md). Source implemented; tests and generated benchmark execution remain NOT YET VERIFIED. Analytical synthetic proxies only; no physical validation is claimed.
**Policy precedence:** Older real-world media/dataset discovery registers, rights-intake plans, and candidate datasets linked elsewhere in this README are historical records only. They do not authorize acquisition or use. Under the current Founder-directed policy, third-party real-world data are excluded from active Section 1 research; use PUI89-generated synthetic data. External literature may still be reviewed for prior-art and scientific context.


- [PUI89 Synthetic-Only Research Policy — Section 1](docs/q1-publication/PUI89_SYNTHETIC_ONLY_RESEARCH_POLICY_SECTION1_20261221.md) — all 12 canonical topics use PUI89-controlled synthetic data for research datasets and experiments; third-party real-world images, videos, sensor recordings, measurements and datasets are not research inputs. Literature and standards remain available for prior-art and scientific context only. Topic-specific generators, deterministic automatic ground truth, lineage, hashes, leakage controls and synthetic-only claim limits are mandatory.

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

- [Zero-Cost Robot Simulation & Agentic Engineering Integration v0.1](docs/q1-publication/PUI89_ZERO_COST_ROBOT_SIMULATION_AGENTIC_ENGINEERING_INTEGRATION_V0.1.md) — Genesis World, MuJoCo/MuJoCo Playground and Robotics Antigravity Plugin screening; simulator-neutral scenario contract; deterministic synthetic labels; zero-cost and evidence gates. No simulator installation or execution is claimed.

## Research publication programme

- [End-to-End Research Plans — All Six Projects](docs/q1-publication/end-to-end/README.md) — six project-specific workflows from literature review and global data rights through train/test design, baselines, statistics, Shared AI Core, Thai edition and manuscript gates.
- [Six-Project Technology Baseline & Model Map](docs/q1-publication/TECHNOLOGY_BASELINE_AND_MODEL_MAP.md) — latest repository-defined stacks, candidate models, sensor modalities, robotics/simulation foundations, status and research comparisons for all six projects.
- [360-Degree Perception Validation & Benchmark Protocol](docs/q1-publication/360_DEGREE_PERCEPTION_VALIDATION_PROTOCOL.md) — measurable coverage, calibration, sensor-fusion baselines, fault injection, six-project metrics, statistical safeguards and edge benchmarks.\n- [Sentinel Paper 1 Metrics & Evaluation Standard](docs/q1-publication/SENTINEL_PAPER1_METRICS_AND_EVALUATION_STANDARD.md) — calibrated uncertainty, risk–coverage, OOD detection, leave-one-environment-out generalization and zero-human-labeling evidence rules.
- [Free/Open-Source Implementation Plan](docs/q1-publication/FREE_OPEN_SOURCE_IMPLEMENTATION_PLAN.md) — independent Q1 study plans, selected free tooling, baselines, ablations, metrics and staged implementation gates.
- [Lightweight Research Utilities](research_tools/README.md) — dependency-free dataset leakage audit and experiment-record tooling.
- [FreeCut Local Video Production Workflow](docs/FREECUT_LOCAL_VIDEO_PRODUCTION_WORKFLOW.md) — optional browser-based local-first video editing for research explainers and all six active product communication tracks; separate from research evidence, experiment tooling and validation.
- [Q1 Publication Engineering Programme](docs/q1-publication/README.md) — shared workflow and evidence gates for all six projects.
- [Founder-approved Q1 Maximum-Speed Execution Plan — All 12 Topics](docs/q1-publication/PUI89_Q1_MAXIMUM_SPEED_EXECUTION_PLAN_ALL_12_2026-12-14.md) — Strategy A parallel execution, topic-specific method upgrades, zero-human-annotation/zero-pseudo-label evidence rules and independent paper release gates.
- [12-Topic Q1 Research Portfolio & Academic Collaboration Framework](docs/q1-publication/PUI89_12_TOPIC_Q1_RESEARCH_AND_COLLABORATION_FRAMEWORK_2026-12-05.md) — two candidate studies per product, evidence gates, sequencing and authorship/collaboration rules.
- [กรอบหัวข้อวิจัย Q1 จำนวน 12 หัวข้อ (ภาษาไทย)](docs/q1-publication/PUI89_12_TOPIC_Q1_RESEARCH_AND_COLLABORATION_FRAMEWORK_2026-12-05.th.md).
- [Six Project Study Blueprints](docs/q1-publication/PROJECT_STUDY_BLUEPRINTS.md) — candidate research questions, methods, baselines, metrics and validation boundaries.
- [Manuscript and Statistical Standard](docs/q1-publication/MANUSCRIPT_AND_STATISTICAL_STANDARD.md) — literature review, statistical design, reproducibility, ethics and journal verification.
- [Why These Studies, Why Q1 & Reference Library](docs/q1-publication/WHY_Q1_AND_REFERENCE_LIBRARY.md) — research rationale, Q1 timing, journal verification and DOI/source links.
- [Research Lectures & Contributor Framework](docs/q1-publication/LECTURES_AND_RESEARCH_TEAM.md) — plain-language lecture series, expert roles and contributor standards.
- [Global Real-World Image & Dataset Protocol](docs/q1-publication/GLOBAL_IMAGE_DATA_AND_TRAIN_TEST_PROTOCOL.md)
- [Global Real-World Media Intake & AI Training Policy v2.0](docs/GLOBAL_REAL_WORLD_MEDIA_INTAKE_AND_AI_TRAINING_POLICY_V2.0.md) — corrected quarantine-first intake, commercial training-rights gates, zero-China-origin/control screening, privacy, real-media verification and train eligibility.
- [Global Real-World Dataset Candidate Register — Wave 01](docs/GLOBAL_REAL_WORLD_DATASET_CANDIDATE_REGISTER_WAVE01_2026-12-11.md) — global leads and explicit PASS/HOLD/REJECT decisions; not an acquired-data inventory. — worldwide source discovery, image rights, annotation, leakage-resistant splits and train/test gates.
- [Monthly & Annual Research Status](docs/q1-publication/RESEARCH_STATUS_AND_MONTHLY_LOG.md) — dated portfolio snapshot, evidence status and reporting templates.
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
| AI NOMAD | [PRS](docs/prs/PUI89_AI_NOMAD_PRS_V0.1.md) | [ข้อกำหนดภาษาไทย](docs/prs/PUI89_AI_NOMAD_PRS_V0.1.th.md) |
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

The register contains no acquired images/videos. Rights, commercial ML permission, non-China origin/control, privacy, SHA-256 and annotation/split evidence must be reviewed per asset before use.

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


## PUI89 Automatic Label Generation Standard — 12 Topics

- [English standard and topic matrix](docs/q1-publication/PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.md)
- [มาตรฐานและเมทริกซ์ภาษาไทย](docs/q1-publication/PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.th.md)

All 12 topics use automatic labels only: no human annotation, manual correction or pseudo-labels. Allowed sources are direct sensor measurements, calibrated geometry, deterministic rules, physics-based constraints and traceable metadata. Use UNKNOWN when evidence is insufficient. Independent ground truth must be separately measured and traceable.

## CLI-Anything Agentic Software-Control Integration — v0.1

- [PUI89 CLI-Anything Integration Plan](docs/PUI89_CLI_ANYTHING_AGENTIC_SOFTWARE_CONTROL_INTEGRATION_V0.1.md) — proposed zero-cost screening and controlled pilot plan for Coconut Harvest AI, PUI89 Sentinel, AI NOMAD and Shared AI Core.
- [CLI-Anything Upstream Compatibility Screen v0.2](docs/PUI89_CLI_ANYTHING_UPSTREAM_COMPATIBILITY_SCREEN_V0.2.md) — Blender/GIMP are conditional pilot candidates; FreeCAD/LibreOffice remain HOLD pending evidence.
- Status: DOCUMENTED only. Licence/dependency/origin/security screening, founder approval, installation, pilots and independent validation are NOT YET VERIFIED / NOT APPROVED. No software operation or product artifact is claimed.

### CLI-Anything — executable preflight scaffold

- [Read-only environment preflight](tools/cli_anything/preflight.py) — discovers whether CLI-Hub, candidate harness commands, Blender, GIMP, FreeCAD and LibreOffice executables are present; Python standard library only; no installation, network access, application launch or file mutation.
- [Usage and safety guide](tools/cli_anything/README.md).
- [Read-only installed-package metadata screen](tools/cli_anything/package_metadata_screen.py) and [screening guide](tools/cli_anything/PACKAGE_METADATA_SCREEN.md) — reports installed candidate package versions, declared licences/dependencies and available direct-URL metadata without importing packages or using the network.
- [Unit tests](tools/cli_anything/test_preflight.py) and [package-screen tests](tools/cli_anything/test_package_metadata_screen.py).
- Run on Windows 11 from the repository root: `py -3 tools/cli_anything/preflight.py`.
- Status: IMPLEMENTED (code committed); execution on the founder's Windows machine and unit-test execution are NOT YET VERIFIED. This is environment discovery, not functional CLI or product validation.
