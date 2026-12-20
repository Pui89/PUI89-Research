# C01 Synthetic Data Scaffold

## Current state
- Configuration validator and deterministic pre-render metadata-to-label builder: implemented in source.
- Example profile file: intentionally blocked (NOT_APPROVED; no profiles).
- Image rendering, sample generation, image hashing, dataset creation, training and evaluation: not implemented / not run.
- Unit tests: authored but not run in this repository environment.

## Founder approval gate
Approve observable external-appearance definitions for exactly G0, G1, G2 and G3.
Each profile must define the same numeric feature keys and bounded ranges. Every pair
of groups must be separated by at least one declared feature range. Record approval in
founder_approval.status and founder_approval.approval_ref.

Do not infer maturity, ripeness, cultivar, internal quality, harvest readiness or safety.
No human annotation, manual correction or AI pseudo-labels are permitted.

## Validate
Run with Python 3 standard library only, from this directory:

    python c01_contract.py config/c01_profiles.example.json

The example is expected to fail until the approval gate is completed. A successful
validation prints the canonical configuration SHA-256.

## Evidence discipline
The label builder records the group ID assigned in the pre-render scene configuration.
It does not inspect an image or use a model prediction. Records are marked SYNTHETIC.
An image SHA-256 can be attached only after an actual renderer creates the file.
No generation or test result is claimed by this commit.
