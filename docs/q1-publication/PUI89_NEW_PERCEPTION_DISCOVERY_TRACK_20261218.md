# PUI89 — New Perception Discovery Track

**Date:** 18 December 2026  
**Status:** DOCUMENTED / PROPOSED — discovery framework only.  
**Portfolio rule:** This track does not create a 13th topic. PUI89 remains six products × two canonical topics = 12 topics. The canonical registry dated 2026-12-17 is the sole naming and scope authority.

## 1. Purpose

Discover genuinely different perception tasks, model capabilities and measurable research gaps across all six PUI89 products. A new model, model combination, dataset or product feature is not automatically a new research topic. Every candidate must be compared against all 12 canonical topics and the closest prior art before any topic proposal is considered.

## 2. Discovery principles

1. Search broadly across all six products; do not force a fixed number of candidates.
2. Prefer a new observable task, target variable, failure mechanism or evaluation question—not a new model name applied to an existing task.
3. Preserve the canonical IDs and titles. If a candidate fits an existing topic, record it as a subtask, baseline, method or experiment under that topic.
4. If overlap is substantial or evidence is weak, mark HOLD or REJECT. Do not manufacture novelty to fill a portfolio slot.
5. Keep the user's zero-cost constraint: free/open tools, local execution or genuinely free-tier resources only; no paid APIs, cloud/GPU, services or purchases; no Kaggle.
6. No human annotation, manual label correction or pseudo-labels. Ground truth may come only from simulator state, synthetic scene geometry, physics, measured sensor signals, calibration, deterministic rules and metadata. AI predictions are never ground truth; unsupported cases are UNKNOWN.
7. Apply data/model provenance, privacy, SHA-256 and rights checks. Model-card license alone does not establish training-data provenance or commercial-use rights. China-origin or China-controlled model weights, hardware, compute, cloud and platform dependencies are excluded by PUI89 policy; evaluate provenance rather than inferring it from a publisher name.
8. Do not download weights or datasets until the relevant rights and provenance gate passes.

## 3. Candidate model watchlist — NOT APPROVED

| Model | Potential capability to investigate | Candidate role | Constraints / required checks |
|---|---|---|---|
| facebook/PE-Core-T16-384 | Visual image/video representations | Frozen visual feature baseline for scene/object change and cross-domain robustness | Verify current model-card license, weight provenance, input limits and free/local runtime. |
| microsoft/Florence-2-base | Promptable vision: captioning, detection, segmentation, OCR and grounding | Zero-shot/task-prompt baseline; not a source of ground truth | Verify exact checkpoint license, dependencies, model/data provenance and commercial rights. |
| google/siglip2-base-patch16-224 | Image-text alignment and zero-shot recognition | Semantic retrieval / open-vocabulary baseline | Verify checkpoint-specific license, provenance, calibration and suitability for temporal tasks. |
| facebook/pe-av-small | Joint audio/video/text representations | Audio-visual correspondence and event-retrieval baseline | 0.8B-scale model may exceed free hardware; profile memory/latency before use; verify checkpoint and dependency provenance. |
| AutonLab/MOMENT-1-small | Time-series representation, anomaly detection and forecasting | Sensor-sequence baseline for IMU/environmental/telemetry streams | Check sensor-domain transfer, exact task interface, license and local runtime. |

**Model selection rule:** Start with the smallest feasible baseline. PE-Core-T16-384 and MOMENT-1-small are initial low-resource candidates to profile; Florence-2-base and SigLIP2-base are comparison candidates; PE-AV-small is a later candidate only if free hardware can run it. This is a proposed order, not evidence of execution. Recheck each Hugging Face model card and all dependency licenses before approval. Do not treat publisher identity or a permissive code license as proof that model weights and pretraining data meet PUI89's rights policy.

## 4. Six-product discovery map

These are discovery prompts, not approved new topics.

