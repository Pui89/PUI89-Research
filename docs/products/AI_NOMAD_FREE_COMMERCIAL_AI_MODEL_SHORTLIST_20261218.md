# PUI89 AI NOMAD — Free and Commercially Usable AI Model Shortlist (2026-12-18)

**Product:** AI NOMAD  
**Research alignment:** Canonical N02 — Privacy-Preserving Context-Aware Travel Environment Perception  
**Document status:** DISCOVERED / PRELIMINARILY SCREENED  
**Approval status:** HOLD — NO MODEL APPROVED  
**Cost policy:** Zero-cost tooling and local/offline inference preferred; no paid API, hosted inference, paid cloud or GPU.

## 1. Objective and screening rules

Identify openly downloadable model checkpoints whose repository/model terms show a permissive license suitable for commercial use, with a preference for MIT, Apache-2.0 or BSD-3-Clause.

A permissive model/checkpoint license is a necessary screening signal, not a complete legal clearance. Before use, separately verify exact model repository, revision/commit, checkpoint files and license text; code and weights licenses; upstream provenance and restrictions; training-data provenance and third-party rights; inference/runtime dependencies; security of custom code and software supply chain; and PUI89 restrictions on China-origin/China-controlled models, weights, hardware, compute, platforms and infrastructure.

Do not use paid hosted inference. Downloading a checkpoint is not the same as approving it, and inference must be tested locally before selection.

## 2. Preliminary model candidates

### Vision and scene perception

| Model ID | Listed model license | Intended N02 role | Preliminary assessment |
|---|---|---|---|
| microsoft/Florence-2-base | MIT | Promptable object detection, captioning, grounding and segmentation | HIGH-PRIORITY CANDIDATE; 0.23B parameters. Model card uses custom code / trust_remote_code=True, so inspect and pin source before loading. Captions are not ground truth. |
| facebook/detr-resnet-50 | Apache-2.0 | General object detection baseline | HIGH-PRIORITY CANDIDATE; useful baseline and potentially easier to audit than custom-code models. |
| facebook/dinov2-base | Apache-2.0 | Visual feature embeddings for downstream sector/scene classification | CANDIDATE; feature encoder, not a complete detector or risk model. |
| depth-anything/Depth-Anything-V2-Small | Apache-2.0 | Monocular relative-depth / scene geometry cue | CANDIDATE WITH LIMITATION; relative depth must not be represented as calibrated metric distance without independent calibration and validation. |

Official model records:
- Florence-2: https://huggingface.co/microsoft/Florence-2-base
- DETR: https://huggingface.co/facebook/detr-resnet-50
- DINOv2-base: https://huggingface.co/facebook/dinov2-base
- Depth Anything V2 Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small

### Audio event perception

| Model ID | Listed model license | Intended N02 role | Preliminary assessment |
|---|---|---|---|
| MIT/ast-finetuned-audioset-10-10-0.4593 | BSD-3-Clause | Environmental sound event classification baseline | CANDIDATE; approximately 86.6M parameters. Heavier than YAMNet; audio event scores are contextual cues, not proof of a hazard. |
| qualcomm/YamNet | MIT (repository listing) | Lightweight audio event classification | HIGH-PRIORITY CANDIDATE; approximately 3.73M parameters and 14.2 MB float checkpoint in the model card. Verify original implementation/weights license and pin checkpoint. |
| emass-ai/env_sound_esc10 | Apache-2.0 | Very small embedded sound classifier | LIMITED CANDIDATE; only 10 sound classes, likely insufficient as the main travel-environment audio model. |

Official model records:
- AST: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- YAMNet: https://huggingface.co/qualcomm/YamNet
- ESC-10 small model: https://huggingface.co/emass-ai/env_sound_esc10

### Sensor time-series / anomaly analysis

| Model ID | Listed model license | Intended N02 role | Preliminary assessment |
|---|---|---|---|
| AutonLab/MOMENT-1-small | MIT | Time-series representation, classification, imputation and anomaly-detection experiments | HIGH-PRIORITY RESEARCH CANDIDATE; approximately 37.9M parameters / 303 MB repository. Evaluate on IMU/proximity/sensor-health sequences; not a safety-certified fault detector. |
| nvidia/Kumo-Anomaly | Apache-2.0 | Multivariate sensor time-series anomaly detection | SECONDARY CANDIDATE; approximately 8M parameters, but published inference setup is PyTorch and NVIDIA GPU-oriented (A100/H100 examples). Do not make it a dependency until it runs within zero-cost/local constraints. |

