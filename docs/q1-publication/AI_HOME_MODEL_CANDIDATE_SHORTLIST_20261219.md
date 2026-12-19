# AI HOME — Model Candidate Shortlist

**Date:** 2026-12-19  
**Purpose:** Identify reusable open model candidates for crack, mould-related visual evidence and building-vibration time series.  
**Status:** DISCOVERED / PRELIMINARILY SCREENED — NOT APPROVED, NOT DOWNLOADED, NOT IMPLEMENTED.  
**Budget constraint:** Zero-cost/local-first. No paid APIs, cloud inference, GPU rental or paid services.  
**Data/label constraint:** No human annotation, manual correction or AI pseudo-labels. Synthetic deterministic ground truth only for the initial benchmark; physical observations remain separate and UNKNOWN where unsupported.

## 1. Recommended candidate stack

| Function | Candidate | License / size evidence | Intended role | Decision |
|---|---|---|---|---|
| Visual feature backbone | Meta DINOv2 ViT-S/14 first; ViT-B/14 only if resources allow | Apache-2.0 code and pretrained weights | Feature extraction for crack-like, mould-like, dampness and surface-change research; frozen-feature baseline before fine-tuning | CANDIDATE — PRIORITY 1 |
| Promptable image/video segmentation | Meta SAM 2.1 small checkpoint first | Apache-2.0 for checkpoints, code and training code | Segment candidate surface regions and track a supplied mask through a video; not a defect classifier | CANDIDATE — PRIORITY 1 |
| Crack-specific segmentation baseline | OpenCrack nnU-Net v2 2D | Model card lists CC-BY-4.0; verify full dataset and source provenance before use | Pixel-level crack segmentation baseline on close-up concrete/masonry/pavement-like imagery | CANDIDATE — PRIORITY 2 |
| Crack-specific alternative | CrackenPy pretrained segmentation model | BSD license; trained on building-material specimens; RGB 416×416 | Narrow-domain crack/pore/matrix segmentation comparison | CANDIDATE — PRIORITY 3 |
| Vibration / sensor time series | IBM Granite TimeSeries PatchTST-FM-r2 | Dual Apache-2.0 / OpenMDW-1.0; approx. 385M parameters and 1.43GB F32 checkpoint; IBM lists approx. 2GB VRAM and CPU/entry-level GPU use | Forecast multichannel sensor signals; use forecast residuals as one anomaly baseline, not as a ready-made vibration fault classifier | CANDIDATE — PRIORITY 1 FOR SENSOR BASELINE |
| Vibration / sensor lightweight comparator | Classical signal features + one-class / robust statistical baselines (FFT bands, RMS, kurtosis, spectral entropy, robust z-score) | Implement from documented formulas; dependencies/license still to be pinned | Low-compute baseline and sanity check against a large foundation model | REQUIRED BASELINE |

## 2. Source records

### DINOv2
- Official repository: https://github.com/facebookresearch/dinov2
- Model card: https://github.com/facebookresearch/dinov2/blob/main/MODEL_CARD.md
- Apache-2.0 covers DINOv2 code and weights according to the official repository.
- Use a small backbone first to reduce compute. DINOv2 is a general-purpose visual feature backbone, not a crack or mould detector out of the box.
- It may support frozen embeddings, nearest-neighbour comparisons and a small downstream head trained only on permitted synthetic deterministic labels.

### SAM 2.1
- Official repository: https://github.com/facebookresearch/sam2
- Apache-2.0 applies to model checkpoints, demo code and training code.
- SAM 2 is promptable segmentation for images and videos, not semantic defect recognition. It can propagate a supplied mask through a video; it does not independently establish that a region is a crack, mould or structural defect.
- Under PUI89's no-human-annotation rule, prompts/masks used as training labels must come from deterministic synthetic geometry or approved non-human mechanisms. Never treat SAM predictions as ground truth.

### OpenCrack nnU-Net v2
- Model: https://huggingface.co/fadeevla/opencrack-nnunet
- Benchmark/repository: https://github.com/fadeevla/OpenCrack
- Model card lists CC-BY-4.0 and reports held-out pavement-crack segmentation results.
- Domain is close-up crack imagery. Do not assume transfer to household walls, painted plaster, hairline interior cracks, water stains or mould. Verify upstream data rights/provenance and all license obligations before any commercial reuse.

### CrackenPy
- Model: https://huggingface.co/rievil/crackenpy
- Model card lists BSD license and describes background/matrix/crack/pore segmentation for building-material specimens at 416×416.
- The card warns that performance may be poor on dark/smudged specimens and that the model was not trained for exterior imagery. Treat as a narrow research baseline, not a general home inspection model.