| Product | Perception direction to investigate | Canonical overlap that must be tested |
|---|---|---|
| Coconut Harvest AI | Temporal fruit-cluster structural change and visibility-aware object correspondence across viewpoints | C01 appearance-group classification; C02 3D localization/reconstruction |
| PUI89 Sentinel | Cross-modal terrain-contact event correspondence between visual scene changes and robot dynamics | S01 traversability; S02 terrain-vibration/anomaly separation |
| AI HOME | Audio-visual event-source correspondence when modalities disagree or observe different sources | H01 occupancy; H02 hazard/evidence assessment |
| AI NOMAD | Privacy-preserving luggage interaction phase and handling-event localization | N01 handling-event reconstruction; N02 travel-environment perception |
| PUI89 AI Global SUV | Road-scene temporal transition and transient hazard onset under adverse visibility | V01 road/water hazard perception; V02 asynchronous multimodal risk |
| AI Step-Through Scooter | Road-surface transition perception from rider-view vision and inertial response | M01 floodwater/mobility hazard; M02 two-wheel stability anomaly |

The six prompts above are likely to overlap with current topics. Do not add them to the canonical registry unless the exact target, GT, method and evaluation are demonstrably distinct after full literature screening.

## 5. Mandatory screening record for every candidate

Create one record per candidate with:

- Candidate ID (temporary, e.g. PD-001; never a canonical topic ID).
- Product owner and operational user need.
- Exact observable input, target output and decision boundary.
- What is scientifically different from the closest canonical topic(s).
- Closest prior-art papers, patents, benchmarks and open-source implementations.
- Literature search date, query strings, inclusion/exclusion criteria and citation-chain follow-up.
- Proposed deterministic/synthetic/measured ground truth and its limitations.
- Dataset provenance, privacy, commercial-use and AI-training rights.
- Model/checkpoint/dependency licenses and ownership/control review.
- Free-tier/local resource estimate (parameters, storage, RAM/VRAM, runtime).
- Baselines, ablations, robustness tests, held-out splits and metrics.
- Falsifiable hypothesis and explicit result that would disprove the claim.
- Decision: PASS / CONDITIONAL-HOLD / REJECT.
- Evidence stage: PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED.

## 6. Novelty gate — strict decision rule

A candidate cannot pass G1 merely because it uses a newer foundation model, combines two models, applies a model to a different PUI89 product, or adds uncertainty/abstention. It must show a defensible gap in the task formulation, observable target, ground-truth construction, failure mechanism or evaluation protocol against the closest prior art.

Minimum G1 evidence:
1. Search exact task phrases and synonyms in scholarly indexes and major publisher databases.
2. Search recent work (especially 2024–2026), surveys, benchmarks, patents and preprints.
3. Read full text for the closest collisions; inspect their references and citing papers.
4. Compare task, setting, inputs, outputs, GT, method, baselines and metrics in a structured matrix.
5. Write a bounded novelty statement and a falsification/stop condition.
6. If a close paper already solves the same gap, narrow the question or reject the candidate.

No novelty is cleared by this framework document. G1 remains NOT YET VERIFIED for every discovery candidate.

## 7. First execution order

1. Establish a candidate register for all six products and map every candidate to the canonical 12-topic registry.
2. Run broad task-level literature discovery before model benchmarking.
3. Deep-screen the strongest non-duplicate candidates, including full-text and citation-chain checks.
4. Check Hugging Face model cards, weight licenses, data provenance, dependencies and resource feasibility.
5. Select at most one or two candidates for a free-tier feasibility prototype only after G1 and rights gates.
6. Keep prototypes separate from paper claims; no training, testing or validation status without actual run logs and artifacts.

## 8. Current state

- Discovery framework: DOCUMENTED.
- Six-product discovery prompts: PROPOSED.
- Model watchlist: DISCOVERED / NOT APPROVED; licenses and provenance require fresh verification.
- Candidate-level literature screens: NOT YET COMPLETED.
- G1 novelty clearance: HOLD / NOT YET VERIFIED.
- G2 rights approval: HOLD / NOT YET VERIFIED.
- Dataset downloads: NOT CLAIMED.
- Model downloads, implementation, training, tests and validation: NOT CLAIMED.
- Canonical registry changes: NONE.

## 9. Change control

The canonical 12-topic registry remains unchanged. Any future topic proposal must include a complete collision analysis against all 12 topics and evidence that it cannot reasonably be handled as a subtask or experiment within an existing topic. Only after a documented review may a separate governance decision consider changing the portfolio.
