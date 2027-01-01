# C01 Preliminary Novelty and Scope Screen — 2027-01-01

**Canonical topic:** C01 — Automatic Coconut Appearance-Group Classification under Visual Variations.  
**Gate:** G1 HOLD. This is a preliminary screen, not a systematic review or novelty clearance.

## Canonical boundary

The topic concerns four operational groups of observable external coconut appearance. It does not classify biological maturity, harvest readiness, freshness, commercial quality or defects. Any manuscript language or evaluation that implies those outcomes is out of scope unless the canonical registry is formally changed.

## Direct and adjacent prior art identified

1. **Parvathi and Tamil Selvi (2021), Biosystems Engineering.** Faster R-CNN detection of two coconut maturity stages in complex backgrounds. The work uses image augmentation and real-time image evaluation. DOI: 10.1016/j.biosystemseng.2020.12.002.
2. **Cabaluna, Bahinting and Alindayo (2024), IJACSA 15(11).** YOLOv8-based mature-coconut detection and monitoring. The study reports 260 close-shot images and laboratory-only testing; it reports mAP50 99.5%, mAP50-95 89.5%, precision 99.5% and recall 99.9%. The limited close-shot setup is a limitation, but the task is adjacent to visual classification under background/lighting variation.
3. **Mandava, Mittal and Hemalatha (2024), Materials Today: Proceedings 103.** Deep-learning identification of raw/ripened coconut maturity using YOLOv5s, YOLOv4-Tiny and MobileNet-SSD. DOI: 10.1016/j.matpr.2023.09.071.
4. **Rathinavel et al. (2025), Journal of Applied Horticulture 27(1).** Machine vision for coconut harvesting and collection, with healthy/defective green and brown coconut classes from field images; reported 85% accuracy and 88% precision. DOI: 10.37855/jah.2025.v27i01.25.
5. **Tejaswi et al. (2026), Procedia Computer Science 282.** Tender-coconut maturity-stage detection comparing YOLOv8-v10, DETR, EfficientDet and vision transformers. DOI: 10.1016/j.procs.2026.05.062.

## What C01 must not claim

- First coconut image classifier, first coconut maturity detector, first coconut grading system, or first use of vision under complex backgrounds.
- Biological maturity, freshness, quality, harvest readiness or defect recognition.
- Field-ready robustness, because the present benchmark contains no real coconut photographs.
- Real-world accuracy from the synthetic image-only model.

## Narrow contribution hypothesis

The potentially defensible contribution is a reproducible, balanced, group-disjoint synthetic benchmark for four operational appearance groups that are explicitly separate from maturity/quality labels, with multi-view nuisance variation and nuisance-specific held-out evaluation. The current v1.2 extension has 6,000 procedural images, 1,200 object groups, five views per group, five seeds and four balanced labels. The image-only HSV RBF-SVM achieved 68.9% accuracy in-distribution, with lower scores on held-out synthetic background and occlusion domains.

This is a benchmark contribution hypothesis, not yet a demonstrated novelty claim. The label taxonomy is a weighted synthetic score, not an expert-validated operational taxonomy. The renderer is stylized, not photorealistic. A systematic review of existing coconut appearance datasets, grading taxonomies, synthetic image benchmarks and domain-shift evaluation is still required.

## G1 blockers

1. Complete a reproducible systematic literature search, including Scopus/Web of Science or equivalent bibliographic databases if accessible without cost; record search strings, dates, inclusion/exclusion criteria and screened records.
2. Search public coconut image datasets and benchmark papers for equivalent non-maturity appearance taxonomies.
3. Establish why the four groups are useful as operational visual categories and how their boundaries could be interpreted by independent annotators without invoking maturity or quality.
4. Audit the renderer for physical plausibility and quantify the gap between procedural appearance and real coconut surfaces.
5. Obtain independent scientific review of the taxonomy and the synthetic benchmark design.

Until these are complete, G1 remains HOLD, the manuscript is not G6, and no Professor Review Queue release is permitted.
