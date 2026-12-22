# C01 Synthetic Data Scaffold

## Implemented source
- `c01_contract.py`: validates Founder-approved G0-G3 profiles, bounded class/nuisance
  parameters, and builds deterministic pre-render ground-truth records.
- `c01_manifest_audit.py`: audits JSONL metadata, unique sample IDs, synthetic label
  provenance, SHA-256 format and optional file hashes, base-family split leakage, and
  counterfactual label consistency.
- Example profile file remains deliberately `NOT_APPROVED`; no visual group taxonomy
  is invented by this code.

## Founder approval gate
Approve observable external-appearance definitions for exactly G0, G1, G2 and G3.
Each profile must define the same numeric feature keys and bounded ranges. Every pair
of groups must be separated by at least one declared feature range. Record approval in
`founder_approval.status` and `founder_approval.approval_ref`.

Do not infer maturity, ripeness, cultivar, internal quality, harvest readiness or safety.
No human annotation, manual correction or AI pseudo-labels are permitted.

## Validate and audit
Run with Python 3 standard library only:

    python c01_contract.py config/c01_profiles.example.json
    python c01_manifest_audit.py path/to/manifest.jsonl --image-root path/to/images

The example config is expected to fail until the approval gate is completed. The audit
returns PASS only when required metadata and integrity checks pass. Absent groups are
reported as warnings; coverage thresholds and scientific plausibility still require a
pre-registered study protocol and independent review.

## Evidence status
Source implementation is committed. Test files are authored; execution status must be
reported separately. No renderer, image generator, image generation, dataset, model,
training, real-world transfer or physical validation is claimed.

## Renderer-neutral adapter (implemented; renderer not selected)

- `renderer_adapter.py` defines an injected `RendererAdapter` contract. A separately
  screened renderer can implement `render(scene, destination)`; no rendering package
  is imported, installed, or selected by this scaffold.
- Ground truth is constructed from approved pre-render scene configuration before the
  renderer is called. After a non-empty output file exists, the adapter computes its
  SHA-256 and writes an atomic JSONL manifest binding the label to that file.
- The adapter rejects unapproved profiles, duplicate/unsafe sample IDs, unsupported
  output extensions, missing outputs and empty outputs. A failed batch does not publish
  a completion manifest.
- Test doubles write fixture bytes only; they are not image files and do not demonstrate
  actual rendering.

### Run adapter contract tests

From this directory:

    python -m unittest discover -s tests -p "test_renderer_adapter.py" -v

Tests are authored but must be run and their result recorded separately. No real renderer,
image generation, dataset generation, training, evaluation or physical validation is
claimed. G0-G3 definitions remain Founder-controlled and `NOT_APPROVED` in the example.
