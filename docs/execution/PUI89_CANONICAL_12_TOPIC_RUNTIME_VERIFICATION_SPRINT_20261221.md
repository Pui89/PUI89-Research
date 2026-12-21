# PUI89 Canonical 12 Research Topics — Runtime Verification Sprint (21 December 2026)

**Implementation status:** test coverage expanded on the execution branch.
**Runtime status:** NOT YET VERIFIED. No test result or generated dataset is claimed by this document.

## Scope

This sprint builds on the existing canonical 12-topic synthetic-only generator v1. It does not replace the generator or alter the canonical research topics, synthetic-only policy, or automatic-ground-truth policy.

The expanded unit suite checks:
- all 12 topics produce records with finite numeric features;
- model-facing records do not serialize latent scenario state;
- parallel generation writes all 12 JSONL datasets and per-topic manifests;
- the portfolio manifest reports the expected topic and record totals;
- per-topic manifests agree with the written records, group count and canonical-row SHA-256;
- generated records retain the PUI89 synthetic-origin marker.

## Zero-cost local verification

Run from the repository root using Python 3 standard library only:

```bash
python -m unittest research_tools.test_generate_synthetic_12topic_v1 -v
python research_tools/generate_synthetic_12topic_v1.py --n 1000 --seed 89 --workers 12 --out build/synthetic/12-topic
```

Then independently inspect the artifacts:

```bash
python -m unittest discover -s research_tools -p 'test_generate_synthetic_12topic_v1.py' -v
```

Expected generator output at `build/synthetic/12-topic/`:
- 12 topic JSONL files;
- 12 topic manifest JSON files;
- one portfolio manifest JSON file;
- 12,000 records total for the default `--n 1000` run.

These are expected outputs, not evidence that the commands have been run.

## Scientific gates not covered by unit tests

A passing generator test is not a scientific benchmark. Before model training or Q1 claims, each topic still needs:
1. a topic-specific feature-to-target dependency audit and shortcut/negative controls;
2. group-disjoint train/validation/test partitions and an explicit zero-overlap report;
3. held-out parameter-regime and out-of-distribution tests;
4. sensitivity, ablation, uncertainty, calibration where applicable, and failure analysis;
5. baseline comparison and statistical uncertainty;
6. review of whether each analytic proxy represents a defensible measurement/forward model;
7. independent reproduction of the benchmark package.

No model weights are approved by this sprint. Model training, independent benchmark, physical validation and novelty clearance remain NOT YET VERIFIED.
