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

The intake command is metadata-only by default and makes no network requests. Downloading requires both the explicit `--download-approved` command-line flag and a complete `pui89_human_review` record for the exact asset (`status=APPROVED`, named reviewer, timezone-aware review timestamp, HTTPS evidence URL, and scope `COMMERCIAL_ML_TRAINING_AND_PRODUCT_USE`). ShareAlike and unknown licences remain on hold. A metadata pass or a review record does not replace final file-level verification before training.

Example metadata-only run:

```bash
python scripts/internal_media_intake.py --manifest datasets/sources/internal_media_manifest.json --out intake
```

Do not add approval records or pass `--download-approved` until the Founder-authorized review is complete.


## C01 deterministic coconut appearance colourimetry

A dependency-light, CPU-only measurement baseline is available in `coconut_colorimetry.py`. It:
- fits a per-camera RGB affine correction from fixed-layout colour-card patch ROIs with traceable reference RGB values;
- converts corrected sRGB pixels to CIE L*a*b*;
- reports robust pixel-distribution summaries and the input SHA-256;
- emits one of four operational appearance bands only when calibration and all four non-overlapping Lab bands are explicitly approved; otherwise it emits `UNKNOWN`.

This utility performs no training, no manual image annotation, no pseudo-label generation and no biological-maturity or harvest-readiness inference. The calibration-fit command marks its output `PENDING_VALIDATION`; independent reference validation and approval are required before it can classify.

Fit a calibration candidate from a colour-card image and a fixed normalized patch-layout JSON:

```bash
python research_tools/coconut_colorimetry.py \
  --fit-calibration-image path/to/chart_capture.png \
  --patch-layout path/to/fixed_patch_layout.json \
  --out calibration_candidate.json
```

Measure an image (without approved calibration the stage remains UNKNOWN):

```bash
python research_tools/coconut_colorimetry.py \
  --image path/to/coconut.png \
  --calibration calibration_approved.json \
  --roi 0.20 0.20 0.80 0.80
```

The normalized ROI must be fixed by the capture fixture/protocol, not drawn manually for individual samples. Do not invent colour-chart reference values or Lab stage bands. Keep fit patches separate from independent calibration validation captures. The current C01 asset register has no approved real coconut assets; these commands must not be represented as real-data results.

Run C01 software unit tests:

```bash
python -m unittest discover -s research_tools -p 'test_coconut_colorimetry.py' -v
```

The checked local synthetic-fixture run on 14 December 2026 passed 9 tests. This is software-unit-test evidence only, not real-media validation, calibration validation or a research experiment.
