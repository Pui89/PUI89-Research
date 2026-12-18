# PUI89 Daily Model Discovery & Novelty Watcher v0.1

**Status: IMPLEMENTED (code/docs/tests authored); NOT YET EXECUTED or independently verified.**
**Operating mode: manual on-demand run. No scheduled job, GitHub Actions workflow, model download, or training is enabled.**

## Purpose

Reduce avoidable research duplication by discovering relevant Hugging Face model repositories, recording their revisions and metadata, and routing them into a human-reviewed novelty and rights assessment before they influence a PUI89 paper.

This is a discovery aid, not an automated novelty judge. A model repository's update date does not establish when a model was first released, whether its underlying paper is new, or whether a research contribution is novel.

## Current coverage

The default query set spans multimodal sensor fusion, sensor faults, anomaly detection, audio-visual hazards, smart homes, indoor robotics, terrain and depth perception, LiDAR, action recognition, time series, road hazards, agriculture, vehicle perception, wearables and edge AI. Run separate focused searches for each canonical research topic when conducting a paper-specific review. The canonical 11-topic registry remains the authority for topic identities.

## Run locally

Requires Python 3.9+ and network access to the public Hugging Face API. No third-party Python package is required.

```bash
python research_tools/novelty_watch.py --out artifacts/novelty-watch
```

Optional focused query:

```bash
python research_tools/novelty_watch.py --query "multimodal sensor fault detection" --query "robot terrain perception"
```

The script writes:
- timestamped JSON discovery report;
- `latest.json` for the most recent run;
- `model_first_seen.json` to distinguish first observation by this local watcher from later observations.

Keep generated snapshots local or in a separately approved evidence archive; do not commit large or user-specific run artifacts by default.

## Required review before research use

For every shortlisted model, inspect and record:
1. Model card and exact repository revision/commit.
2. Associated paper, technical report and publication date.
3. Architecture, task, inputs/outputs, training data and benchmark protocol.
4. Code and weights licences separately; commercial use, modification, redistribution and AI-training/reuse rights.
5. Provenance and PUI89 origin/control restrictions for non-media technology dependencies.
6. Claim-level collision against prior literature and patents: problem, method, assumptions, ground truth, dataset, evaluation, results and claimed contribution.
7. Reproducible baseline comparison under the same splits, metrics and compute constraints.

A newly discovered model can expose prior work that makes a proposed paper less novel. Conversely, a new model does not itself make a paper novel. If a collision is found, mark the affected claim DUPLICATE or HIGH COLLISION and revise the research question before proceeding.

## Status vocabulary

- `NEW_TO_PUI89_WATCH`: first seen by this local history; not proof of a newly released model.
- `DISCOVERED`: public model metadata found.
- `REVIEW_REQUIRED`: model card, associated paper, licence, provenance and novelty not yet cleared.
- `DISTINCT_CANDIDATE`: only after documented claim-level review; not a novelty guarantee.
- `HOLD`: insufficient rights, provenance, evidence or unresolved collision.
- `DUPLICATE` / `HIGH_COLLISION`: a material overlap is found and documented.

The watcher does not automatically assign DISTINCT_CANDIDATE, PASS, or Novelty Approved.

## Limitations

- Hugging Face model search is not a complete literature or patent database.
- Search results depend on query wording, tags, metadata quality and API ranking.
- `lastModified` may reflect a README, tag or metadata edit rather than a new model release.
- First-seen history is local to this machine/output directory; lost history resets first-seen dates.
- Model cards can be missing or incomplete.
- No model weights, datasets or third-party code are downloaded or executed.
- No continuous monitoring occurs unless an independently approved scheduler is later configured.
- This tool does not replace a systematic literature review, patent-family/claim review or legal advice.

## Current execution record

- Source code: `research_tools/novelty_watch.py`
- Tests: `tests/test_novelty_watch.py`
- Test execution: NOT YET VERIFIED.
- Live API run: NOT YET VERIFIED.
- Scheduled daily execution: NOT CONFIGURED.
- Model downloads/training: NOT PERFORMED.
