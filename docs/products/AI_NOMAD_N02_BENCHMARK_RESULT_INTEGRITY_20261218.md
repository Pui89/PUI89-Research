# AI NOMAD N02 — Benchmark Result Integrity Validator v1

## Purpose
Provide a validator independent of the benchmark scenario runner. It checks report structure, the fixed ten-scenario V1 matrix, unique scenario IDs, case status/check consistency, summary counts, monotonic frame timestamps, SHA-256 consistency, the synthetic-only ground-truth policy and the UNKNOWN safety boundary.

## Run
From the repository root:

```bash
python -m unittest discover -s tests -p 'test_nomad_benchmark_integrity.py'
```

Example:

```python
from pui89_core.nomad_fault_injection import run_n02_fault_injection_benchmark
from pui89_core.nomad_benchmark_integrity import validate_n02_fault_injection_benchmark

report = run_n02_fault_injection_benchmark()
validation = validate_n02_fault_injection_benchmark(report)
print(validation)
```

## Validation rules
- Require the V1 benchmark ID and exactly the ten declared scenario IDs, without duplicates.
- Require every case to contain boolean checks and a PASS/FAIL status consistent with those checks.
- Reconcile scenario, pass and fail counts with the overall status.
- Verify per-scenario SHA-256 formatting and the benchmark SHA-256 over canonical JSON.
- Require non-empty, monotonic frame evidence.
- Require scene risk and detection/risk policy to remain UNKNOWN.
- Require no human annotation, manual label correction, pseudo-labels, AI predictions as ground truth or training authorization.

## Security and evidence limits
SHA-256 detects accidental or unsophisticated payload changes when the expected digest is trusted. It is not a digital signature, does not authenticate who produced a report, and does not prevent an actor from changing the report and recomputing its digest. No signing key, trusted timestamp or external immutable evidence store is implemented.

A validator PASS means only that the report passes these structural and consistency checks. It does not prove scenario realism, sensor calibration, hazard-detection performance, physical fault behavior, cybersecurity, or product safety. Synthetic results remain separate from physical measurements and are not training-authorized.

## Status
Implementation and tests are authored in this draft PR. Tests have NOT YET BEEN RUN. No GitHub Actions, training, deployment, merge or physical validation was triggered.
