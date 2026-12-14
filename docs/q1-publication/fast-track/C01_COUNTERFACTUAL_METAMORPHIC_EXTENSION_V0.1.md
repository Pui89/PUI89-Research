# C01 Counterfactual Synthetic Data & Metamorphic Test Extension

**Status:** Implemented on a draft feature branch. Test execution and real-data validation are separate gates.

The utility creates paired counterfactuals from an image plus an object mask that must originate from simulator geometry or another independently verified source. It applies bounded channel-wise photometric perturbations and a deterministic, histogram-preserving background pixel permutation. It records hashes, transform parameters, clipping, and inverse-transform error on the object region.

Ground truth is not created by the counterfactual generator. Appearance bins must continue to come only from the existing deterministic colourimetry protocol using approved calibration and four pre-frozen, non-overlapping appearance bands. Otherwise the result is UNKNOWN. No human annotations, model predictions, pseudo-labels, biological maturity, internal quality, cultivar, or harvest-readiness inference are permitted.

Metamorphic checks compare canonical and counterfactual Lab summaries. UNKNOWN must remain UNKNOWN; otherwise the predeclared Lab tolerance and appearance bin must remain stable. Synthetic tests do not prove physical-camera invariance or orchard generalisation.
