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


## 8. Additional candidates screened on 2026-12-19 (append-only; no download)

A repository-level search of PUI89-Research returned no existing tracked references for the exact identifiers MOMENT, LiteSensor-Net, or CrackEvo at the time of this check. This is a scoped repository search, not proof that no duplicate exists in every PUI89 repository or external registry.

| Candidate | Exact role | Public license evidence | Duplicate / overlap decision | Current status |
|---|---|---|---|---|
| AutonLab/MOMENT-1-small (preferred first size); MOMENT-1-base only if resources permit | General time-series representation, reconstruction/anomaly-detection and forecasting baseline for vibration, humidity, temperature and gas-sensor sequences | Official Hugging Face model card lists MIT; official code repository lists MIT. Verify immutable revision and all dependencies before use. | Exact model not found in scoped PUI89-Research search. Functionally overlaps with IBM Granite PatchTST-FM-r2 in time-series analysis; retain as a comparator, not an additional production model by default. | DISCOVERED / CANDIDATE — no download or runtime test |
| LiteSensor-Net (repository implementation; not a verified general-purpose pretrained checkpoint) | Lightweight gas-sensor-array classification and drift-robust benchmarking; potential e-nose research comparator | Repository states code package is Apache-2.0 unless otherwise stated. It uses the UCI Gas Sensor Array Drift Dataset; dataset rights and conditions must be checked at UCI independently. | Exact repository identifier not found in scoped PUI89-Research search. Functionally overlaps with the proposed gas/VOC classification task, but is a task-specific implementation rather than a general pretrained foundation model. | DISCOVERED / CONDITIONAL CANDIDATE — inspect source, dependencies, dataset rights and checkpoint status before use |
| CrackEvo UNet-ResNet34 | Single-frame laboratory crack segmentation baseline | Hugging Face model card lists MIT; checkpoint is an ONNX model. | Functionally overlaps with OpenCrack nnU-Net and CrackenPy. Do not add as another active model; keep only as an optional benchmark candidate if a laboratory-fracture domain comparison is needed. | DISCOVERED / OPTIONAL COMPARATOR |
| RF-DETR Seg-Large Crack | Crack instance segmentation | Model card lists Apache-2.0. | Same functional family as existing crack segmentation candidates. Do not add to active stack; duplicate capability. | NOT ADDED |
| TimesFM 2.5 | Time-series forecasting | Official repository indicates Apache-2.0 for weights up to 2.5. | Functionally overlaps with Granite PatchTST-FM-r2 and MOMENT. Do not add to active stack unless a later controlled benchmark justifies it. | NOT ADDED |

### Source records for the additional candidates
- MOMENT official code: https://github.com/moment-timeseries-foundation-model/moment
- MOMENT-1-large model card and license: https://huggingface.co/AutonLab/MOMENT-1-large
- MOMENT official paper: https://arxiv.org/abs/2402.03885
- LiteSensor-Net reproducibility repository: https://github.com/bisu9082/LiteSensor-Net
- UCI Gas Sensor Array Drift Dataset: https://archive.ics.uci.edu/dataset/224/gas+sensor+array+drift+dataset
- CrackEvo model card: https://huggingface.co/Dihao/crackevo-unet-r34
- RF-DETR crack segmentation model card: https://huggingface.co/samOTOFA/rf-detr-seg-large-crack

### Selection and execution guardrails
1. Add MOMENT as one new time-series comparator only; do not replace Granite or claim superior performance without a matched benchmark. Start with MOMENT-Small, not Large, because local compute limits are unknown.
2. Add LiteSensor-Net as a code/reproducibility candidate only. Do not call it a downloadable pretrained model unless an actual checkpoint and its license are confirmed. Its benchmark uses gas-sensor drift data; this does not establish detection of household mould, LPG leaks, CO or specific toxic gases.
3. Do not add CrackEvo or RF-DETR to the active model stack because their segmentation function overlaps existing crack models.
4. No model download is authorized or performed by this documentation update. No third-party code was executed.
5. Before adoption, record exact repository/model revision, origin/control review, checkpoint and dataset licenses, commercial-use and AI-training rights, SHA-256, dependency licenses, and privacy/provenance checks.
6. Keep gas-specific certified safety alarms separate from AI classification. AI outputs are advisory and cannot replace certified LPG/CO alarms or laboratory confirmation of mould.
7. No model has been downloaded, installed, integrated, trained, tested or validated by this update.

### Updated decision
- MOMENT-1-small: DISCOVERED / CANDIDATE — exact model card lists MIT; runtime and resource fit NOT TESTED.
- LiteSensor-Net: DISCOVERED / CONDITIONAL CANDIDATE — repository code states Apache-2.0; dataset rights, origin and checkpoint status PENDING.
- CrackEvo: OPTIONAL COMPARATOR ONLY — not added to active stack due to functional overlap.
- RF-DETR Seg-Large Crack: NOT ADDED — functional overlap.
- TimesFM 2.5: NOT ADDED — functional overlap with existing time-series candidates.
- Duplicate check: scoped to PUI89-Research search; global PUI89 registry check NOT COMPLETE.
- Implementation/training/testing/validation: NOT STARTED.


