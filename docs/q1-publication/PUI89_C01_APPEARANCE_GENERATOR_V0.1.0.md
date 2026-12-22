# C01 Synthetic Appearance-Group Image Generator v0.1.0

**Status:** IMPLEMENTED IN SOURCE; FORMAT DEFECT CORRECTED; TEST EXECUTION NOT YET VERIFIED  
**Canonical topic:** Automatic Coconut Appearance-Group Classification under Visual Variations.

## Implemented
A deterministic standard-library procedural renderer emits RGB PPM images and aligned instance masks for synthetic coconut-like elliptical surfaces. Scene parameters vary visible hue, saturation, brightness, surface texture, lighting gain, viewpoint yaw/elevation and a simple leaf-like occlusion. Automatic labels use the declared four-bin observable appearance score. Samples close to class boundaries are UNKNOWN rather than forced into a class.

The PPM/PGM image headers and JSON manifest now use standards-compliant newline delimiters. A manifest records file SHA-256 hashes, scene parameters, provenance of synthetic ground truth, and family-level train/validation/test assignment. All views from a family share one split.

## Explicit boundaries
The four groups describe observable synthetic external appearance only. They are not biological maturity, harvest readiness, cultivar, internal quality, or harvesting safety. The renderer is schematic and not photorealistic; its appearance parameters are not calibrated to real coconut images.

## Run
```bash
py -m pytest -q tests/test_c01_appearance.py
py -c "from pui89_core.c01_appearance import generate_c01_dataset; print(generate_c01_dataset(256, 8901))"
```

## Evidence gate
Source and tests are committed, but tests have not been executed in this workflow. No external dataset rights have been approved, no model trained, and no real-world appearance performance or novelty is established. Training remains unauthorized pending file-level rights/provenance/privacy checks and founder approval. Novelty remains HOLD.


## Q1 research limitation

The four labels are generated from a weighted synthetic appearance score, so the current benchmark risks circularity: the label is mathematically derived from the same visual attributes the model observes. It is a pipeline prototype, not evidence of a real coconut appearance classifier. A Q1 submission requires an independently justified taxonomy, claim-level novelty review, robust baselines/ablations, and an independently rights-cleared real-image evaluation or a strong methodological contribution. See [PUI89_C01_Q1_EXPERIMENT_PROTOCOL_V0.1.0.md](PUI89_C01_Q1_EXPERIMENT_PROTOCOL_V0.1.0.md).

**Q1 readiness: NOT READY. Novelty: HOLD. Training: NOT AUTHORIZED.**
