# Independent-style Reviewer Report — C02

**Manuscript:** Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction  
**Review outcome:** Major revision; not submission-ready.

**Strengths.** The work defines a synthetic geometry benchmark with known transforms, reports 3D localization error, includes calibration and group-bootstrap analysis, and separates localization from reachability and safety.

**Major issues.** Detector/matcher performance and camera calibration uncertainty are not represented end-to-end. The group-bootstrap coverage result is unstable (nominal lower-bound coverage achieved in only 3/10 seeds). Prediction-region coverage must be paired with region size. Independent calibration, correspondence failure analysis and real orchard imagery are missing.

**Evidence status.** Synthetic triangulation only; mean 3D error about 7.08 cm and P95 about 22.02 cm. No physical localization, reachability or collision-free manipulation evidence.

**Required next work.** Complete coordinate-frame specification, uncertainty propagation, grouped scene splits, negative controls, detector/matcher baseline, external camera test and separate C02-R/C02-S evidence.

**Recommendation.** Major revision. Localization metrics cannot support reachability or harvesting-safety claims.
