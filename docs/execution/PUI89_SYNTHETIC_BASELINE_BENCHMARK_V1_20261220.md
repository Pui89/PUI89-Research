# PUI89 Synthetic Baseline Training and Benchmark Runner

This runner fits a standardized nearest-centroid classifier using only the train split and evaluates on the held-out test split for one explicitly defined classification target per topic. It uses Python standard library only.

Run after generating the synthetic dataset:

```bash
python research_tools/parallel_synthetic_engine.py generate --scenarios 100 --variants 3
python research_tools/parallel_synthetic_engine.py audit
python research_tools/synthetic_centroid_baseline.py
```

The report contains per-topic accuracy, macro-F1, class support, feature count, and runtime. C02's baseline target is visibility-state classification only; it is not a 3D reconstruction benchmark. This is a transparent classical ML baseline and a pipeline smoke benchmark, not a deep-learning result. Scores are measured against synthetic generator labels and cannot support real-world accuracy, safety, physical validation, or novelty claims.
