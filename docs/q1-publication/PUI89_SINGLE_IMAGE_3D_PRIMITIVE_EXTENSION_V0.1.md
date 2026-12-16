# PUI89 Single-Image 3D Inspection — Analytic Primitive Extension v0.1

**Status:** IMPLEMENTED (research utility) · TESTED (isolated primitive test harness) · NOT YET INTEGRATED / NOT VALIDATED

## Purpose

Extend the synthetic CAD ground-truth baseline beyond rectangular boxes with two additional parametric families:

1. Right circular cylinders.
2. Two-level, axis-aligned stepped prisms formed by the union of two cuboids.

This is geometry-ground-truth infrastructure. It is not an image-to-3D model, CAD importer, photorealistic renderer, or metrology instrument.

## Analytic ground truth

### Right circular cylinder

Inputs: radius (r), height (h), in millimetres.

- Volume: (V = \pi r^2 h)
- Total surface area: (A = 2\pi r(r+h))
- Diameter: (d = 2r)

### Two-level stepped prism

The upper cuboid must sit entirely inside the base cuboid footprint. Let base dimensions be (b_x,b_y,b_h), upper dimensions (u_x,u_y,u_h), and upper footprint offsets (o_x,o_y).

- Volume: (V = b_xb_yb_h + u_xu_yu_h)
- Exposed surface area: (A = A_{base} + A_{upper} - 2u_xu_y)
- Overhangs, negative offsets, non-numeric offsets, and boolean offsets are rejected.

All labels are calculated from supplied parametric geometry. Predictions are never used as ground truth.

## Governance

- Source kind is restricted to `synthetic_cad`.
- Split values are restricted to `train`, `validation`, or `test`.
- Each output contains a deterministic sample identifier and SHA-256 digest of its canonical geometry payload.
- Hidden geometry is not assumed observable from a single camera view.
- No human annotation or pseudo-labels are generated.
- No safety-critical manufacturing release or product approval is authorized.

## Files

- `research_tools/single_image_3d_primitives.py`
- `research_tools/test_single_image_3d_primitives.py`

## Local test evidence

The primitive test suite was executed in an isolated local Python harness:

- **9/9 primitive tests passed.**
- The harness supplied the shared `EvidenceError` and allowed-split interface expected from `single_image_3d.py`.
- This was not GitHub Actions, not CI, and not a full repository integration test.

## Remaining work

1. Integrate these primitive generators into the dataset generator with family-level split isolation.
2. Add deterministic image rendering for cylinders and stepped prisms.
3. Add perspective, lens distortion, lighting, material, occlusion, and sensor-noise controls.
4. Add independent CAD/mesh cross-checks for volume and surface area.
5. Run the complete repository test suite locally without GitHub Actions.
6. Only later, add a learned model baseline after model/weight/dependency licensing and origin screening.

**Decision:** synthetic research extension only. No claims about real-image dimensional accuracy or physical inspection performance.
