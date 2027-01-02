# PUI89 C02 — Internal Adversarial Review

**Canonical topic:** C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction  
**Review date:** 2027-01-03  
**Review basis:** Current manuscript and `C02_SYNTHETIC_5SEED_EVIDENCE_20270101.md`, group-conformal comparison, canonical registry.  
**Review type:** Internal evidence-based review; not independent peer review or novelty clearance.

## Disposition

**MAJOR REVISION — not an advisor-ready completed paper and not journal-submission ready.** The existing full draft is suitable only for a narrowly scoped early methods discussion. Its strongest evidence is a synthetic known-correspondence triangulation experiment, not an end-to-end occlusion-aware fruit-localization system.

## Verified evidence

- Five deterministic seeds; 1,200 generated records per seed; 36 held-out scenario groups per seed; scenario-group split audit reported no group crossing splits.
- Mean 3D localization error across seeds: **0.0708 m** (SD 0.0040 m); mean P95 error **0.2202 m** (SD 0.0152 m); range MAE **0.0706 m**.
- Corrected selector chose scale 1.25 in all five seeds. Mean test position coverage was **97.20%** and mean range coverage **97.67%**.
- Group-bootstrap lower bounds for nominal 95% position coverage remained below 95% in three of five seeds. Coverage therefore is not robustly established at the group level.
- Cross-record correspondence permutation negative control passed in all five seeds; leave-one-view-out and pixel-noise stress tests are documented.
- Evidence is structured synthetic pinhole projection only. Known view IDs/correspondences and fixed calibration are supplied by the generator.

## Major scientific issues

1. **Scope mismatch risk:** the canonical title includes occlusion-aware localization, but the current experiment begins after correspondence is known. It does not detect coconuts, match views, select visible measurement points or estimate camera pose from image data.
2. **Uncertainty calibration:** point coverage above 95% is insufficient when group-bootstrap lower bounds miss the nominal target in three of five seeds. The paper must report coverage together with prediction-region size and abstention/failure rates.
3. **Weak comparator set:** a single-view median-range sanity baseline is not a strong state-of-the-art comparator. The closest orchard dual-view and RGB-D fruit-localization methods require direct protocol-level comparison.
4. **Calibration uncertainty:** fixed/known calibration does not represent intrinsic/extrinsic calibration error or detector/matcher uncertainty.
5. **Novelty HOLD:** occlusion-aware dual-view fruit localization and RGB-D fruit localization are established prior art. Only a narrow uncertainty-calibration contribution remains plausible, and it is not cleared.
6. **External validity:** no real coconut imagery, physical camera calibration, orchard measurements or metrology reference exists in this evidence package.

## Required correction before advisor-ready release

- Narrow the current claim to known-correspondence synthetic geometric localization and group-level uncertainty analysis unless detector/matcher components are implemented and tested.
- Reconcile all reported coverage counts to the exact evidence file and seed set; do not mix five-seed and ten-seed summaries.
- Include region size/coverage trade-off, all per-seed intervals and failed/abstained cases.
- Add a stronger comparator or explicitly state that no state-of-the-art comparison has been completed.
- Complete claim-level DOI/source verification and closest-prior-art comparison.
- Keep C02-R reachability and C02-S safety/recovery as separate subordinate studies; localization is not reachability or safety.

## Advisor discussion questions

1. Is the current known-correspondence geometry study a sufficiently useful standalone contribution, or should it remain only a component benchmark within an end-to-end perception paper?
2. Should the next decisive experiment prioritize camera-calibration uncertainty, correspondence failure, or direct dual-view/RGB-D comparator implementation?
3. What uncertainty coverage criterion is acceptable at scenario-group level, and what region-size cost is tolerable?

**G1 novelty: HOLD · G6: NOT PASSED · Classification: MAJOR REVISION · Q1 submission: NOT READY**
