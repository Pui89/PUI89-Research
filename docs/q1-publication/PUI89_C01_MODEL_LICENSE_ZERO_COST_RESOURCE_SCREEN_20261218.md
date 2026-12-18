# PUI89 C01 Model License and Zero-Cost Resource Screen — 2026-12-18

## Decision

This is a desk-based screening of candidate model families for C01, not an approval to download, install, train, or deploy them. No model has been run in this review. Exact checkpoint, repository, code, weights, and dependency licenses must be recorded separately before use.

The immediate low-cost comparison shortlist is:
1. HSV/Lab + SVM (non-foundation baseline).
2. DINOv2 small/base checkpoint (Apache-2.0 model card).
3. SigLIP 2 Base checkpoint (Apache-2.0 model card).
4. Perception Encoder Core B checkpoint (Apache-2.0 checkpoint).
5. Florence-2 Base (MIT checkpoint; custom-code review required).

Conditional / later:
- DINOv3 ViT-S/16 (21M parameters): custom DINOv3 license, gated weight access; commercial use is not equivalent to an OSI standard license. Require legal review and exact checkpoint/provenance approval before use.
- SAM 3: custom SAM license and gated access. Treat as a segmentation component, not a colour classifier. Legal review and exact checkpoint approval required.
- C-RADIOv4-SO400M: NVIDIA describes C-RADIOv4 as commercially permissive under the NVIDIA Open Model License. Keep conditional pending exact checkpoint terms, source/dependency review, and local resource feasibility. Defer C-RADIOv4-H.
- EfficientNetV2, ConvNeXt, MobileNetV3: retain as conventional CNN baselines only after selecting exact weights and verifying the weight/source license.

## Model-by-model screening

| Candidate | Role in C01 | Publicly visible license evidence | Zero-cost/resource view | Screening result |
|---|---|---|---|---|
| HSV/Lab + SVM | Colour baseline | Implement own simple feature pipeline; audit library licenses in environment | Very small; CPU-friendly | PRIORITIZE |
| DINOv2 | Frozen feature encoder | Official model card states Apache-2.0 | Prefer small/base variant; CPU may be slow but feasible for a small pilot | PRIORITIZE |
| SigLIP 2 Base | Image-text / zero-shot and feature baseline | Google Hugging Face checkpoint states Apache-2.0 | Base checkpoint is a practical first candidate; no hosted paid inference | PRIORITIZE |
| PE-Core-B16-224 | Vision-language embedding baseline | Checkpoint states Apache-2.0; PE README says released checkpoints are Apache-2.0 unless specified | 90M vision parameters; reasonable before L/G variants | PRIORITIZE |
| Florence-2 Base | Detection/grounding/segmentation support | Microsoft checkpoint card states MIT | 0.23B; larger than initial baseline set; use only if object separation is needed | CONDITIONAL |
| DINOv3 ViT-S/16 | Dense visual features | Meta custom DINOv3 License; weight access requires acceptance/request | 21M parameters, but access gate and custom terms remain | CONDITIONAL — LEGAL REVIEW |
| SAM 3 | Promptable concept segmentation | Meta custom SAM License; Hugging Face access is gated | Segmentation-only role; do not include in first colour-classification benchmark | CONDITIONAL — LEGAL REVIEW |
| C-RADIOv4-SO400M | Dense/global feature encoder | NVIDIA says C-RADIO-prefixed models use NVIDIA Open Model License for commercial use | Large; defer until smaller baselines show value | CONDITIONAL — RESOURCE / CHECKPOINT REVIEW |
| C-RADIOv4-H | Dense/global feature encoder | Same NVIDIA Open Model License family statement | Large ViT-H; not a zero-cost first-run priority | DEFER |
| EfficientNetV2 / ConvNeXt / MobileNetV3 | CNN baselines | Must verify exact repository and pretrained checkpoint terms; architecture name alone is not a license | Use smallest suitable checkpoint | CONDITIONAL |