## 9. Additional model / method candidates screened on 2026-12-19

**Scope:** Append-only discovery record for additional AI HOME candidates. The repository search for the exact identifiers below returned no matches in the searched PUI89-Research repository at the time of screening. This is not a global PUI89 duplicate check. Several entries are model architectures or methods rather than ready-to-download pretrained checkpoints.

| Candidate | Intended role | Candidate type | License / provenance gate | Duplicate and selection decision | Status |
|---|---|---|---|---|---|
| PatchCore (Anomalib implementation) | Unsupervised visual anomaly localization on household surface images; possible screening of new stains, surface changes and defects | Method / implementation, not one universal pretrained checkpoint | Verify Anomalib version, PatchCore implementation, backbone weights, dependency licenses and training-data rights separately | Functionally overlaps with EfficientAD and DRAEM. Keep as one visual-anomaly benchmark candidate; do not add as a separate product model until matched evaluation | DISCOVERED / CANDIDATE |
| EfficientAD (Anomalib implementation) | Lightweight visual anomaly detection and localization | Method / implementation; pretrained weights depend on selected backbone and training | Verify repository version, exact checkpoint, backbone, license and data provenance | Alternative to PatchCore; retain as comparator, not simultaneous production adoption | DISCOVERED / COMPARATOR |
| DRAEM | Synthetic-anomaly-assisted visual anomaly segmentation | Research method / implementation; exact checkpoint and training data must be verified | Verify source repository, checkpoint license, upstream datasets and commercial-use rights | Overlaps with PatchCore/EfficientAD in visual anomaly detection. Keep as a methodological comparator only | DISCOVERED / COMPARATOR |
| iTransformer | Multivariate sensor time-series representation / forecasting baseline for vibration, humidity, temperature and gas-sensor channels | Model architecture / implementation; not a household-ready pretrained model by default | Verify exact implementation, weights (if any), dependency licenses and training-data rights | Functionally overlaps with MOMENT and Granite PatchTST. Benchmark only if it adds a distinct multivariate baseline | DISCOVERED / CONDITIONAL COMPARATOR |
| TimesNet | Periodic and multi-scale time-series modelling; possible anomaly-detection baseline | Model architecture / implementation; checkpoint availability and task adaptation vary | Verify exact repository, checkpoint, license, dependencies and data provenance | Overlaps with MOMENT, Granite PatchTST and iTransformer for time-series tasks. Do not add as an active production model now | DISCOVERED / COMPARATOR |
| GasSense (repository implementation) | Electronic-nose / gas-sensor classification and drift-related experiments | Research code / task-specific implementation; not confirmed as a general pretrained model | Verify exact source revision, dependencies, checkpoint status and UCI Gas Sensor Array Drift Dataset terms before any use | Functionally overlaps with LiteSensor-Net. Keep as an optional comparison; do not duplicate the active shortlist | DISCOVERED / CONDITIONAL COMPARATOR |
| Intelligent-ENose-Benchmark | Benchmarking methods for electronic-nose classification and sensor drift | Benchmark / evaluation framework, not a standalone model | Verify source license, dataset licenses, data provenance and dependencies | Complementary evaluation resource; not a model entry and not an adoption candidate | DISCOVERED / RESEARCH TOOL |

### Source links recorded for follow-up verification

- Anomalib / PatchCore / EfficientAD: https://github.com/open-edge-platform/anomalib
- DRAEM: https://github.com/VitjanZ/DRAEM
- iTransformer: https://github.com/thuml/iTransformer
- TimesNet: https://github.com/thuml/TimesNet
- GasSense: https://github.com/rahma307/gassense_nti
- Intelligent-ENose-Benchmark: https://github.com/sunjieseu/Intelligent-ENose-Benchmark
- UCI Gas Sensor Array Drift Dataset: https://archive.ics.uci.edu/dataset/224/gas+sensor+array+drift+dataset

### Guardrails and disposition

1. Do not call PatchCore, EfficientAD, DRAEM, iTransformer or TimesNet newly adopted pretrained models. The entries above identify methods/implementations; exact checkpoints may not exist or may have separate terms.
2. PatchCore, EfficientAD and DRAEM belong to one visual-anomaly comparison group. Avoid retaining all three as product dependencies unless a controlled benchmark shows a material advantage.
3. MOMENT and Granite PatchTST remain the existing time-series foundation-model candidates. iTransformer and TimesNet are optional research comparators, not automatic additions to the active stack.
4. LiteSensor-Net remains the existing e-nose code candidate. GasSense is only a possible comparator; dataset license and checkpoint status are unresolved.
5. The benchmark repository is a research tool, not an AI model. Do not count it as an additional model.
6. No candidate in this section has been downloaded, installed, integrated, trained, tested or validated by this documentation update.
7. No license is marked PASS until exact source revision, checkpoint, dependencies, data provenance and commercial-use/AI-training rights have been verified.
8. Global PUI89 duplicate check remains incomplete. Novelty screening of the AI HOME research topic is separate from model discovery and remains HOLD.
