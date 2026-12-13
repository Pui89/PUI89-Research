# C01 First-Paper Fast-Track Execution Record

**Portfolio decision:** Strategy A — maximum speed; all 12 topics continue in parallel.  
**Lead paper:** C01 — Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features.  
**Selection status:** FAST-TRACK LEAD CANDIDATE (provisional; selected for a bounded, measurable question, not because publication readiness has been established).  
**Record date:** 2026-12-14  
**Document status:** IMPLEMENTED on branch `q1-fast-track-c01-first-paper-20261214`.  
**Research status:** Literature scoping updated; rights, independent reference, experiments and manuscript readiness remain open.

## 1. Why C01 is the first-paper candidate

C01 can be narrowed to a non-destructive, RGB-based measurement and repeatability study without requiring robot hardware, arm calibration or unsafe field trials. It can use deterministic colour/texture measurements and repeated observations, with an explicit UNKNOWN/ABSTAIN outcome.

This is a scheduling choice only. C01 is **not** declared the most data-ready topic, novel, validated or Q1-ready. If rights-cleared orchard media or a defensible independent measurement reference cannot be obtained quickly, keep C01's desk research moving and promote another topic only after a documented readiness comparison.

## 2. Canonical scope and claim boundary

**Canonical title:** Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features.

**Research question to test:** Can directly measured, colour-calibrated visual features and repeated observations produce reproducible four-bin coconut *appearance* descriptions across trees, capture sessions and lighting conditions, while abstaining when the evidence is insufficient?

Four operational appearance bins:
1. Young green
2. Mature green
3. Yellow
4. Brown

These are appearance categories only. They are **not** biological maturity, internal quality, days-to-harvest or harvest-readiness labels. Do not infer cultivar, biology or harvest suitability from colour alone.

## 3. Mandatory operating constraints

- Zero human annotation or manual correction of images/video.
- Zero model-generated, clustering-generated or other pseudo-label ground truth.
- Permitted evidence: calibrated colour measurements, deterministic colour/texture rules, direct sensor measurements, temporal measurements, traceable metadata and independently measured references.
- A model prediction may be an experimental output, never its own ground truth.
- Emit UNKNOWN/ABSTAIN for occlusion, glare, poor exposure, missing calibration, ambiguous boundaries or insufficient temporal evidence.
- Synthetic and simulated data may test software only; never combine them with real-world validation results.
- Asset-level commercial AI/ML training, modification, publication, provenance and privacy rights must pass before training or dataset admission. Public visibility is not permission.
- Free/local/offline execution; no paid APIs, cloud GPUs, subscriptions, purchases, Kaggle or unapproved GitHub Actions.
- No field capture or physical activity without the required owner permission and safety approval.

## 4. Updated literature-risk screen (14 December 2026)

The preliminary review already in the repository is a scoping review, not a systematic review. A targeted update surfaced direct prior-art overlap:

| Prior work | What it means for C01 | Required response |
|---|---|---|
| Detection of maturity stages of coconuts in complex background using Faster R-CNN (2021), *Biosystems Engineering*, DOI: 10.1016/j.biosystemseng.2020.12.002 | Coconut colour/maturity perception in farm imagery is established prior work. | Do not claim first coconut image maturity system. Compare target unit, class definitions and split design. |
| Coconut Maturity Level Classification using Image Preprocessing and Deep Transfer Learning (2025 conference), DOI: 10.1109/RIVF68649.2025.11365215 | Three-class RGB image classification and transfer learning already exist. | Do not claim novelty from CNN classification or transfer learning alone. |
| Coconut Bunch Intelligence System (2026 IEEE conference), DOI: 10.1109/ICIPRoB69625.2026.11497814 | Four image labels (Immature, Mature, Over-mature, Unknown) and high reported classification metrics create substantial overlap. | Obtain and inspect full paper/supplement for label definitions, sample unit, data provenance, split grouping and independent testing before any novelty statement. Do not compare its reported accuracy directly with PUI89 results. |
| Classification of Coconut Fruit Ripeness Level Using CNN (2026), DOI: 10.53697/jkomitek.v6i1.3888 | Three-class coconut image classification is also reported in 2026. | Verify methods and licensing; include in the expanded evidence matrix. |
| Sánchez-Gendriz et al. (2026), acoustic coconut maturity classification, *AgriEngineering*, DOI: 10.3390/agriengineering8090395 | Repeated-measurement aggregation and fruit-disjoint evaluation are already explored in an acoustic modality. | Do not claim repeated-observation aggregation or fruit-disjoint splitting as new concepts; test their RGB-specific value only if supported by the full review. |