Official model records:
- MOMENT: https://huggingface.co/AutonLab/MOMENT-1-small
- Kumo-Anomaly: https://huggingface.co/nvidia/Kumo-Anomaly

## 3. Recommended first evaluation set

Do not download all candidates. Begin with a small, diverse, low-cost comparison set:

1. DETR ResNet-50 — transparent object-detection baseline.
2. Florence-2-base — multi-task vision candidate, after custom-code review.
3. YAMNet — small audio event baseline.
4. MOMENT-1-small — time-series/sensor-sequence candidate.
5. Depth Anything V2 Small — optional depth cue only if a camera-on comparison is included.

DINOv2-base can be added as a feature-extractor baseline if compute allows. Kumo-Anomaly is deferred because the published test environment uses large NVIDIA GPUs and conflicts with the zero-cost-first execution plan.

This is an evaluation shortlist, not an ensemble design. Do not assume combining more models improves safety or novelty.

## 4. N02-specific integration constraints

- Run locally/offline where feasible; no default cloud upload or remote inference.
- Respect the physical camera power cut and opaque shutter state.
- When cameras are physically off, never fabricate visual detections or imply visual coverage.
- Represent each sensor's health separately from model confidence.
- Preserve per-sector coverage/observability and explicit UNKNOWN.
- Distinguish HAZARD_SUPPORTED, NO_HAZARD_SUPPORTED, and UNKNOWN.
- Never convert model predictions into ground truth.
- Use only deterministic geometry, simulator state, physics, direct sensor measurements and metadata for permitted ground-truth generation.
- Prohibit human annotation, manual label correction and pseudo-labels.
- Measure latency, memory, CPU use, energy proxy where possible, calibration, false-safe rate, unsupported assertions and abstention behavior.
- Keep model baselines separate and report each model's limitations.

## 5. Important license and provenance caveats

1. MIT, Apache-2.0 and BSD-3-Clause generally permit commercial use subject to their terms (including notices, attribution and/or redistribution conditions). Preserve each exact license file and model revision.
2. A model repository's license does not automatically clear copyright, privacy, consent or commercial rights of the data used to train it. Some training corpora have separate terms or incomplete provenance.
3. A model card's listed license can be incomplete or inconsistent with upstream code, converted weights, class maps or adapters. Verify the full repository and upstream source before approval.
4. Florence-2 examples require trust_remote_code=True; inspect the code, pin an immutable revision and use safe loading practices before execution.
5. Depth Anything V2 monocular output is not automatically a calibrated physical distance measurement.
6. Audio classification may capture speech or private conversations. N02 should not record or upload audio by default; prefer on-device event features, minimal retention and a physical microphone cutoff if audio sensing is added.
7. None of these models is approved as a safety-critical controller, security guarantee, emergency responder or substitute for deterministic interlocks.

## 6. Stage-gate result

| Gate | Result |
|---|---|
| Public model discovery | DISCOVERED |
| Repository license screen | PRELIMINARY PASS for listed MIT / Apache-2.0 / BSD-3-Clause candidates |
| Upstream weights/code provenance | PENDING |
| Training-data rights/provenance | PENDING |
| China-origin/control restriction review | PENDING per exact artifact and upstream |
| Security/code review | PENDING |
| Local download and SHA-256 | NOT DONE |
| Offline runtime test | NOT DONE |
| N02 task benchmark | NOT DONE |
| Model approval | HOLD |
| Deployment / product integration | NOT IMPLEMENTED |

## 7. Immediate zero-cost execution sequence

1. Freeze this shortlist as candidates only.
2. Inspect exact license files, upstream source and immutable revisions for DETR, Florence-2, YAMNet and MOMENT.
3. Reject any artifact that fails PUI89 origin/control, provenance, rights or security checks.
4. Download only after review; record exact revision, file list, SHA-256 and source URL in a manifest.
5. Run CPU/local smoke tests first; do not invoke paid APIs or hosted inference.
6. Benchmark each model independently on deterministic synthetic N02 scenarios and report resource use.
7. Approve no model until performance, failure behavior, rights and reproducibility are evidenced.

**Current conclusion:** There are multiple promising free-to-download, commercially permissive-license candidates. No model has yet been approved, downloaded, executed, trained, benchmarked or validated for AI NOMAD.
