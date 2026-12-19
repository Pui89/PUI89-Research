# C01 Synthetic Appearance-Group Image Generator v0.1.0

**Status:** IMPLEMENTED IN SOURCE; TEST EXECUTION NOT YET VERIFIED  
**Canonical topic:** Automatic Coconut Appearance-Group Classification under Visual Variations.

## Implemented
A deterministic standard-library procedural renderer emits RGB PPM images and aligned instance masks for synthetic coconut-like elliptical surfaces. Scene parameters vary visible hue, saturation, brightness, surface texture, lighting gain, viewpoint yaw/elevation and a simple leaf-like occlusion. Automatic labels use the declared four-bin observable appearance score. Samples close to class boundaries are UNKNOWN rather than forced into a class.

A manifest records file SHA-256 hashes, scene parameters, provenance of synthetic ground truth, and family-level train/validation/test assignment. All views from a family share one split.

## Explicit boundaries
The four groups describe observable synthetic external appearance only. They are not biological maturity, harvest readiness, cultivar, internal quality, or harvesting safety. The renderer is schematic and not photorealistic; its appearance parameters are not calibrated to real coconut images.

## Run
```bash
py -m pytest -q tests/test_c01_appearance.py
py -c "from pui89_core.c01_appearance import generate_c01_dataset; print(generate_c01_dataset(256, 8901))"
```

## Evidence gate
Source and tests are committed, but tests have not been executed in this workflow. No external dataset rights have been approved, no model trained, and no real-world appearance performance or novelty is established. Training remains unauthorized pending file-level rights/provenance/privacy checks and founder approval. Novelty remains HOLD.
