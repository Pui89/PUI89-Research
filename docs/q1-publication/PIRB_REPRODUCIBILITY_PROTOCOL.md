# PIRB Reproducibility and Independent Validation
**Version 0.1 | Proposed**

## Run record
Preserve PIRB version; topic/product; source commit and working-tree state; generator/simulator/validator/runtime versions; seeds and scenario IDs; data/model/config/output SHA-256 hashes; provenance, licence, commercial-use and AI-training rights, privacy and origin/control review; split manifest and leakage audit; hardware/OS/dependencies/resource limits; exact command/configuration; logs, exit code and run status; raw predictions, metrics, calibration files and failure references.

## Re-run requirements
Use versioned inputs, configuration and seeds where deterministic execution is supported. Record expected nondeterminism and numerical tolerances. Never overwrite original artifacts; each rerun receives a new run ID.

## Independent validation
A reviewer other than the sole method author verifies hashes, rights/provenance/privacy, split integrity, GT independence, metric formulas, locked-test procedure, no test-set tuning, failure/abstention/uncertainty reporting, selected-run reproducibility and conclusions limited to tested ODD/evidence type.

## Acceptance record
Record reviewer role, date, commit/run IDs, checks, discrepancies, unresolved issues and decision. PASS requires all mandatory criteria. Otherwise use CONDITIONAL / HOLD or REJECT with reasons.

## Resource policy
Support local/offline and free tooling where feasible. No paid API/cloud/GPU dependency is required. Do not use GitHub Actions for benchmark execution and do not use Kaggle. Inability to run is NOT TESTED, not a successful result.

## Publication package
Where rights permit, archive protocol, generator code, configs, split manifests, hashes, metrics, calibration plots, failure cases and environment instructions. Do not redistribute third-party assets without explicit redistribution rights. Synthetic artifacts also require privacy/licence checks.
