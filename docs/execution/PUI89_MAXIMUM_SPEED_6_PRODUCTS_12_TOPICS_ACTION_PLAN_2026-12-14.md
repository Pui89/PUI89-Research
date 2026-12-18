> **CANONICAL SCOPE NOTICE — 19 December 2026:** This artifact originated under an earlier 12-topic portfolio. The active portfolio is now **11 research topics across six products**. **N02 is RETIRED with no replacement**; AI NOMAD has N01 only. Shared AI Core is infrastructure, not a research topic. Follow [PUI89 Canonical 11-Topic Registry](../q1-publication/PUI89_CANONICAL_11_TOPIC_REGISTRY_20261218.md) for all current IDs, titles, product mappings and scope boundaries. This notice does not establish implementation, testing, novelty clearance or validation.

---

# PUI89 Maximum-Speed Execution Plan — 6 Products × 12 Research Topics

Date: 2026-12-14  
Status: execution plan; not evidence of dataset acquisition, training, or validation.

## Operating rules

- Work in parallel across six product workstreams and twelve research topics where dependencies permit.
- Commercial-use rights must be explicit for every exact asset, model, weight, code package, and dependency.
- Exclude China-origin, China-published, or China-controlled sources. Missing origin, publisher, or control evidence is HOLD.
- No Kaggle, paid services, paid cloud GPU, unapproved GitHub Actions, or main-branch edits/merges/deployments.
- Zero human image annotation. No model-generated pseudo-labels may be represented as ground truth. Use deterministic rules, sensor measurements, geometry, physics, or independently verifiable metadata; otherwise label UNKNOWN.
- Keep acquisition, rights approval, download, training, checkpoint, runtime test, and validation as separate gates.
- Never commit raw media to a public repository unless the repository's data-handling policy explicitly permits it. Store provenance and hashes; keep restricted assets in approved storage.

## Six product workstreams

| ID | Product | Initial data / evaluation focus |
|---|---|---|
| P1 | Coconut Harvest AI | Coconut appearance, tree/fruit localization, reach/height and safe cut-point geometry; appearance stage only, UNKNOWN when ambiguous. |
| P2 | PUI89 Sentinel | Terrain, traversability, obstacle and recovery perception; do not equate unrelated robot imagery with target-platform validation. |
| P3 | AI HOME | Common-area object/event perception, kitchen hazards, RGB/depth/thermal alignment; privacy boundaries enforced. |
| P4 | AI NOMAD | Indoor/outdoor navigation cues, obstacle and personal-safety events, suitcase-scale mobility constraints. |
| P5 | PUI89 AI Global SUV | Road/off-road scene understanding, water-depth and terrain cues; advisory-only safety outputs. |
| P6 | PUI89 AI Step-Through Scooter | Road and low-speed mobility perception, surface hazards and flood-depth cues; 20 cm target is a design requirement, not validated capability. |

## Twelve-topic execution lanes

The canonical approved topic titles and scopes remain authoritative in the research register. Do not invent replacement titles. Map each canonical topic to one or more product workstreams, then execute these common lanes:

1. Dataset and rights provenance.
2. Visual representation / pretrained encoder suitability.
3. Vision-language and open-vocabulary perception.
4. Detection and localization.
5. Segmentation / scene parsing.
6. Depth, geometry, and 3D localization.
7. Tracking and temporal consistency.
8. Sensor fusion (where the product has relevant sensors).
9. Deterministic label / measurement generation.
10. Runtime efficiency and deployment constraints.
11. Robustness, safety, privacy, and failure detection.
12. Independent evaluation, reproducibility, and Q1 evidence package.

These lanes are execution categories, not new research-topic titles. Preserve each approved topic's exact scope.

## Required per-asset record

Record: source URL; exact asset URL or identifier; title; creator/rightsholder; license and commercial-use clause; license evidence URL; origin country; publisher country; controlling entity/country; capture date if known; download date; file size; SHA-256; intended product/topic; restrictions; reviewer decision; decision timestamp.

Decision values: PASS, CONDITIONAL/HOLD, REJECT. A source-level license statement is not sufficient by itself if an individual asset has an exception or unclear provenance.

## Stage gates and evidence

| Gate | Required evidence | Status rule |
|---|---|---|
| G0 Discover | Candidate source and exact asset identified | DISCOVERED |
| G1 Screen | Non-China origin/publisher/control and commercial rights evidenced | PASS / HOLD / REJECT |
| G2 Acquire | Exact approved asset downloaded; hash, size, and provenance recorded | DOWNLOADED |
| G3 Approve | Exact-asset review record authorizes commercial training use | APPROVED FOR TRAINING |
| G4 Train | Reproducible command/config, environment, data manifest, logs | TRAINED only after successful run |
| G5 Checkpoint | Checkpoint exists, hash and model/config lineage recorded, load test passes | CHECKPOINT VERIFIED |
| G6 Runtime | Target-runtime smoke tests, latency/memory/device results, failure logs | RUNTIME TESTED |
| G7 Validate | Independent test split/reference measurements, metrics, limitations, reproducibility | VALIDATED only against predeclared criteria |

## Immediate execution order

1. Complete the non-China and commercial-rights intake change in Draft PR #136; run its tests in an approved environment before considering merge.
2. Screen the three USDA ARS image candidates in the candidate register at exact-file level. Treat them as reference-only until each asset passes G1 and G3; coconut images do not supply four-stage ground truth and the RHEX image is not Sentinel quadruped validation.
3. Expand source discovery across all six products and twelve canonical topics using official non-China sources and explicit commercial-use permissions.
4. Acquire only G1/G3-cleared exact assets; create a versioned manifest with hashes. Do not start training on merely discovered or ambiguously licensed data.
5. Start CPU/local baseline tests and model compatibility checks where dependencies and weights pass the same origin/control/license screen. Do not use paid compute.
6. Run training only when an exact approved dataset/model/weight combination exists. Record no-run honestly where it does not.
7. Verify checkpoints, runtime, and independent validation separately. A successful download or training loss is not validation.

## Current baseline at plan creation

- Approved training datasets: 0 confirmed.
- Downloaded assets from the three USDA candidates: 0 confirmed.
- Training runs: 0 confirmed.
- Verified checkpoints: 0 confirmed.
- Runtime tests: 0 confirmed.
- Validation results: 0 confirmed.

Update this section only from tool logs, repository artifacts, file hashes, or test reports.