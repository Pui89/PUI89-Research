# Independent-style Reviewer Report — S01

**Manuscript:** Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation  
**Review outcome:** Major revision; current predictive claim unsupported.

**Strengths.** The manuscript correctly conditions traversability on a declared robot/gait envelope and explicitly rejects universal terrain-safety claims. It includes a synthetic protocol and majority baseline.

**Major issues.** The current learner is below the majority baseline in all ten seeds (about 81.88% accuracy and 61.77% macro-F1 versus about 95.02% majority accuracy). The generator's support/contact assumptions require validation. False-safe risk, calibration and coverage need priority over aggregate accuracy. Physical terrain dynamics are absent.

**Evidence status.** Synthetic experiment only; no physical robot validation or demonstrated predictive advantage.

**Required next work.** Improve task/label design, compare transparent baselines on identical grouped splits, report false-safe metrics and uncertainty, validate contact mechanics, then conduct controlled low-energy robot trials.

**Recommendation.** Major revision. Do not claim useful or safe physical traversability prediction.