**Preliminary conclusion:** “Coconut image classification” and “four-class classification” are not defensible novelty claims. A possible research contribution is a rigorously specified, colour-calibrated *appearance measurement* protocol with deterministic abstention and repeatability analysis under grouped, independent capture conditions. This contribution remains a hypothesis until full-text screening and data feasibility checks are complete.

## 5. Implemented deterministic baseline — code implemented; real-world validity not tested

### 5.1 Input and calibration
- Accept only rights-cleared RGB images/video with source provenance and original-file hashes.
- Record camera/device, capture session, timestamp, viewpoint, approximate range, lighting condition and any available exposure metadata.
- Prefer a traceable colour reference card captured in the same lighting/session. If no valid reference is available, flag the sample as uncalibrated and do not silently treat raw RGB values as comparable across devices.
- Preserve original media; log every crop, resize, colour transform and derived frame.

### 5.2 Deterministic feature extraction
- Extract fruit-region colour statistics only where the region is independently defined by a permitted, reproducible geometric/measurement procedure. Do not use human-drawn boxes or masks.
- Compute calibrated colour features (e.g. Lab/HSV distributions), robust percentiles, chromaticity and simple texture descriptors.
- Version all thresholds, transforms and formulas. Thresholds must be fixed using a documented calibration/reference procedure, not tuned against a hidden test set.
- If reliable fruit-region isolation is not possible without unapproved annotations or model-generated pseudo-labels, narrow the experiment to image-level appearance measurements or mark the affected sample UNKNOWN.

### 5.3 Temporal evidence
- Use repeated captures only when timestamps and capture-session identity are traceable.
- Report within-session feature stability and between-session drift.
- Any frame association/tracking method must be separately specified and tested; its output is not a ground-truth appearance label.
- Do not infer biological stage transitions from a short video or colour change alone.

### 5.4 Output
For each eligible observation, produce:
- appearance-bin output or UNKNOWN;
- measured feature vector and calibration status;
- rule/version identifier;
- timestamp/session and asset provenance;
- uncertainty/abstention reason;
- reproducible processing log.

## 6. Evaluation protocol — specified, not frozen or run

**Primary endpoints (choose and freeze before test access):**
- repeatability of calibrated visual measurements across repeated captures; and
- abstention coverage versus measurement ambiguity under pre-specified conditions.

**Secondary analyses:**
- within-fruit/session and between-session feature variation;
- sensitivity to lighting, glare, shade, occlusion, blur, range and camera changes;
- stability of deterministic bin assignments when calibration is valid;
- UNKNOWN rate and reason distribution;
- CPU inference/preprocessing latency, peak RAM and model/code footprint if measured.

**Grouping and leakage controls:**
- Keep all frames, crops and derived versions of one fruit/capture event together.
- Group by tree, orchard/site and capture session.
- Hold out complete groups; use an independent orchard/site test only if lawful data and sufficient sampling exist.
- Hash and freeze manifests/splits before final evaluation.

**Ground-truth rule:** Without an independent, traceable reference for the intended appearance bins, report measurement repeatability and consistency only. Do not report classification accuracy, biological validity or harvest-readiness accuracy.

## 7. Work packages and current status

| Work package | Current status | Evidence / exit condition |
|---|---|---|
| WP1 Literature and novelty | **IMPLEMENTED — targeted full-text audit** | Added `C01_LITERATURE_NOVELTY_EVIDENCE_MATRIX_2026-12-14.md`. Full publisher PDF inspected for Rizki et al. (2026); IEEE 2026 four-class abstract and author-uploaded landing page inspected, but PDF endpoint inaccessible. Systematic database screening and independent novelty review remain NOT COMPLETE. |
| WP2 Data and rights | **PARTIALLY ASSESSED — BLOCKED** | The C01 asset register currently contains only its header (no admitted assets). The latest Wave 57 register contains a RawRipe candidate describing 1,630 images (72 raw and 78 ripe); its README claims CC BY 4.0, but original capture provenance and per-asset rights remain unresolved, so status is HOLD—not approved for training. No C01 asset is cleared. |
| WP3 Ground truth / measurement reference | **NOT ASSESSED** | Specify and verify traceable colour calibration and independent reference basis. No pseudo-labels. |
| WP4 Method and baselines | **IMPLEMENTED — deterministic baseline code** | Added CPU-only RGB affine calibration fitting, CIELAB pixel measurement, robust summaries, fail-closed four-band output and UNKNOWN handling in `research_tools/coconut_colorimetry.py`. This is a measurement baseline, not a trained model. |
| WP5 Evaluation protocol | **PROPOSED** | Freeze endpoints, sampling unit, grouped splits and statistical plan after data feasibility. |
| WP6 Implementation and tests | **TESTED — synthetic software fixtures only** | Nine local unit tests pass for colour conversion, affine calibration, singular-fit rejection, approval gates, overlap handling and no-pseudo-label behaviour. No real coconut media or calibration validation was used. |
| WP7 Experiments | **NOT RUN** | No training, inference evaluation or real-data metrics claimed. |
| WP8 Manuscript | **NOT READY** | Prepare structure only after WP1–WP5 establish a defensible study. |
| WP9 Journal fit | **NOT ASSESSED** | Check current journal scope, instructions and authoritative current Q1 category/year before submission. |

