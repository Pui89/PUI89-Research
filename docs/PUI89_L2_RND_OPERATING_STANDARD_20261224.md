# PUI89 L2 — Reproducible AI R&D Operating Standard

**Version:** 1.0  
**Date:** 24 December 2026  
**Status:** PROPOSED OPERATING STANDARD — not evidence that L2 has been achieved  
**Authority:** Founder-approved direction in the current project conversation; repository governance remains controlling.

## 1. Purpose

Move PUI89 from documented research and product plans toward a functioning, reproducible AI R&D operation. This standard establishes one repeatable lifecycle for the six active products and the canonical 12 research topics.

**Operating loop:** Define → Gate → Build → Run → Test → Record → Reproduce → Review.

PUI89 Shared AI Core is common infrastructure, not a seventh product. The six product identities are controlled by [Canonical Product Register](CANONICAL_PRODUCT_REGISTER.md). Research IDs, product ownership, titles, scopes, automatic ground truth and boundaries are controlled only by the [Canonical 12-Topic Registry](q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md) and its [Naming and Scope Lock Policy](q1-publication/PUI89_TOPIC_NAMING_AND_SCOPE_LOCK_POLICY_20261219.md).

## 2. Non-negotiable constraints

1. Zero-cost by default: no paid API, paid cloud, paid GPU, new purchase, paid dataset or subscription.
2. Open-source-first and offline/local-capable where practical.
3. Do not require the Founder to perform routine local command sequences when the work can be completed through available connected tools.
4. Do not add GitHub Actions, paid APIs, cloud dependencies or deployments without separate explicit Founder approval.
5. No dataset enters training or evaluation until per-file provenance, licence, commercial-use rights, AI-training rights, privacy review and SHA-256 are approved.
6. Synthetic ground truth must originate from simulator state, geometry, physics, measurements or deterministic rules. No AI pseudo-labels, manual annotation or manual label correction.
7. Preserve all canonical product and research identities. Do not create replacement products or research topics.
8. Report DOCUMENTED, IMPLEMENTED, TESTED and VALIDATED separately. Unknown means NOT YET VERIFIED.
9. Simulation results do not establish physical performance, safety, certification or field readiness.
10. A structural governance PASS is not novelty clearance, legal approval, training, testing, independent validation or physical validation.

## 3. Common experiment contract

Every experiment must have:

- Unique immutable experiment ID.
- Product ID and, where relevant, canonical research topic ID.
- Exact source revision / Git commit.
- Config file and config SHA-256.
- Dataset manifest and per-file SHA-256, or an explicit synthetic generator revision and seed.
- Software and dependency versions.
- Hardware/runtime profile.
- Random seeds for Python, NumPy and ML frameworks where applicable.
- Declared train/validation/test split and grouping unit.
- Baseline, proposed method and metric definitions.
- Logs, outputs, failure records and environment notes.
- Reproduction instructions and an evidence status.

Do not overwrite prior runs. A rerun creates a new experiment ID and links to the run it reproduces.

## 4. Evidence state machine

Use the repository's established evidence vocabulary:

PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED.

A transition requires an inspectable artifact and the relevant approval/gate reference. In particular:

- IMPLEMENTED: source code or executable artifact exists.
- TRAINED: training configuration, data split, logs and checkpoint are inspectable.
- TESTED: exact test command, environment, result and logs are inspectable.
- VALIDATED: independent validation evidence exists for the stated operating envelope.

Never infer a later stage from an earlier one.

## 5. Research quality gates

For each topic, preserve its canonical scope and define, as applicable:

- Research question and falsifiable hypotheses.
- Closest prior-art and claim-level novelty review.
- Data provenance, rights and leakage audit.
- Automatic GT derivation and validation.
- Grouped splits to prevent scene/object/sequence leakage.
- Strong baseline and simple baseline.
- Ablations and negative controls.
- OOD, fault, missing-data and uncertainty tests.
- Confidence intervals or repeated-seed variability.
- Failure analysis and limitations.
- Reproducibility package.

Novelty remains HOLD wherever the current registry or review records say HOLD. No paper or product claim may bypass that gate.

## 6. Portfolio execution model

All six products and all 12 canonical topics remain in scope. Execute shared infrastructure once and reuse it through versioned interfaces. Prioritize AI HOME for first physical feasibility while keeping other product work in digital engineering and research preparation.

The active product list is exactly:
1. Coconut Harvest AI.
2. PUI89 Sentinel — All-Terrain Inspection Robot Dog.
3. PUI89 AI HOME — Indoor Assistance Robot.
4. PUI89 AI NOMAD — Compact Four-Wheel Mobile Assistant.
5. PUI89 AI Global SUV.
6. PUI89 AI Step-Through Scooter.

Do not reactivate retired products or create a seventh product.

## 7. L2 acceptance criteria

PUI89 may claim **L2 — Functioning, Reproducible AI R&D Operation** only after all mandatory criteria below have inspectable evidence:

| Gate | Acceptance evidence |
|---|---|
| L2-01 Governance | Canonical product/topic preflight passes on the target revision. |
| L2-02 Reproducible execution | At least one end-to-end experiment can be rerun from a pinned config and source revision. |
| L2-03 Data integrity | Dataset/generator manifests, rights gates and SHA-256 checks are inspectable. |
| L2-04 Automated QA | Unit, integration and regression test outputs are recorded. |
| L2-05 Evaluation | Baselines, metrics, splits, ablations and failure analysis are recorded for the demonstrated task. |
| L2-06 Evidence | Immutable run records, logs and artifact references are retained. |
| L2-07 AI HOME digital feasibility | AI HOME software/simulation workflow passes its defined digital tests. |
| L2-08 Review | A documented review confirms limitations and that no unsupported claims were made. |

Passing one gate does not imply passing another. A paper draft, architecture diagram or generated dataset alone is insufficient.

## 8. Resource-aware execution

Target the known development envelope: Windows 11, Intel i7-11800H, 16 GB RAM, RTX 3050 Laptop GPU with 4 GB VRAM. Keep the default path CPU-compatible and memory-bounded; GPU acceleration is optional. Prefer small smoke tests, deterministic fixtures, bounded render batches and incremental artifacts. Do not assume free-tier cloud availability or quotas.

Candidate open-source tools are subject to version, licence and platform review:
- Python, pytest and JSON Schema for testable orchestration and manifests.
- PyTorch for model development, with deterministic settings where supported.
- Blender + BlenderProc for procedural 3D scenes and paired RGB/depth/normal/segmentation outputs.
- Kubric where its dependencies and resource profile are suitable for synthetic video.
- OpenCV and FFmpeg for image/video processing.

Tool selection does not itself constitute implementation. Record exact versions and licences before adoption.

## 9. Safety and release discipline

No physical actuation, mains electrical integration, autonomous mobility or safety-critical control is authorized by this document. AI HOME physical feasibility begins with requirements, hazard analysis and non-powered / isolated bench feasibility. Any powered prototype requires a separate approved design, verified components, qualified review and test plan.

## 10. Current status

At creation, this document is a proposed operating standard. It does not prove that the software pipeline, automated tests, datasets, trained models, AI HOME prototype or any L2 gate has passed. Update the evidence register only from inspectable artifacts and actual run results.

## 11. Change control

Changes to canonical product identity require review against the product register. Changes to research ID, ownership, title, scope, GT or boundary require Founder approval and synchronized registry updates. Do not modify the canonical 12-topic registry through this operating-standard change.
