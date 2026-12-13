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

The bounded media intake script uses the `PUI89_COMMERCIAL_USE_ONLY` manifest policy. Every asset must explicitly declare commercial permission, an allow-listed exact licence identifier, origin country, rights holder, HTTPS source page and licence evidence. China-origin media is eligible for intake; media origin/capture location is not a technology-origin exclusion. Non-commercial/research-only, unknown and incomplete rights records remain rejected or held. China-origin or China-controlled models, weights, compute, hardware, sensors, robots and technology dependencies remain excluded under the separate technology-sourcing policy. A metadata pass is only a candidate gate: a human must still review the exact asset's terms and provenance before training or product use.

Run its dependency-free unit tests with:

```bash
python -m unittest discover -s scripts -p 'test_internal_media_intake.py'
```


### Download safety gate

The intake command is metadata-only and makes no network requests. Downloading is hard-disabled in this implementation: `--download-approved` exits with an error, and no manifest-supplied reviewer name, timestamp, scope, or HTTPS evidence URL can authorize retrieval. These fields are editable assertions, not authenticated approvals.

A future download capability requires a separately designed and independently verified PUI89 approval mechanism, followed by exact-file rights/provenance verification. ShareAlike, noncommercial, unknown, or ambiguous licences remain on hold. No metadata-only candidate is approved for training or product use.

Example metadata-only run:

```bash
python scripts/internal_media_intake.py --manifest datasets/sources/internal_media_manifest.json --out intake
```
