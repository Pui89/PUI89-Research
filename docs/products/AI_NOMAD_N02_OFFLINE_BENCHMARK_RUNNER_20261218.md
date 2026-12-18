# AI NOMAD N02 — Offline Benchmark Runner v1

## Purpose
Run the deterministic ten-scenario N02 synthetic fault-injection benchmark, independently validate its result, and write one machine-readable JSON report. The command is standard-library-only and performs no network access, model training, GPU work or hardware interaction.

## Run from repository root

```bash
python scripts/run_nomad_n02_benchmark.py
```

Choose an output path:

```bash
python scripts/run_nomad_n02_benchmark.py --out artifacts/n02/report.json
```

Optional parameters:

- `--duration-s` (default 1.5)
- `--time-step-s` (default 0.5)
- `--max-latency-s` (default 0.25)
- `--recovery-min-healthy-samples` (default 3)

The process returns exit code 0 only when all benchmark scenarios pass and the independent integrity validator accepts the report. It returns exit code 1 otherwise. The JSON report is written before returning the status so failures remain inspectable.

## Run focused tests

```bash
python -m unittest discover -s tests -p 'test_nomad_benchmark_runner.py'
python -m unittest discover -s tests -p 'test_nomad_benchmark_integrity.py'
python -m unittest discover -s tests -p 'test_nomad_fault_injection.py'
```

## Report contents
- Original benchmark result, including scenario/frame evidence and its SHA-256.
- Independent integrity-validation result and any errors.
- Explicit execution boundary: network, GPU, hardware, training and physical validation are all marked not used/performed.
- Combined overall result.

## Evidence boundary
A PASS is limited to deterministic software fixtures and report consistency. It is not hazard-detection accuracy, calibrated sensing, physical fault injection, cybersecurity certification or product safety evidence. Risk and detection remain UNKNOWN; synthetic output is not training-authorized. SHA-256 is not a signature or producer authentication.

## Status
Runner, tests and documentation are authored in this draft PR. Tests have NOT YET BEEN RUN. No GitHub Actions, training, deployment, merge or physical validation was triggered.
