# C01 model comparison expansion — 2026-12-18

**Purpose:** expand the candidate model pool for C01 controlled comparison. This is a proposed evaluation matrix, not a claim that any model has been run, approved for commercial use, or shown to be best.

## Research task under evaluation
Colour-consistent coconut appearance-group recognition under illumination, shadow, camera, background and occlusion shifts. The task is appearance-group recognition only; it must not be described as biological maturity, harvest readiness, cultivar or quality unless independent physical ground truth exists.

## Expanded candidate pool

| Model / method | Role in comparison | Why include | Important caveat |
|---|---|---|---|
| DINOv3 (smallest feasible released backbone first) | Main self-supervised visual feature encoder | Strong dense/fine-grained features; supports frozen-backbone probing | Check exact checkpoint license and hardware footprint; do not start with 7B |
| DINOv2 | Historical self-supervised baseline | Measures whether gains are from newer DINO generation | Older but useful controlled baseline |
| SigLIP 2 (smallest feasible variant) | Vision-language / image-text representation | Zero-shot text-label and embedding baseline; useful for appearance descriptions | Zero-shot labels may be sensitive to prompt wording and domain shift |
| Perception Encoder (PE Core) | Vision-language representation baseline | Independent modern image encoder family; compare against DINO/SigLIP | Verify exact checkpoint, license, weights availability and compute |
| C-RADIOv4 (smallest feasible variant) | General-purpose dense feature encoder | Recent multi-teacher encoder reported competitive dense features at lower size than DINOv3-7B | 2026 technical report; verify release, checkpoint, license and reproducibility |
| SAM 3 / SAM 3.1 | Coconut instance detection and segmentation | Text/exemplar-prompted masks; isolate coconut pixels before colour analysis; 3.1 improves video multi-object tracking | Not a colour classifier; separate segmentation from appearance classifier. Model access is gated and SAM license must be reviewed |
| Florence-2 | Open-vocabulary detection / grounding baseline | Text-guided coconut localization; complementary to segmentation models | Not a dedicated colour classifier; validate grounding and exact weights license |
| MobileNetV3 / EfficientNetV2 | Lightweight supervised classifier baselines | Practical low-compute classification reference | Must train/evaluate with permitted ground truth; pretrained weight license must be checked |
| ConvNeXt-Tiny / ConvNeXtV2-Atto or small | Modern CNN baseline | Tests whether transformer features are necessary | Check checkpoint-specific license; some published pretrained weights are non-commercial |
| HSV/Lab + colour statistics + SVM / Random Forest | Classical colour baseline | Essential test of whether a large model adds value beyond direct colour measurements | Use identical masks/crops and controlled splits |
| RGB/HSV/Lab + small CNN | Compact colour-aware baseline | Separates colour representation effects from foundation-model effects | Keep parameter budget and augmentation protocol documented |

## Recommended staged comparison

### Stage A — low-cost screening
1. Classical HSV/Lab statistics + SVM or Random Forest.
2. Small CNN (MobileNetV3 or EfficientNetV2).
3. Frozen DINOv2 and the smallest feasible DINOv3 backbone with linear probes.
4. SigLIP 2 zero-shot and frozen-feature probe.
5. PE Core only if exact weights are accessible and compute fits the free environment.

### Stage B — object isolation and dense features
1. Compare SAM 3 / SAM 3.1 and Florence-2 for coconut localization/segmentation.
2. Apply the same colour analysis and classifier to masks from each method.
3. Include manual-independent synthetic masks from scene geometry as an oracle upper-bound, clearly separated from model-generated masks.
4. Add C-RADIOv4 if checkpoint and runtime are feasible.

### Stage C — robustness evaluation
Use identical held-out synthetic scene seeds and conditions across all models:
- illumination intensity and colour temperature;
- cast shadows and specular highlights;
- camera white balance, exposure and sensor colour response;
- partial occlusion and background clutter;
- scale, viewpoint and resolution changes;
- synthetic colour shifts that preserve object identity versus shifts that alter appearance group.

Report macro-F1, balanced accuracy, per-group precision/recall, calibration error, selective risk versus coverage, UNKNOWN/abstention rate, segmentation IoU where applicable, inference time, peak memory and model size. Report results separately for synthetic-only and any rights-cleared physical data. Do not combine synthetic and physical ground truth.

## Fair-comparison controls
- Same source images, splits, resolution policy and test conditions.
- Split by synthetic scene seed / object instance / rendering configuration to prevent near-duplicate leakage.
- No model prediction may be used as ground truth.
- No human annotation and no pseudo-labels.
- For prompt-based systems, freeze prompts before test and report prompt sensitivity.
- Separate segmentation quality from downstream appearance classification.
- Include an oracle-mask experiment to isolate classifier error from segmentation error.
- Record checkpoint hash, source URL, exact license text/version, dependencies, runtime and SHA-256 for each downloaded artifact.
- Do not download or execute a checkpoint until its license, provenance, platform dependencies and zero-cost runtime pass PUI89 gates.

## Preliminary prioritization
1. DINOv3-small + DINOv2: strongest direct feature-generation comparison.
2. SigLIP 2 + PE Core: complementary vision-language representations.
3. SAM 3.1: object isolation, not colour classification.
4. C-RADIOv4: promising dense-feature candidate, subject to release/runtime verification.
5. Classical Lab/HSV + SVM and MobileNetV3/EfficientNetV2: mandatory simple baselines.

## Evidence status
- Proposed comparison set only.
- No model has been downloaded, installed, executed, trained, benchmarked or validated in this update.
- No checkpoint has been approved for PUI89 commercial use; license and provenance review is pending per exact checkpoint.
- This model comparison does not establish research novelty. C01 remains subject to prior-art review and the existing quality-over-count policy.
