# PUI89 Hugging Face Daily Model Metadata Watch

**Date:** 20 December 2026  
**Status:** IMPLEMENTED — read-only metadata discovery; tests authored, not run.

## Purpose
Discover recently updated public model repositories relevant to PUI89's existing 12 topics. The scanner searches vision, time-series, depth/geometry and robotics terms and sorts by last modification.

## Run
```bash
python scripts/huggingface_metadata_watch.py --limit 30
```
Writes `reports/huggingface_daily_metadata_watch.json`.

## Safety boundary
- Uses Hugging Face's public model metadata API only.
- Does not download model weights, datasets or run inference/training.
- Does not authorize model use.
- Country/control, commercial rights, training-data provenance, privacy and China-controlled dependencies remain NOT VERIFIED until manual evidence review.
- Name-token exclusion is a conservative discovery filter only; it is not proof of origin.
- No scheduled GitHub Actions are included. Run manually to avoid Actions usage and unexpected automation.

## Admission into a PUI89 topic
A discovered repository may only be proposed for a topic after its exact immutable revision, publisher/control, weight/code/data licences, training-data provenance, human/pseudo-label disclosures, dependencies and CPU/free-compute feasibility are reviewed. Compare against the topic's deterministic/physics baseline. Model predictions are never ground truth. China-origin/control and non-commercial candidates remain excluded under PUI89 policy.

## Evidence
Scanner: IMPLEMENTED.  
Tests: AUTHORED / NOT YET EXECUTED.  
Metadata scan in this environment: NOT RUN.  
Weights downloaded: NO.  
Inference/training: NOT RUN.
