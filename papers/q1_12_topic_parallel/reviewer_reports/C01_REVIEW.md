# Independent-style Reviewer Report — C01

**Manuscript:** Automatic Coconut Appearance-Group Classification under Visual Variations  
**Review outcome:** Major revision; not submission-ready.

**Strengths.** The manuscript has a bounded operational label (observable appearance groups), distinguishes this from biological maturity, and reports both in-distribution and nuisance-shift experiments. It preserves the degradation under unseen backgrounds and occlusion rather than hiding it.

**Major issues.** The synthetic image benchmark is not a substitute for orchard imagery. The label ontology requires independent agronomic/annotation review even though it does not claim maturity. Random image-level splits risk leakage if derivatives from the same scene/bunch cross partitions. The manuscript needs complete scene-grouped validation, per-class metrics, calibration and an explicit abstention policy. References and claim-level prior-art coverage remain preliminary.

**Evidence status.** Synthetic experiment documented; image-only benchmark approximately 68.9% accuracy and 68.2% macro-F1, with substantial domain-shift degradation. Real orchard validation NOT YET EVALUATED.

**Required next work.** Multi-orchard rights-cleared dataset, blinded multi-annotator protocol, external orchard test, grouped confidence intervals, systematic literature search and claim-level comparison.

**Recommendation.** Major revision. Do not claim harvest readiness or robust field performance.
