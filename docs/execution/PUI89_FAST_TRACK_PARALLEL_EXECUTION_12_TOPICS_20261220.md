# PUI89 Fast-Track Parallel Execution — 12 Topics

**Code status:** IMPLEMENTED IN BRANCH; tests and execution NOT YET VERIFIED.

## Parallel work

- Twelve independent process workers generate C01–M02 with deterministic topic-specific seeds.
- Each worker runs topic structural and semantic checks before returning a dataset artifact.
- The consolidated manifest is published only after all 12 workers complete.
- A dataset-wide audit rechecks SHA-256, semantic/structural consistency and scenario-group split isolation.
- With explicit authorization, twelve independent classical baseline workers evaluate each topic concurrently.

## Maximum local CPU path

```bash
python research_tools/run_q1_fasttrack_parallel.py --output-dir runs/pui89_fasttrack_parallel --count 1200 --workers 12 --seed 8901
```

Expected: 14,400 structured synthetic records. Reduce workers to fit available local CPU/RAM. Use a new output directory for every run; existing evidence is never overwritten.

## Optional synthetic classical baseline

```bash
python research_tools/run_q1_fasttrack_parallel.py --output-dir runs/pui89_fasttrack_baseline --count 1200 --workers 12 --seed 8901 --authorize-synthetic-baseline
```

This is standardized nearest-centroid classical ML, not deep-learning training. It creates no neural checkpoint. The explicit flag acknowledges fitting on SYNTHETIC_ONLY data.

## Evidence outputs

- `C01.jsonl` through `M02.jsonl`
- `manifest.json`, `audit_report.json`
- Optional `integrated_baseline_report.json`
- `parallel_execution_report.json` with stage status, runtime environment, SHA-256 and limitations

No human annotation, manual label correction or AI pseudo-labels. Synthetic PASS does not establish simulator fidelity, real-world accuracy, safety, novelty, Q1 readiness or physical product validation. No GitHub Actions, paid APIs, cloud/GPU, package installation or deployment. Tests are added separately and remain NOT YET VERIFIED until executed with retained logs.