## 8. Data-readiness audit (repository snapshot checked 14 December 2026)\n\n- `datasets/register/coconut_harvest_ai_assets.csv` contains its schema header but no asset records.\n- The latest checked global candidate register lists RawRipe as a coconut-related candidate, but records original capture provenance as pending and says the source image rights are unresolved. Its candidate status is HOLD. A public CC BY 4.0 claim in a repository README is not sufficient to clear the original media or every included file.\n- The checked global candidate register also contains CropDriveSD and CitrusFarm, but these are crop/agricultural datasets, not coconut appearance ground truth; they are not substitutes for C01 labels or reference measurements.\n- Therefore, **approved C01 training assets = 0 in the checked register**. No download, training, or real-data evaluation is authorized by this record. The new deterministic colourimetry baseline does not require model training.\n\n## 9. Implemented repository artefacts\n\n- [C01 Literature and Novelty Evidence Matrix](C01_LITERATURE_NOVELTY_EVIDENCE_MATRIX_2026-12-14.md) — targeted full-text audit, prior-art comparison, reporting ambiguities and novelty decisions.\n- [C01 Deterministic Colourimetry Protocol v0.1](C01_DETERMINISTIC_COLOURIMETRY_PROTOCOL_V0.1.md) — proposed capture, calibration, reference, grouping and statistical gates.\n- [`research_tools/coconut_colorimetry.py`](../../../../research_tools/coconut_colorimetry.py) — deterministic CPU baseline; calibration candidates remain pending validation.\n- [`research_tools/test_coconut_colorimetry.py`](../../../../research_tools/test_coconut_colorimetry.py) — nine synthetic software tests.\n\n## 10. Immediate execution order

1. Verify the 2026 IEEE four-label coconut paper in full text; extract class definitions, data unit, split method, ground truth and limitations.
2. Expand and log a reproducible literature search across coconut RGB appearance/maturity, colour calibration, fruit-level repeatability, temporal consistency, selective prediction and orchard/site generalisation.
3. Audit the C01 asset register and global candidate register. Do not count a candidate as usable until exact commercial training and publication rights are evidenced.
4. Determine whether any lawful C01 assets include calibration references, tree/orchard/session metadata and repeated observations. If not, mark the evidence gap; do not invent or infer those fields.
5. Freeze a measurement protocol and statistical plan before accessing any held-out test data.
6. Run CPU-only deterministic software tests on synthetic fixtures first; label them SYNTHETIC SOFTWARE TESTS, not real-data experiments.
7. Start the real-data experiment only after the rights and measurement-reference gates pass.
8. Draft the manuscript with empirical-result placeholders left empty until actual experiments produce retained evidence.

## 11. Release rule

C01 may be submitted independently only after all applicable G1–G12 gates in the canonical 14 December execution plan are recorded PASS. If the literature shows no defensible contribution, or rights/reference evidence is unavailable, narrow or stop C01 and fast-track the next topic based on evidence—not by weakening the publication standard.

## 12. Source links for the screening log

- 2021 *Biosystems Engineering*: https://doi.org/10.1016/j.biosystemseng.2020.12.002
- 2025 RIVF / IEEE: https://doi.org/10.1109/RIVF68649.2025.11365215
- 2026 IEEE ICIPRoB: https://doi.org/10.1109/ICIPRoB69625.2026.11497814
- 2026 *Jurnal Komputer, Informasi dan Teknologi*: https://doi.org/10.53697/jkomitek.v6i1.3888
- 2026 *AgriEngineering* acoustic study: https://doi.org/10.3390/agriengineering8090395

**Integrity statement:** This record is an execution specification and preliminary literature screen. It is not a completed systematic review, cleared dataset, trained model, experiment, validated result, novelty determination, Q1 journal confirmation or submission-ready manuscript.
