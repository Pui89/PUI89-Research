# PUI89 Canonical 12 Research Topics — Synthetic Data Generator v1

**Status: IMPLEMENTED in source; execution and tests NOT YET VERIFIED.**

The generator creates independent synthetic records for the canonical research topics C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01 and M02, using the exact topic identities and research questions defined in the [PUI89 Twelve-Topic Q1 Research Portfolio & Academic Collaboration Framework](PUI89_12_TOPIC_Q1_RESEARCH_AND_COLLABORATION_FRAMEWORK_2026-12-05.md). It uses only the Python standard library and PUI89-authored analytic scenario rules. No third-party datasets, real personal data, human annotations or AI pseudo-labels are used.

## Design

- Topic-specific latent scenario state is generated with a local seeded RNG.
- Sensor-like observations are created from declared analytic relationships and configurable noise.
- Labels are assigned by deterministic rules from latent state.
- Latent states are not serialized in model-facing records.
- Records are grouped in 20-sample scenario blocks for group-disjoint splitting.
- Each topic receives JSONL records and a manifest with label counts, seed, group count and SHA-256.

## Run

```bash
python research_tools/generate_synthetic_12topic_v1.py --n 1000 --seed 89 --workers 12
python -m unittest discover -s research_tools -p 'test_generate_synthetic_12topic_v1.py' -v
```

## Limitations and Q1 gates

This is an analytical synthetic proxy, not a calibrated sensor simulator. Noise distributions are illustrative. Several targets are directly computable from underlying physical variables, as intended for controlled synthetic experiments; this does not establish that a real sensor suite can observe those variables with the assumed noise. The code does not establish zero statistical leakage, novelty, physical validity, product performance or Q1 readiness.

Before scientific claims, each topic still requires feature-target dependency audits, negative controls, group-disjoint and parameter-regime evaluation, sensitivity/ablation/OOD analysis, uncertainty and failure reporting, and a defensible topic-specific forward/measurement model. A physical-validation claim cannot be made from these synthetic records.
