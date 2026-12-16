# C01 Counterfactual Synthetic Data & Metamorphic Test Extension

**Status:** Implemented on a draft feature branch. Test execution and real-data validation are separate gates.

The utility creates paired counterfactuals from an image plus an object mask that must be declared as SIMULATOR_GEOMETRY or INDEPENDENT_VERIFIED_SOURCE. The mask hash and declaration are recorded; the declaration is caller-supplied and must be independently audited. It applies bounded channel-wise photometric perturbations and a deterministic, histogram-preserving background pixel permutation. It records hashes, transform parameters, clipping, and inverse-transform error on the object region.

Ground truth is not created by the counterfactual generator. Appearance bins must continue to come only from the existing deterministic colourimetry protocol using approved calibration and four pre-frozen, non-overlapping appearance bands. Otherwise the result is UNKNOWN. No human annotations, model predictions, pseudo-labels, biological maturity, internal quality, cultivar, or harvest-readiness inference are permitted.

Metamorphic checks compare canonical and counterfactual Lab summaries. UNKNOWN must remain UNKNOWN; otherwise the appearance bin must remain stable and each Lab median must stay within the predeclared tolerance. Synthetic tests do not prove physical-camera invariance or orchard generalisation.

Run from the research_tools directory: `python -m unittest test_coconut_colorimetry.py test_counterfactual_metamorphic.py`. Generate a pair with `python counterfactual_metamorphic.py --image scene.png --simulator-mask object-mask.png --mask-provenance SIMULATOR_GEOMETRY --out output/`. The mask provenance argument is mandatory.