### IBM Granite TimeSeries PatchTST-FM-r2
- Model: https://huggingface.co/ibm-granite/granite-timeseries-patchtst-fm-r2
- IBM overview: https://huggingface.co/blog/ibm-research/ibm-releases-sota-granite-timeseries
- Dual-licensed under Apache-2.0 and OpenMDW-1.0. The model card describes a ~385M-parameter model and a 1.43GB F32 checkpoint; IBM's selector estimates about 2GB VRAM and says CPU or entry-level GPU can run it.
- It is a forecasting model, not a validated structural-damage or vibration-anomaly detector. Test it as a forecast-residual baseline only; compare against classical signal features and small temporal models.
- A 1.43GB checkpoint is not necessarily practical on every CPU/RAM configuration. No download or runtime test has been performed.

## 3. Models not selected for product adoption

### IAAC building-defect YOLO26n
- Model card: https://huggingface.co/iaac-maai/2627-t1-aim1-g01-building-defect-detector
- The card describes detection of cracks, stair-step cracks, mould, peeling paint and water seepage.
- The listed license is AGPL-3.0. Do not adopt into a commercial PUI89 product pipeline without a separate legal review and explicit approval.
- The model card reports materially weaker surface-defect results than crack results (mould AP50 0.29; water-seepage AP50 0.28 in its stated test), so it is not a strong default model for mould/water seepage.
- It may be cited as a comparison/reference only; no checkpoint use is approved.

### TimesFM 3.0
- Official repository: https://github.com/google-research/timesfm
- The repository says the TimesFM 3.0 pretrained weights use a non-commercial license, while older weights up to 2.5 are Apache-2.0.
- Exclude TimesFM 3.0 weights from the PUI89 commercial-use candidate stack unless license terms change or explicit legal approval is obtained.

## 4. Mould-specific model gap

No mould-specific model discovered in this initial search is approved for PUI89 commercial use. The IAAC multi-defect model is AGPL-3.0 and has weak mould performance in its own reported evaluation. Therefore:

- Do not label humidity-based mould risk as confirmed mould.
- Separate (a) visible mould-like surface appearance, (b) moisture/condensation state and (c) biological mould presence.
- DINOv2 may be evaluated as a frozen visual backbone, but a mould classifier needs suitable rights-cleared data and independent ground truth.
- Synthetic scenes can validate visual robustness and known geometry/appearance parameters, but cannot prove that real fungal growth exists.
- A future physical mould-presence claim requires suitable independent physical or laboratory ground truth.

## 5. Initial evaluation plan — no execution claimed

1. Start with small, frozen DINOv2 features and deterministic synthetic crack geometry. Compare against simple image-processing baselines.
2. Use SAM 2.1 only as a segmentation/tracking component; evaluate mask quality against renderer-generated masks, never against its own predictions.
3. Compare OpenCrack nnU-Net and CrackenPy only on their stated domains and on a separate synthetic home-surface benchmark. Do not merge incompatible datasets or licenses.
4. For vibration, build deterministic simulator time series with known excitation sources, structural response assumptions, sensor noise, drift, dropout and timestamp errors. Compare robust signal features, a small temporal model and Granite PatchTST-FM-r2 forecast residuals.
5. Freeze train/validation/test splits by building instance, material, scene generator and vibration condition. Avoid frame-level leakage across video sequences.
6. Report per-condition metrics, calibration, false alarms, abstention/UNKNOWN coverage and compute/memory use. Include simple baselines.
7. Keep crack geometry GT, moisture/condensation GT, mould-risk state and confirmed biological mould GT as separate target fields.

## 6. Rights and origin checks still required

Before download or use:
- Verify the exact checkpoint license, upstream training-data licenses, dataset provenance and commercial-use rights.
- Confirm model and infrastructure origin/control against PUI89's exclusion policy.
- Record model ID, immutable revision/commit, checkpoint SHA-256, license copy, source URL, download date, file size and intended use.
- Check third-party dependency licenses and whether fine-tuning changes distribution obligations.
- No model has been downloaded, run, fine-tuned, trained, tested or validated as part of this shortlist.

## 7. Current decision

- DINOv2 ViT-S/14: DISCOVERED / CANDIDATE.
- SAM 2.1 small: DISCOVERED / CANDIDATE.
- OpenCrack nnU-Net: DISCOVERED / CONDITIONAL CANDIDATE — domain and data-rights verification pending.
- CrackenPy: DISCOVERED / CONDITIONAL CANDIDATE — narrow domain.
- IBM Granite PatchTST-FM-r2: DISCOVERED / CANDIDATE — compute and vibration transfer not tested.
- IAAC YOLO26n: REJECTED FOR ADOPTION PENDING LEGAL REVIEW (AGPL-3.0 and weak mould result); reference-only.
- TimesFM 3.0 weights: REJECTED for current candidate stack (non-commercial weights).
- Mould-specific classifier: GAP — not yet identified with sufficient license, provenance and evaluation evidence.
- Implementation/training/testing/validation: NOT STARTED.
- H02 canonical title: unchanged.
- Novelty Gate: HOLD.
- Q1: NOT STARTED.

This shortlist is a model discovery artifact, not an adoption, procurement, download or performance-validation decision.
