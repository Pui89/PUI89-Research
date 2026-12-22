# PUI89 Local Environment Preflight

**Status:** IMPLEMENTED IN CODE / TESTS NOT YET EXECUTED.

Run this read-only check before launching the 12-topic local pipeline:

```bash
python research_tools/check_local_execution_environment.py --output-dir runs/pui89_12topic_local --count 1200 --workers 12
```

The check reports Python/platform details, logical CPU count, requested and recommended workers, output-directory state, and available disk space. It fails closed for unsupported Python, invalid run settings, a non-empty output directory, an unwritable output parent, or less than 512 MiB free disk space. Less than 2 GiB is a warning. CPU count below the requested worker count is also a warning; use the reported recommendation if the machine is constrained.

This is a basic prerequisite check, not a benchmark or a guarantee that the machine can complete the run. It does not estimate peak RAM or dataset size. It does not create files, download datasets, generate data, run audits, fit models, or authorize training.

If the status is `READY_FOR_LOCAL_SYNTHETIC_GENERATION`, the next command is:

```bash
python research_tools/run_q1_local_pipeline.py --output-dir runs/pui89_12topic_local --count 1200 --seed 8901 --workers 12
```

Keep the evidence labels separate: preflight READY is not generation PASS; generation/audit PASS is synthetic-only and is not physical validation, novelty clearance, or Q1 readiness.
