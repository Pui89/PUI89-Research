# C01 Literature and Novelty Evidence Matrix — Full-Text Audit

**Audit date:** 2026-12-14  
**Scope:** Coconut RGB maturity/appearance classification, deterministic colour measurement, colour calibration, repeated observations and independent evaluation.  
**Review type:** Targeted scoping audit, not a systematic review or PRISMA review.  
**Decision:** Generic coconut image classification and four-class maturity classification are established prior art. C01 must not claim novelty on those grounds.

## 1. Executive finding

C01's defensible direction is not another supervised CNN that predicts coconut maturity from a folder of colour-labelled images. Multiple studies already report this. The current C01 operating rules also prohibit human image annotation and pseudo-label ground truth, so replicating conventional supervised-label pipelines is not acceptable.

The implementable C01 baseline is therefore a **deterministic, colour-calibrated appearance measurement pipeline**:
- measure RGB pixels from a fixed, reproducible camera-geometry region;
- fit an RGB-to-reference correction from a fixed-layout colour chart with traceable patch values;
- convert corrected sRGB to CIE L*a*b*;
- report robust pixel-distribution summaries;
- emit one of four pre-frozen *appearance* bands only when calibration and all four non-overlapping bands have independent approval;
- otherwise return UNKNOWN.

The four names (young green, mature green, yellow, brown) are operational appearance descriptions, not biological maturity, internal quality, days-to-harvest or harvest readiness. A colourimetric study cannot claim those biological outcomes without independent agronomic reference measurements.

**Potential research question (not yet approved as a final protocol):** Under a pre-specified capture fixture and reference-colour protocol, how repeatable and device/illumination-robust are deterministic CIELAB appearance measurements of coconut surfaces, and what coverage/abstention trade-off is obtained when converting them into four operational appearance bands?

This question is only potentially distinctive if a full literature review confirms that coconut-specific field repeatability, reference-instrument agreement, grouped independent capture evaluation and fail-closed abstention have not already been adequately studied.

## 2. Evidence matrix