## Key source records

- DINOv3 official license and model card: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md ; https://github.com/facebookresearch/dinov3/blob/main/MODEL_CARD.md
- DINOv3 weight access page: https://ai.meta.com/resources/models-and-libraries/dinov3-downloads
- DINOv2 model card (Apache-2.0): https://github.com/facebookresearch/dinov2/blob/main/MODEL_CARD.md
- Google SigLIP 2 Base model card (Apache-2.0): https://huggingface.co/google/siglip2-base-patch16-naflex-jax
- Perception Encoder checkpoint and model family details: https://huggingface.co/facebook/PE-Core-B16-224 ; https://github.com/facebookresearch/perception_models/blob/main/apps/pe/README.md
- Florence-2 Base model card (MIT): https://huggingface.co/microsoft/Florence-2-base
- SAM 3 license and gated model page: https://huggingface.co/facebook/sam3/blob/main/LICENSE ; https://huggingface.co/facebook/sam3
- NVIDIA RADIO official README and C-RADIOv4 licensing/model-family notes: https://github.com/NVlabs/RADIO

## C01 benchmark design — staged to control compute

### Stage 0 — no model downloads
- Define a fixed synthetic evaluation set with known RGB/HSV/Lab transformations, illumination changes, shadows, camera white-balance shifts, and occlusion masks.
- Store generator parameters and deterministic ground truth separately from model inputs.
- Use no human annotation and no pseudo-labels.
- Keep synthetic appearance groups separate from biological maturity and harvest-readiness claims.

### Stage 1 — smallest baseline set
- HSV/Lab + SVM.
- MobileNetV3-small or another exact, license-cleared small CNN checkpoint.
- DINOv2 small/base frozen features.
- SigLIP 2 Base only if a text/image zero-shot comparison is useful.

### Stage 2 — conditional model additions
- PE-Core-B16-224.
- Florence-2 Base only for object localization/segmentation support.
- DINOv3 ViT-S/16 only after custom-license and gated-access review.
- SAM 3 only if segmentation is a demonstrated bottleneck.
- C-RADIOv4 only if smaller models leave a measurable gap and compute is available at zero cost.

### Metrics
- Appearance-group macro-F1 and balanced accuracy.
- Robustness under each controlled shift and combined shifts.
- Calibration (e.g., ECE/Brier where appropriate).
- Abstention coverage and selective risk; output UNKNOWN when evidence is insufficient.
- Model size, peak memory, latency, and reproducibility.
- Report confidence intervals over fixed seeds/scenes; prevent scene-level leakage between train/validation/test partitions.

## Rights and provenance gate

Before any checkpoint is downloaded or used:
1. Record exact model repository, checkpoint identifier, commit/revision, publisher, and download URL.
2. Save the exact license text and model card snapshot; assess commercial-use rights for code AND weights separately.
3. Check upstream training-data disclosure and known restrictions; model license alone does not prove training-data rights.
4. Check all dependencies and custom code, especially `trust_remote_code`.
5. Confirm no prohibited China-origin/China-controlled model, weight, infrastructure, or platform dependency under PUI89 policy.
6. Record SHA-256 for every downloaded artifact and provenance metadata.
7. Obtain explicit PUI89 approval before downloading or executing.

## Current status

- Candidate desk-screen: DOCUMENTED.
- License approval: PARTIAL / CONDITIONAL; not legal clearance.
- Dataset rights approval: NOT YET VERIFIED.
- Model downloads: NOT DONE.
- Installation/runtime benchmark: NOT DONE.
- Training: NOT DONE.
- Experiments and validation: NOT DONE.
- Novelty: NOT ASSESSED / NO NOVELTY PASS.

## Recommendation

Begin only with Stage 0 design, then the smallest license-cleared Stage 1 baselines. Do not make DINOv3, SAM 3, C-RADIOv4-H, or large PE variants mandatory. Model selection must be driven by measured performance per free compute budget, not model recency or parameter count.
