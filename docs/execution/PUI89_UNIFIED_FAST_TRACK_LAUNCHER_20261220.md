# Unified PUI89 Fast-Track Launcher — 6 Products × 12 Topics

The launcher now combines three stages:

1. **72-workstream plan:** six products × twelve canonical topics, with 12 PRIMARY owner-topic packets and 60 ADAPTATION_REVIEW_REQUIRED packets.
2. **72-workstream evidence-readiness screen:** up to 72 bounded screening threads check whether each PRIMARY packet has declarations and references for rights, provenance, privacy, dataset hash and automatic-GT approval. A complete manifest remains subject to independent verification; it never authorizes training or downloading.
3. **12 independent synthetic topic pipelines:** up to 12 local CPU processes generate and audit the twelve topic datasets.

The 72-worker setting is a scheduling ceiling for screening. It does not create 72 persistent agents or 72 separate model-training jobs.

## Full run

Use a new empty output directory:

```bash
python research_tools/run_pui89_fast_track.py --output-dir runs/pui89_fast_track_full --count 1200 --seed 8901 --workstream-workers 72 --topic-workers 12
```

Expected synthetic record count: 14,400. This is an expected count, not a result until the command completes and its audit report confirms it.

Outputs include:
- `workstream_plan.json`
- `evidence_readiness_report.json`
- `topic_pipeline_command.json`
- `unified_execution_summary.json`

An optional evidence manifest can be supplied with `--evidence-manifest PATH`. Without one, PRIMARY packets remain blocked for missing evidence and cross-product packets remain adaptation-review required. The readiness screen does not block deterministic synthetic generation; it prevents manifest declarations from being mistaken for real-data rights or training authorization.

## Plan and screen only

```bash
python research_tools/run_pui89_fast_track.py --output-dir runs/pui89_plan_only --plan-only --workstream-workers 72
```

This writes the plan and readiness report but does not generate datasets or fit a baseline.

## Optional classical baseline

Classical synthetic fitting requires explicit acknowledgement:

```bash
python research_tools/run_pui89_fast_track.py --output-dir runs/pui89_fast_track_baseline --count 1200 --seed 8901 --workstream-workers 72 --topic-workers 12 --authorize-synthetic-baseline
```

The baseline is a standardized nearest-centroid classical model, not deep-learning training. It measures agreement with synthetic generator labels only.

## Guardrails

- No human annotation, manual label correction or AI pseudo-labels.
- UNKNOWN ground truth stays UNKNOWN.
- Rights, provenance, privacy and file-hash gates remain mandatory for real media and pretrained models.
- Manifest references are declarations only; independent file-level review is still required.
- No GitHub Actions, paid APIs, cloud/GPU, deployment or real-data download is invoked.
- Synthetic-only results are not physical validation, product safety evidence, novelty clearance or Q1 acceptance evidence.
- The launcher fails if its output directory already contains files, preserving prior evidence.
