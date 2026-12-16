# PUI89 Synthetic CAD Box Benchmark — Run Record

**Run date:** 17 December 2026  
**Code:** `research_tools/single_image_3d.py` and `research_tools/generate_synthetic_box_dataset.py`  
**Execution:** isolated local Python runtime; Python standard library only  
**Status:** **SYNTHETIC SMOKE TEST PASSED** — not an image-to-3D model benchmark or physical validation.

## Configuration

```bash
python research_tools/generate_synthetic_box_dataset.py \
  --out /tmp/pui89_box_benchmark_20261217 \
  --families 30 --views-per-family 3 --seed 8901 --size 192
python -m unittest discover -s research_tools -p 'test_single_image_3d.py' -v
```

## Results

| Measure | Result |
|---|---:|
| CAD families | 30 |
| Views per family | 3 |
| Synthetic PPM images | 90 |
| CAD-derived JSON labels | 90 |
| Train families | 21 |
| Validation families | 4 |
| Test families | 5 |
| Random seed | 8901 |
| Unit tests | 12/12 PASS |
| Split leakage audit | PASS |
| Cross-split CAD-family/hash/source conflicts | 0 |

The generated manifest was passed through the grouped leakage auditor. It returned `PASS`, 90 records, no schema errors and no cross-split leakage for the configured CAD-family/hash/source keys.

## What this proves

- The dependency-free box generator runs end-to-end.
- It deterministically renders simple orthographic CAD-box views to ASCII PPM.
- It emits labels from known parametric dimensions, not from a model prediction.
- Views from one CAD family are kept in a single split.
- The supplied unit tests pass in the isolated local runtime.

## What this does not prove

- No arbitrary CAD import, STEP/IGES parsing or production CAD renderer.
- No smartphone camera simulation, perspective/lens model, lighting/material realism, sensor noise or real image ingestion.
- No learned depth/normal model, image-to-3D reconstruction, view-quality predictor or learned reliability model.
- No accuracy claim, μm-level result, statistical generalisation claim or comparison with the paper's reported results.
- No physical parts, calibrated metrology instrument, tolerance certification, product integration or safety validation.
- The generated files were created in a temporary local directory and are **not committed as a dataset** in this repository.

## Next evidence gates

1. Expand the synthetic geometry families beyond boxes using original or rights-cleared parametric CAD.
2. Add a validated perspective-camera model and image-quality corruption controls.
3. Add image/label integrity verification and frozen family-level split manifests.
4. Implement and compare a separately licensed reconstruction baseline only after model/weights/dependency rights and origin checks.
5. Validate with independent physical measurements only after synthetic protocol review.

**Decision:** keep this prototype at **SYNTHETIC RESEARCH BASELINE**. It is not approved for manufacturing inspection or product use.
