# C01 Deterministic Coconut Appearance Colourimetry Protocol

**Protocol version:** 0.1 — specified, not approved or executed on real data  
**Canonical topic:** C01 — Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features  
**Operating rule:** Zero human image annotation; zero pseudo-label ground truth.

## 1. Research question

Under a fixed capture geometry and traceable colour-reference protocol, how repeatable are deterministic CIELAB measurements of coconut surface appearance across repeated captures, lighting conditions and camera devices, and what coverage/abstention is achieved when mapping measurements to four pre-frozen operational appearance bands?

This study measures *appearance*. It does not infer biological maturity, internal quality, harvest readiness, days after pollination or yield.

## 2. Measurement outputs

For each source image, retain:
- immutable asset ID, source URL/permission reference and SHA-256;
- capture session, date/time, camera/device and image metadata;
- fixed normalized camera-geometry ROI and its protocol version;
- calibration ID, calibration status and source reference-card hash;
- CIE L*, a*, b* pixel-distribution p10/median/p90;
- four-band appearance output or UNKNOWN;
- abstention reason and processing/software revision.

The tool must not create a label from a model, cluster, embedding, annotator, or predicted output.

## 3. Capture protocol — proposed

1. Use only a rights-cleared coconut fruit/orchard image or video source with commercial AI/ML and publication permissions confirmed at asset level.
2. Define the camera fixture and normalized ROI once for a given setup. The ROI must not be manually drawn or adjusted per fruit.
3. Capture the colour reference card and coconut surface under the same lighting and camera settings. Keep the chart at a documented orientation and plane relative to the fruit.
4. Record device make/model, lens, firmware/software version, exposure, white-balance mode, focal length if available, distance, angle, lighting category and capture session. Unknown metadata remains null; do not infer it.
5. Where an approved colourimeter/spectrophotometer is available, obtain repeat measurements from pre-specified surface locations. These are physical instrument measurements, not human visual labels or image annotations.
6. Repeat captures across sessions and the planned illumination/device strata. Do not claim all-weather or cross-device coverage unless measured.
7. Do not buy hardware, rent paid services or use China-origin/China-controlled technology without separate Founder approval. Existing approved resources only.

## 4. Calibration

- The fixed patch layout records normalized patch ROIs and traceable reference RGB values from the exact chart/version.
- Fit an RGB affine correction on the calibration capture set only.
- Reserve independent patches and/or separate chart captures for calibration validation. Do not validate on the same patches used to fit the transform.
- Record chart manufacturer, model, serial/batch where available, reference-value source, illuminant/observer assumptions, expiry/condition and calibration procedure.
- The script's fitted calibration file is automatically marked PENDING_VALIDATION. It cannot produce a stage until an authorized review changes the calibration and band status to APPROVED with evidence.
- Report ΔE00 (or a pre-specified appropriate colour-difference measure) against independent instrument/reference measurements, bias and limits of agreement. A successful software fit is not proof of calibration accuracy.

## 5. Four appearance bands

The four operational names are:
- YOUNG_GREEN
- MATURE_GREEN
- YELLOW
- BROWN

They are not biological categories. Numeric Lab bounds must be:
1. based on a traceable, pre-declared appearance/colour reference specification;
2. fixed before the held-out evaluation;
3. complete for all four classes;
4. non-overlapping, with explicit out-of-range handling;
5. approved independently with a documented evidence reference.

No person may inspect images and assign/correct labels. No model prediction, clustering result or pseudo-label may define the bands. If a valid external specification and reference cannot be established, leave all appearance stages UNKNOWN and report only continuous colour measurements.

## 6. Sampling and leakage prevention

- Primary unit: individual fruit; retain tree, orchard/site, bunch and capture-session identifiers where lawfully available.
- Keep every frame, view, crop and transformed copy of the same fruit/capture event in one split.
- Group train/validation/test partitions by the highest relevant independent unit (prefer orchard/site; otherwise tree and session). Do not use random image-level splitting.
- Reserve an independent orchard/site if the available rights-cleared data and sample-size calculation support it.
- Hash and freeze manifests and split assignments before evaluation.
- Determine sample size from pilot measurement variance, clustering and the precision target for the primary measurement endpoint. Do not invent a convenient target count.

## 7. Endpoints and analysis plan

**Primary endpoints (to be frozen before test access):**
- agreement between calibrated image-derived Lab measurements and independent instrument measurements (e.g. median and 95th-percentile ΔE00);
- within-fruit repeatability across repeated captures under the same setup.

**Secondary endpoints:**
- between-session and between-device measurement variation;
- effect of illumination, angle, distance, glare and occlusion;
- calibration failure rate;
- four-band assignment coverage and UNKNOWN/abstention rate;
- CPU processing latency distribution and peak RAM.

**Statistics:**
- report confidence intervals and effect sizes;
- use resampling that respects fruit/tree/orchard clustering;
- use a pre-specified mixed-effects or repeated-measures analysis where justified;
- report all strata, missingness and failures;
- do not treat multiple pixels or frames from one fruit as independent biological samples.

If no independent colourimeter/spectrophotometer reference is available, do not claim measurement accuracy or instrument agreement. Report repeatability/consistency only, with the limitation explicit.

## 8. Synthetic software test boundary

The current unit tests use synthetic pixel arrays and synthetic colour-card patches. They verify:
- sRGB-to-CIELAB conversion on known black/white references;
- affine calibration fitting on synthetic patch values;
- singular calibration rejection;
- fail-closed UNKNOWN when calibration/bands are not approved;
- UNKNOWN for overlapping bands;
- no pseudo-label or training side effects.

These tests do not validate camera calibration, fruit appearance bands, real coconut imagery, orchard generalisation or scientific hypotheses.

## 9. Stop/go gates

| Gate | Pass condition | Current status |
|---|---|---|
| G1 — Asset rights | Per-file commercial training and publication rights, provenance and privacy pass | BLOCKED — no approved C01 assets in checked register |
| G2 — Capture metadata | Fixture, ROI, device and session metadata specification frozen | SPECIFIED — real capture inventory absent |
| G3 — Calibration reference | Traceable chart and independent validation reference identified | NOT ASSESSED |
| G4 — Appearance bands | Four non-overlapping bands grounded in a pre-declared reference and approved | BLOCKED — no reference/band approval |
| G5 — Sampling/statistics | Sample-size rationale, grouped split and analysis plan frozen | PROPOSED |
| G6 — Software baseline | Deterministic CPU code and synthetic tests pass | TESTED — 9 synthetic unit tests |
| G7 — Real-data validation | Independent reference and rights-cleared samples measured | NOT RUN |
| G8 — Manuscript | Claims trace to retained real-data evidence and independent review | NOT READY |

## 10. Claim boundary

Allowed after corresponding evidence exists:
- measured CIELAB surface appearance distributions;
- calibration error/agreement against the named reference instrument;
- repeatability under the explicitly tested setup;
- appearance-band coverage and UNKNOWN rate.

Not allowed without additional independent evidence:
- biological maturity classification;
- internal quality, coconut water/flesh quality or days-to-harvest;
- harvest readiness or harvest success;
- universal cultivar/orchard/camera/weather generalisation;
- physical harvesting performance or robot safety.