| Study / source | Evidence inspected | Dataset / method reported | C01 overlap | Audit judgement / action |
|---|---|---|---|---|
| Terdwongworakul et al. (2009), *Biosystems Engineering*, DOI [10.1016/j.biosystemseng.2009.03.006](https://doi.org/10.1016/j.biosystemseng.2009.03.006) | Publisher record and abstract-level description in the existing C01 review | Fresh young Thai Nahm Wahn coconuts; physical, mechanical and physiological properties; flesh thickness correlated with days after pollination; non-destructive resonant-frequency model reported. | Important to distinguish appearance from biological maturity and to consider independent physical reference measurements. Not an RGB appearance-classifier benchmark. | Retain as a biological-reference source; do not generalize its cultivar/young-coconut results to all coconut products. |
| “Detection of maturity stages of coconuts in complex background using Faster R-CNN model” (2021), *Biosystems Engineering*, DOI [10.1016/j.biosystemseng.2020.12.002](https://doi.org/10.1016/j.biosystemseng.2020.12.002) | DOI/publisher bibliographic record and abstract-level information in the prior review | Coconut maturity-stage detection in complex farm backgrounds; Faster R-CNN compared with other detectors. | Establishes earlier image-based coconut maturity perception. | Do not claim first image-based coconut maturity system. Full-text extraction remains outstanding. |
| De Luna et al. (2025), “Coconut Maturity Level Classification using Image Preprocessing and Deep Transfer Learning,” RIVF 2025, DOI [10.1109/RIVF68649.2025.11365215](https://doi.org/10.1109/RIVF68649.2025.11365215) | IEEE abstract and bibliographic metadata; full paper not obtained in this audit | Abstract reports 3,000 coconut images in three groups (mature, pre-mature, young), transfer-learning comparisons using EfficientNet, MobileNetV2 and VGG16; VGG16 reported 96.17%; Jetson Nano deployment reported. | Directly overlaps RGB image maturity classification and edge deployment. | Classification/transfer learning/edge deployment are not new C01 claims. Obtain full text and verify sample independence, source rights and label protocol. |
| Rizki, Heriansyah & Verano (2026), “Classification of Coconut Fruit Ripeness Level Using CNN Method,” *Jurnal Komputer, Informasi dan Teknologi*, 6(1), DOI [10.53697/komitek.v6i1.3888](https://doi.org/10.53697/komitek.v6i1.3888) | **Full publisher PDF inspected**: https://penerbitadm.pubmedia.id/index.php/KOMITEK/article/download/3888/3445/21270 | Supervised VGG-19; three colour-described groups (immature, medium, mature); background removal, resizing, augmentation and 80:20 split described; abstract says 900 original images (300/class) augmented to 3,000. | Directly overlaps colour-based coconut image classification. | Full-text audit below. Do not reuse its labels/data as PUI89 ground truth; image rights and independent group split are not established by the article's CC BY licence. |
| Rajapaksha, Adikaram & Palihakkara (2026), “Coconut Bunch Intelligence System: Image-Based Maturity Classification and Nut Count Prediction,” ICIPRoB / IEEE, DOI [10.1109/ICIPRoB69625.2026.11497814](https://doi.org/10.1109/ICIPRoB69625.2026.11497814) | IEEE abstract plus author-uploaded ResearchGate abstract/full-text landing page; PDF download endpoint was inaccessible to this audit | 3,000 labelled images; four groups (Immature, Mature, Over-mature, Unknown); Teachable Machine and MobileNetV2; 99.0% accuracy reported. Separate nut-count task uses 240 bunch images and Roboflow annotations; YOLOv8n mAP@0.5 91.4%. | **Very high overlap** with four-class coconut image maturity classification. | Four-class image maturity classification is not a defensible novelty claim. Full paper/supplement and split design must be verified. Do not adopt manual/Roboflow annotation or pseudo-labels for PUI89. |
| Sánchez-Gendriz et al. (2026), *AgriEngineering*, DOI [10.3390/agriengineering8090395](https://doi.org/10.3390/agriengineering8090395) | Full open-access article, previously reviewed in the repository addendum | Acoustic maturity classification; repeated tapping events aggregated at fruit level; train/validation/test split grouped by fruit. | Repeated observations and fruit-disjoint evaluation are not novel concepts in coconut maturity research, though modality differs. | C01 must not claim repeated-measurement aggregation or fruit-disjoint splitting as new concepts. Focus, if supported, on RGB colour measurement and reference agreement. |
| Nixon, Outlaw & Leung (2020), “Accurate device-independent colorimetric measurements using smartphones,” *PLOS ONE*, DOI [10.1371/journal.pone.0230561](https://doi.org/10.1371/journal.pone.0230561) | Publisher article/abstract | Device calibration and ambient-light subtraction for smartphone colourimetry. | Colour calibration, device correction and image-based colour measurement are established methods outside coconut. | Do not claim generic RGB calibration or device independence as new. |
| Bernardi, Sbaglia & Papuzzo (2026), “A Mobile Application for Direct Light Compensation in Smartphone-Based Fruit Image Acquisition Systems,” *Sensors*, DOI [10.3390/s26134102](https://doi.org/10.3390/s26134102) | Publisher article and accessible methods/results text | Colour-card reference, ArUco geometry, RGB histogram matching, CIELAB and in-field bergamot measurements; paper reports comparison with inspection-chamber references. | Strong cross-crop prior art for colour-card calibration and field-light compensation. | Do not claim colour-card calibration, ArUco localization or histogram correction as new. This audit does not adopt its mobile-app workflow or any China-origin hardware/technology; PUI89 sourcing restrictions remain in force. |
| Chaitra Hegde, “Coconut Maturity Stage Classification” GitHub repository | Public README inspected; no dataset files included in repository listing | MobileNetV2, five stages, 501 images, 80/20 train/validation, reported ~99% validation accuracy; dataset itself not included. | Additional implementation-level prior art; provenance and split independence unclear. | Record as a non-peer-reviewed lead only; do not use model/data without exact licence, provenance and dependency review. |

## 3. Full-text audit: Rizki et al. (2026)

Publisher PDF: https://penerbitadm.pubmedia.id/index.php/KOMITEK/article/download/3888/3445/21270

### 3.1 What the paper reports

- Abstract: 900 original images, 300 per class, expanded by augmentation to 3,000.
- Method section: VGG-19 pretrained on ImageNet; background removal with rembg; resize to 224×224; normalization; augmentation; Adam; batch size 32; 10 epochs.
- Method section describes an 80:20 train-validation split and also describes the subjects as 3,000 images, 1,000 per class.
- Labels are described by coconut skin colour: immature (bright green), semi-ripe (yellow-green), ripe (brown).
- The result section presents a series of confusion matrices for test-set sizes of 40, 80, 120, 160 and 200 images per class. The 200-per-class matrix has 590/600 correct predictions (98.33%), consistent with the abstract's rounded 98% claim.

### 3.2 Reporting ambiguities to verify, not accusations

The article contains internal dataset/split descriptions that are not fully reconciled:
1. The abstract says 900 original images (300/class) plus augmentation to 3,000; the method later says 1,000 images/class (3,000 total), while the result narrative again says it begins with 300 original images/class.
2. The method calls the split 80:20 train-validation, while a figure labels it as train/test 80:20.
3. The result section varies the reported test sample count from 40 to 200 per class. The relationship among these test sets, the stated 80:20 split, repeated experiments and any model-selection use is not sufficiently clear from the inspected text.
4. The paper does not provide enough inspected evidence to establish grouping by fruit, tree, orchard or capture session, nor an independent orchard test.
5. The label reference is described visually by skin colour; an independent colorimeter/spectrophotometer or biological reference protocol is not clearly documented in the inspected methods.

These are reproducibility questions requiring author clarification or supplementary material. They are not proof of misconduct or proof that the reported result is wrong.

### 3.3 Implications for PUI89

- Do not use the reported accuracy as a directly comparable benchmark.
- Do not copy its three-class taxonomy as PUI89's four appearance bands.
- Do not claim that supervised CNN classification of coconut colour is new.
- The article's CC BY licence applies to the article as published; it does **not by itself** establish that the underlying coconut image files are available to PUI89 for commercial model training.
- The article's supervised dataset does not meet PUI89's zero-human-annotation/zero-pseudo-label policy unless an independent, rights-cleared, deterministic reference source is documented.

## 4. Full-text availability status: IEEE 2026 four-class study

The IEEE abstract and ResearchGate author-uploaded landing page agree that the study uses 3,000 labelled coconut images in four classes and reports 99.0% MobileNetV2 accuracy. It also describes a separate 240-image bunch-count dataset with Roboflow annotations.

The PDF download endpoint was not accessible during this audit. Therefore the following remain **NOT VERIFIED**:
- whether images represent individual fruit or bunch-level views for the four-class classifier;
- whether multiple views/frames from one fruit/tree/session are split across train and validation;
- how the four class labels were assigned and independently verified;
- the exact train/validation/test split and any external site test;
- source-file provenance and dataset licence;
- whether UNKNOWN is a true abstention category or simply another supervised class.

The abstract alone is sufficient to establish prior-art overlap, but not to critique the paper's methodology.

## 5. Novelty decision matrix

| Candidate claim | Evidence status | Decision |
|---|---|---|
| First coconut image maturity classifier | Prior image-based work exists from at least 2021. | REJECT |
| Novelty from using four image classes | Four-class coconut image classification reported in 2026. | REJECT |
| Novelty from CNN / VGG / MobileNet / transfer learning | Multiple coconut image studies already report these. | REJECT |
| Novelty from colour-card calibration or RGB-to-Lab conversion | Established in device-independent colourimetry and fruit imaging. | REJECT as a standalone claim |
| Novelty from temporal/repeated-observation aggregation | Repeated-event aggregation exists in coconut acoustic maturity work. | REJECT as a standalone claim |
| Coconut-specific deterministic appearance measurement with zero manual image labels, traceable colour reference, grouped field repeatability, instrument agreement and explicit UNKNOWN coverage | Not yet established as a gap; adjacent methods exist in other fruits and coconut classifiers use supervised labels. | CONDITIONAL — full systematic search and data feasibility required |
| Biological maturity or harvest readiness from appearance colour alone | No valid independent biological reference established for PUI89. | REJECT |

## 6. Research protocol changes required before real-data experiments

1. Retain the canonical C01 title, but define the outcome strictly as *appearance stage*, not biological maturity.
2. Freeze a standard capture fixture/geometry and fixed patch layout. The software ROI is geometry-defined, not hand-drawn per image.
3. Use traceable reference-chart patch values and, where feasible, independent colourimeter/spectrophotometer measurements. The calibration fit set and independent validation set must be separate.
4. Freeze four non-overlapping CIELAB appearance bands before opening evaluation data. The band definitions must be grounded in a documented colour reference/appearance specification, not manually assigned image labels and not model predictions.
5. Report colour difference against the independent instrument reference, within-fruit repeatability, between-session/device/illumination variation, calibration failure rate and UNKNOWN/abstention coverage.
6. Keep all images, frames and derived versions from one fruit/tree/session in the same group. Reserve independent orchard/site evaluation if lawful data and sufficient sampling exist.
7. Do not claim accuracy against biological maturity. If no independent reference exists, report repeatability and measurement consistency only.
8. Use only free/local CPU tools and technology with approved origin/licence. No paid cloud GPU, subscription, Kaggle, unapproved GitHub Actions, or China-origin/China-controlled technology.
9. No training is required for this deterministic baseline. A learned model can be considered only as a separately justified comparator that meets the same rights and governance rules.

## 7. Current status

| Workstream | Status | Reason |
|---|---|---|
| Targeted prior-art screen | IMPLEMENTED | Full PDF inspected for Rizki et al.; IEEE 2026 abstract inspected; adjacent colourimetry papers screened. |
| Systematic literature review | NOT COMPLETE | Database exports, full-text screening and complete citation chasing remain outstanding. |
| Research gap | CONDITIONAL | Candidate contribution is narrow; no novelty claim accepted. |
| Deterministic code baseline | IMPLEMENTED | CPU-only CIELAB measurement and calibration fit utility added in repository. |
| Synthetic software tests | TESTED | Nine local unit tests pass; synthetic fixtures only. |
| Real coconut data / rights | BLOCKED | No approved C01 assets in the checked register. |
| Independent instrument reference | NOT ASSESSED | No PUI89 reference measurements or approved instrument protocol. |
| Real-world experiment | NOT RUN | No real data, no training and no performance metrics. |

## 8. Sources

1. Rizki, M., Heriansyah, R., & Verano, D. (2026). Classification of Coconut Fruit Ripeness Level Using Convolutional Neural Network (CNN) Method. *Jurnal Komputer, Informasi dan Teknologi, 6*(1). https://doi.org/10.53697/komitek.v6i1.3888
2. Rajapaksha, R. M. P. U., Adikaram, K. K. L. B., & Palihakkara, I. (2026). Coconut Bunch Intelligence System: Image-Based Maturity Classification and Nut Count Prediction. ICIPRoB 2026. https://doi.org/10.1109/ICIPRoB69625.2026.11497814
3. De Luna, R. G., Alegre, J. C. M., Martinez, R. A. P., Ramos, M. R. N., Sadian, H. M. A., & Villanueva, O. G. G. (2025). Coconut Maturity Level Classification using Image Preprocessing and Deep Transfer Learning. RIVF 2025. https://doi.org/10.1109/RIVF68649.2025.11365215
4. Detection of maturity stages of coconuts in complex background using Faster R-CNN model. (2021). *Biosystems Engineering, 202*, 119–132. https://doi.org/10.1016/j.biosystemseng.2020.12.002
5. Terdwongworakul, A., Chaiyapong, S., Jarimopas, B., & Meeklangsaen, W. (2009). Physical properties of fresh young Thai coconut for maturity sorting. *Biosystems Engineering, 103*(2), 208–216. https://doi.org/10.1016/j.biosystemseng.2009.03.006
6. Sánchez-Gendriz, I., Gomes, G. F., & Guedes, L. A. (2026). Non-Destructive Coconut Maturity Classification from Tapping Sounds Using Frozen CLAP Embeddings and Multi-Event Aggregation. *AgriEngineering, 8*(9), 395. https://doi.org/10.3390/agriengineering8090395
7. Nixon, M., Outlaw, F., & Leung, T. S. (2020). Accurate device-independent colorimetric measurements using smartphones. *PLOS ONE*. https://doi.org/10.1371/journal.pone.0230561
8. Bernardi, B., Sbaglia, M., & Papuzzo, G. (2026). A Mobile Application for Direct Light Compensation in Smartphone-Based Fruit Image Acquisition Systems. *Sensors, 26*(13), 4102. https://doi.org/10.3390/s26134102

---
**Integrity notice:** This matrix is a targeted evidence audit. It does not establish systematic-review completeness, data rights, a confirmed research gap, biological validity, real-data performance, Q1 status or manuscript readiness.
