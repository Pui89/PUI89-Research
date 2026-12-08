# Lightweight Q1 Research Utilities

These tools are intentionally dependency-free and CPU-friendly.

## Dataset leakage audit

Prepare a CSV manifest with required columns `sample_id,split` and optional columns `sha256,group_id,source_id`.

Example:

```csv
sample_id,split,sha256,group_id,source_id
img-001,train,abc123,orchard-a/tree-01,session-01
img-002,train,def456,orchard-a/tree-01,session-01
img-003,test,987xyz,orchard-b/tree-02,session-09
```

Run:

```bash
python research_tools/leakage_audit.py data_manifest.csv --output leakage_report.json
```

Exit codes: 0 = passed, 1 = leakage or manifest errors, 2 = fatal input/schema error.

The audit checks duplicate sample IDs and whether identical hashes, groups or source IDs cross dataset splits. It cannot prove that a dataset is leakage-free: choose grouping keys that reflect the true independent sampling unit (e.g. orchard/tree/capture session, site/time, building/layout, route/vehicle/rider). It does not inspect image pixels or infer hidden near-duplicates.

## Tests

```bash
python -m unittest discover -s research_tools -p 'test_*.py'
```

No third-party package is required.


## Media intake hard gate

The bounded media intake script uses the `PUI89_COMMERCIAL_USE_ONLY` manifest policy. Every asset must explicitly declare commercial permission, an allow-listed exact licence identifier, origin country, `china_origin: false`, `china_controlled: false`, rights holder, HTTPS source page and licence evidence. Non-commercial/research-only, unknown, incomplete and China-origin/China-controlled records are rejected. A metadata pass is only a candidate gate: a human must still review the exact asset's terms and provenance before training or product use.

Run its dependency-free unit tests with:

```bash
python -m unittest discover -s scripts -p 'test_internal_media_intake.py'
```
