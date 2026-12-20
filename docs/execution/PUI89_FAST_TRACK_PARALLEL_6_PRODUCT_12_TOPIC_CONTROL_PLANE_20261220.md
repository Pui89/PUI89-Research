# PUI89 Fast-Track Parallel Control Plane — 6 Products × 12 Topics

**Status:** portfolio registry and plan generator are being implemented. Runtime execution and tests are not claimed.

## Parallel operating model

Run six product portfolios in parallel, with two canonical research topics owned by each product. Within each topic, run four shared lanes concurrently:

1. Synthetic data and deterministic automatic ground truth.
2. Model governance and classical/deep-model candidate screening.
3. Evaluation, ablation, robustness and uncertainty.
4. Novelty, file-level rights/provenance/privacy and Q1 manuscript development.

## Product ownership

| Product | Topics |
|---|---|
| Coconut Harvest AI | C01, C02 |
| PUI89 Sentinel | S01, S02 |
| AI HOME | H01, H02 |
| AI NOMAD | N01, N02 |
| PUI89 AI Global SUV | V01, V02 |
| AI Step-Through Scooter | M01, M02 |

Shared AI Core is reusable infrastructure, not product #7. The 72 product-topic infrastructure slots describe cross-product adaptation capacity, not 72 completed implementations.

## Commands

Validate the registry and generate the machine-readable parallel plan:

```bash
python research_tools/pui89_parallel_portfolio.py --output runs/pui89_parallel_portfolio_plan.json
```

Run all 12 topic generators with six local workers:

```bash
python research_tools/run_q1_local_pipeline.py --output-dir runs/pui89_12topic_local --count 1200 --seed 8901 --workers 6
```

Optionally run the classical synthetic baseline only after explicit acknowledgement:

```bash
python research_tools/run_q1_local_pipeline.py --output-dir runs/pui89_12topic_baseline --count 1200 --seed 8901 --workers 6 --authorize-synthetic-baseline
```

Six workers parallelize supported dataset generation; they are not six persistent AI agents. Use a new empty output directory for each run.

## Evidence rules

- Initial topic state is NOT_RUN; plans are PLANNED_NOT_EXECUTED.
- Ground truth may come only from simulator state, geometry, physics, sensor measurements, deterministic rules or metadata.
- No human annotation, manual correction or AI pseudo-labels; unsupported labels remain UNKNOWN.
- Synthetic metrics cannot establish real-world accuracy, safety, product readiness, novelty or Q1 publishability.
- No Actions, paid APIs, paid compute, cloud/GPU or deployment are required.
- Mark a stage complete only with actual artifacts, command output and integrity records.

Each topic proceeds independently through rights, novelty, method, experiments and zero-cost journal-route gates. Do not block one ready manuscript on unrelated topics.
