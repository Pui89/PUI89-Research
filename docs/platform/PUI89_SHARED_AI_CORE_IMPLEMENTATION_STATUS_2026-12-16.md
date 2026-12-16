# PUI89 Shared AI Core — Implementation Status

**Date:** 2026-12-16  
**Scope:** Initial executable synthetic-first foundation for all 12 registered research topics.  
**Status:** CODE COMMITTED; EXECUTION AND TESTS NOT YET VERIFIED.

## Implemented in this branch

- Canonical registry of exactly 12 research topics across six products.
- Deterministic synthetic scenario generation with explicit seeds.
- Rule-derived automatic ground truth with per-record provenance.
- Explicit synthetic_only, KNOWN status and no-human-annotation/no-pseudo-label manifest fields.
- SHA-256 manifest digest for generated JSONL content.
- Dataset validator checking required fields, duplicate IDs, topic codes, synthetic provenance and pseudo-label contamination.
- CLI commands: topics, generate, validate.
- Standard-library runtime: no model downloads, paid APIs, cloud services, GPU or external dataset required.
- Unit tests authored for registry, deterministic repeatability, all-topic generation, manifest and policy rejection.

## Important limitations

1. This is a working baseline architecture in source form, not a trained model or a validated AI system.
2. Synthetic labels represent only the declared toy/synthetic rules. They are not biological maturity labels, physical robot traversability certification, vehicle safety limits, medical/security truth or real-world ground truth.
3. Thresholds are research placeholders and must be reviewed by domain experts before any product decision or physical use.
4. Dataset rights are not applicable to generated records in the same way as third-party datasets, but all simulator assets, source assets and future external files still require file-level rights, privacy, provenance and origin review.
5. The SHA-256 digest is a content-integrity checksum, not proof of authorship, licensing or scientific validity.
6. Tests are authored but have not been executed in this GitHub-only implementation step. No GitHub Actions were triggered.

## Local verification (user-controlled)

From the repository root, with Python 3.10+:

```powershell
py -m venv .venv-pui89
.\\.venv-pui89\\Scripts\\python.exe -m pip install -e .
.\\.venv-pui89\\Scripts\\python.exe -m pip install pytest
.\\.venv-pui89\\Scripts\\python.exe -m pytest -q
.\\.venv-pui89\\Scripts\\python.exe -m pui89_core.cli topics
.\\.venv-pui89\\Scripts\\python.exe -m pui89_core.cli generate --topic C01 --count 100 --seed 89
.\\.venv-pui89\\Scripts\\python.exe -m pui89_core.cli validate artifacts/C01_synthetic_seed89.jsonl
```

Do not install globally. These commands are optional and require the user's explicit execution. The package itself uses only the Python standard library; pytest is needed only for the test suite.

## Evidence status

| Item | Status |
|---|---|
| Architecture and registry documented | IMPLEMENTED |
| Python source and CLI committed | IMPLEMENTED |
| Tests authored | IMPLEMENTED |
| Tests executed | NOT YET VERIFIED |
| Model training/checkpoints | NOT STARTED |
| Third-party datasets rights approval | PENDING per dataset |
| Physical/sim-to-real validation | NOT STARTED |
| Product readiness | NOT CLAIMED |


## Additional implementation — evaluation and robustness

The branch now also includes:
- Prediction-only evaluation with accuracy, per-class precision/recall/F1, macro-F1, confusion matrix, coverage and expected calibration error.
- Fail-closed checks for duplicate/unknown prediction IDs and invalid confidence values.
- Numeric counterfactual perturbation helpers that preserve the parent record and do not mutate the original.
- Label-stability summaries for synthetic sensitivity analysis.
- CLI batch generation across all 12 registered topics (`generate-all`) and prediction evaluation (`evaluate`).
- Expanded tests for evaluation separation, invalid prediction records, counterfactual immutability and stability summaries.
- Corrected the canonical JSONL SHA-256 test newline encoding.

## Updated evidence status

| Item | Status |
|---|---|
| Twelve-topic registry and deterministic generator | IMPLEMENTED |
| Provenance and dataset validation | IMPLEMENTED |
| Batch generation CLI | IMPLEMENTED |
| Prediction evaluation and calibration metrics | IMPLEMENTED |
| Counterfactual perturbation helpers | IMPLEMENTED |
| Test suite authored/expanded | IMPLEMENTED |
| Tests executed in a supported runtime | NOT YET VERIFIED |
| Real model benchmark/training | NOT STARTED |
| Simulation integration and physical validation | NOT STARTED |


## Further extension — temporal, sensor-fusion and OOD baselines

- Added timestamp-based nearest-neighbour alignment with explicit tolerance, one-use source samples and UNKNOWN for unmatched observations.
- Added consistency checks for multiple already-calibrated scalar sensor readings.
- Added transparent numeric reference-range/z-score OOD screening.
- Added tests for matched/missing timestamps, unsorted streams, sensor-count requirements, OOD and UNKNOWN handling.
- These are offline utilities; they do not replace hardware clock synchronization, sensor calibration, ROS drivers, safety controllers or field validation.
