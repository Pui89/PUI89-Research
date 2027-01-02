# Independent-style Reviewer Report — M01

**Manuscript:** Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment  
**Review outcome:** Major revision; image-based depth claim not yet tested.

**Strengths.** The manuscript recognizes two-wheel-specific hazard factors and avoids unsafe floodwater riding recommendations.

**Major issues.** The current synthetic scenario-state baseline uses scalar measurements, not rider-view images. It scores about 82.02% accuracy and 64.43% macro-F1, below the 93.99% majority accuracy. There is no camera calibration, metric depth ground truth or scooter validation.

**Evidence status.** Ten-seed synthetic scalar baseline only; image-based depth and physical mobility hazard NOT YET EVALUATED.

**Required next work.** Calibrated rider-view dataset, surveyed road/water geometry, per-scene splits, metric depth error and interval coverage, independent two-wheel hazard envelope and safe controlled validation.

**Recommendation.** Major revision. Do not imply safe riding or validated flood-depth perception.
