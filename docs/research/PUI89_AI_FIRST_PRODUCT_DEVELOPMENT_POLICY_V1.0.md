# PUI89 AI-First Product Development & Research Execution Policy

**Version:** 1.0  
**Date:** 2026-12-20  
**Status:** Approved implementation policy; execution evidence is tracked separately.  
**Applies to:** All six PUI89 products and all active canonical research workstreams.

## Objective

Use AI-assisted development to reduce implementation time while preserving scientific validity, security, rights compliance, reproducibility and evidence-based release decisions. Build differentiated products, not unnecessary software infrastructure.

## Six mandatory rules

### 1. AI-assisted development first
- Use Vibe Coding and AI tools to draft, explain, refactor and test code and documentation.
- Keep changes small, reviewable and reversible; inspect generated code for correctness, security, licensing and maintainability.
- Prefer existing, free and locally executable tools. No paid API, cloud, GPU, service or purchase without explicit approval.
- AI-generated code is a proposal until reviewed and tested. Never label it implemented or tested merely because code was generated.

### 2. Build only infrastructure that earns its cost
- Prioritize the smallest end-to-end capability needed to answer a research question or demonstrate product value.
- Do not build dashboards, portals, microservices, orchestration, databases or deployment infrastructure without a named user, decision, measurable requirement and lower-cost alternative assessment.
- Prefer scripts, command-line workflows, lightweight reports and reusable tests where sufficient.
- Shared AI Core is internal reusable infrastructure, not an additional product.

### 3. Synthetic data and deterministic ground truth
- Use topic-specific synthetic data as the default early research path.
- Generate ground truth only from deterministic simulator state, geometry, physical equations, sensor measurements, controlled fault injection or traceable metadata.
- Prohibit human annotation, manual label correction and AI pseudo-labels.
- AI predictions must never be treated as ground truth. Unsupported or ambiguous states must be labelled `UNKNOWN`.
- Record generator/version hash, configuration, fixed random seed, units, assumptions and label derivation for every generated sample.
- Check physical plausibility, label consistency, factor/distribution coverage, counterfactual validity and train/test leakage.
- Keep synthetic, simulated, bench and physical evidence in separate splits and reports. Synthetic-only results do not establish real-world performance.

### 4. Measurable, reproducible testing
- Define the research question, hypotheses, primary metrics, baselines, ablations, acceptance thresholds and failure criteria before final evaluation.
- Use fixed seeds, versioned configurations, deterministic tests where possible and independent grouped test sets.
- Include unit/schema tests, negative and boundary cases, integration tests and regression tests appropriate to the capability.
- Report uncertainty, failure cases, limitations and runtime/hardware context.
- A result is not PASS without retained test output and reproducible instructions. Do not fabricate results or citations.

### 5. Physical data only after rights and provenance gates
- Acquire physical data only when lawful access and file-level rights are verified.
- Require commercial-use and AI-training rights, provenance, privacy review, source/control screening and SHA-256 integrity records before training approval.
- Quarantine new files; do not train on unapproved data.
- Keep physical ground truth separate from synthetic ground truth and document capture conditions, calibration, sensor synchronization and measurement uncertainty.
- Do not imply physical testing or product validation when no physical test evidence exists.

### 6. API/MCP only when customer value is demonstrated
- Do not build or expose public APIs, MCP servers or CLIs speculatively.
- First demonstrate a stable, differentiated capability or data asset, a concrete user workflow, security/privacy controls, documentation and a measurable customer use case.
- Prefer a small internal interface during research. Promote it to an external interface only after a documented product decision and operational-readiness review.
- Reassess usage-based pricing only when real usage and cost data exist; do not assume a pricing model before customer evidence.

## Required workstream record

Each active workstream must maintain these fields:

| Field | Required evidence |
|---|---|
| Research objective | Falsifiable question and intended product outcome |
| Minimal implementation | Smallest code/model/simulator capability required |
| Synthetic data & GT | Generator, deterministic label source, seed and hash |
| Rights gate | Source, licence, commercial/AI-training rights, provenance, privacy and SHA-256; or NOT YET REQUIRED |
| Evaluation | Baselines, metrics, splits, tests, thresholds and failure criteria |
| Evidence class | Synthetic / simulated / bench / physical |
| Status | Proposed → Discovered → Screened → Approved → Implemented → Trained → Tested → Validated |
| Blockers | Explicit owner/action or NOT YET RESOLVED |
| Interface decision | Internal only / API or MCP candidate / approved for release, with rationale |

Status is evidence-based and non-skippable. A later status must not be inferred from an earlier one. Mark unavailable evidence as **NOT YET VERIFIED**, not PASS.

## Definition of done for an implementation increment

An increment may be marked **IMPLEMENTED** only when the code or artifact exists on a reviewable branch and its scope is documented. Mark **TESTED** only when the relevant tests have actually run and their outputs are retained. Mark **VALIDATED** only when predefined acceptance criteria are met on an independent evaluation set appropriate to the stated evidence class.

## Portfolio execution order

1. Specify each topic's simulator variables, physical assumptions and deterministic ground truth.
2. Build the smallest generator and baseline needed to test the research question.
3. Run reproducibility, plausibility, consistency, coverage and leakage checks.
4. Run baseline, ablation and independent evaluation tests.
5. Screen physical datasets and obtain file-level approval only where they materially improve the study.
6. Consider external API/MCP/CLI only after a demonstrated customer-valued capability exists.

## Governance

- This policy does not authorize paid resources, purchases, dataset use, hardware acquisition, deployment, merges or changes to repository security settings.
- Work on a separate branch and use a pull request for review. Do not force-merge or merge on the user's behalf.
- Record actual artifacts, commits, test outputs and unresolved blockers. Documentation of a plan is not evidence that execution occurred.
