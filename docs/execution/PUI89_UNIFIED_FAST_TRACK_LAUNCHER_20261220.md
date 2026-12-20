# Unified PUI89 Fast-Track Launcher — 6 Products × 12 Topics

This launcher combines two distinct levels of parallel work:

- **72 product-topic workstream plan:** 6 products × 12 topics. It records 12 PRIMARY owner-topic packets and 60 ADAPTATION_REVIEW_REQUIRED packets. The 72-worker option is a scheduling ceiling for screening callbacks; it does not instantiate 72 persistent agents.
- **12 independent topic datasets:** the local CPU generator can run all 12 topic jobs concurrently with up to 12 process workers.

## Full run

Use a new empty output directory:

```bash
python research_tools/run_pui89_fast_track.py --output-dir runs/pui89_fast_track_full --count 1200 --seed 8901 --workstream-workers 72 --topic-workers 12
```

Expected synthetic record count: 14,400. This is an expected count, not a result until the command completes and its report confirms it.

## Plan only

```bash
python research_tools/run_pui89_fast_track.py --output-dir runs/pui89_plan_only --plan-only --workstream-workers 72
```

## Optional classical baseline

Classical synthetic fitting requires explicit acknowledgement:

```bash
python research_tools/run_pui89_fast_track.py --output-dir runs/pui89_fast_track_baseline --count 1200 --seed 8901 --workstream-workers 72 --topic-workers 12 --authorize-synthetic-baseline
```

The baseline is a standardized nearest-centroid classical model, not deep-learning training. It measures agreement with synthetic generator labels only.

## Guardrails

- No human annotation, manual label correction or AI pseudo-labels.
- UNKNOWN ground truth stays UNKNOWN.
- Dataset rights/provenance/privacy gates remain mandatory for real media and pretrained models.
- No GitHub Actions, paid APIs, cloud/GPU or deployment are invoked by this local launcher.
- Synthetic-only results are not physical validation, product safety evidence, novelty clearance or Q1 acceptance evidence.
- The launcher fails if its output directory already contains files, preserving prior evidence.
