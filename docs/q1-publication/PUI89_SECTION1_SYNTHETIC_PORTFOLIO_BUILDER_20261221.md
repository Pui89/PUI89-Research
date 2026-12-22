# Section 1 — All-Topic Synthetic Portfolio Builder

**Status:** IMPLEMENTED ON FEATURE BRANCH; runtime tests NOT YET VERIFIED.  
**Scope:** 12 isolated topic datasets / 6 products / zero-cost local execution.

## What it does

`src/pui89_core/section1_portfolio.py` provides one reproducible command to:

1. Validate the machine-readable 12-topic protocol registry.
2. Generate topic-specific synthetic records independently for C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01 and M02.
3. Run structural record validation and semantic label-policy validation.
4. Preserve UNKNOWN ground truth as null.
5. Freeze train/validation/test partitions by complete independent scene group.
6. Write one JSONL dataset and a SHA-256 manifest per topic, plus a portfolio-level manifest.
7. Keep model training, tuning, novelty clearance and physical validation explicitly false.

## Run locally

```bash
python -m pui89_core.section1_portfolio --output-dir artifacts/section1_portfolio --records-per-topic 300 --seed 89
```

The command is local/offline and requires no paid API, cloud GPU, external service, GitHub Actions or Kaggle. The output contains synthetic records and metadata; it does not download third-party data.

## Output layout

```text
artifacts/section1_portfolio/
  portfolio_manifest.json
  C01/
    synthetic_records.jsonl
    manifest.json
  C02/ ... M02/
    synthetic_records.jsonl
    manifest.json
```

## Scientific and evidence limits

- Each source record remains an independent scene. This builder does not fabricate temporal continuity or trajectory labels.
- Split integrity is at scene-group level; class balance, representativeness and external validity are not established.
- Synthetic ground truth is valid only relative to each declared generator rule; it is not physical-world ground truth.
- The builder does not train or evaluate a model, select hyperparameters, or prove novelty.
- External dataset/model rights, provenance and privacy gates remain mandatory before any external data or weights are used.
- A successful build means dataset generation and automated audits passed, not Q1 readiness or physical product validation.

## Regression coverage

Tests cover 12-topic/6-product coverage, structural and semantic audit status, frozen split integrity, fail-closed parameter validation, non-authorization of training and same-seed reproducibility.
