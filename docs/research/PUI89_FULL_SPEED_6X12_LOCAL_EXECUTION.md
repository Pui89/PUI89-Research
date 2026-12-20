# PUI89 Full-Speed 6×12 Local Execution

The full-speed launcher validates the repository's canonical portfolio and then runs the
existing synthetic generation + audit pipeline for all 12 topics concurrently using
12 local CPU worker processes.

## Run

From the repository root:

    python research_tools/run_pui89_fast_track_6x12.py

Defaults: 1,200 synthetic records per topic (14,400 total), 12 parallel workers,
seed 8901, 30-minute stage timeout, and a fresh output folder under
`runs/pui89_fast_track_6x12`.

Plan without executing:

    python research_tools/run_pui89_fast_track_6x12.py --plan-only

Change workload size while retaining all 12 workers:

    python research_tools/run_pui89_fast_track_6x12.py --count 5000 --output-dir runs/pui89_fast_track_6x12_5000

The optional classical baseline is deliberately not enabled by default. To authorize
that synthetic-only baseline explicitly:

    python research_tools/run_pui89_fast_track_6x12.py --authorize-synthetic-baseline

## What this runs

- Validates six products, twelve topic IDs, and all 72 product-topic registry pairs.
- Confirms topic-to-product mapping against the generator's canonical topic map.
- Starts all 12 topic generators concurrently.
- Generates deterministic structured synthetic records and automatic ground truth.
- Audits schema/semantics, artifact hashes, split completeness and scenario-group leakage.
- Writes a launch manifest and the existing pipeline execution report.

## Boundaries

This is a local CPU synthetic-data pipeline, not 72 independent model trainings. The 72
pairs are the product-topic coverage matrix; there are 12 distinct research topics and
12 independent topic generators. The cross-product pairings remain adaptation-review
workstreams, not permission to duplicate topic science across unrelated products.

No real dataset is downloaded. No commercial-use or AI-training rights are inferred.
No human annotation, manual label correction or AI pseudo-labels are used. No deep-learning
training, real-world performance claim, physical validation, safety certification or Q1
readiness is implied. Tests are authored but must be executed locally before PASS is claimed.
