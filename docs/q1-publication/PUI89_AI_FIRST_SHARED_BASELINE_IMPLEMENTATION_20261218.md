# AI-First Shared Baseline Runner — Implementation Note

**Status:** IMPLEMENTED IN SOURCE / TESTS AUTHORED / EXECUTION NOT YET VERIFIED  
**Date:** 18 December 2026  
**Design:** AI-FIRST, ENGINEERING-SECOND

## What is implemented

`src/pui89_core/ai_first.py` provides a dependency-free, reusable classical AI experiment runner:
- canonical active topic allowlist (11 IDs; retired N02 rejected);
- scalar classification-target extraction by topic adapter;
- recursive numeric feature extraction from sensor/geometry inputs;
- exclusion of simulator hidden-state, target, label and ground-truth feature names;
- deterministic group split by sequence/episode to reduce temporal leakage;
- train-only standardization;
- standardized nearest-centroid classifier;
- majority-class baseline;
- heuristic distance-based UNKNOWN abstention;
- accuracy, macro-F1, coverage and abstention reporting;
- predictions remain separate from ground truth;
- JSON report output and CLI.

The implementation is deliberately standard-library-only. It does not download data, call external APIs, start cloud compute, train neural networks or authorize model training on real datasets.

## Run locally

From the repository root:

```bash
PYTHONPATH=src python -m pui89_core.ai_first --topic C01 --input path/to/approved_topic.jsonl --out artifacts/ai_first/C01_report.json
python -m unittest discover -s tests -p 'test_ai_first_baseline.py' -v
```

Use only a topic dataset whose file-level rights, privacy, provenance, origin/control and automatic-GT review has passed. The runner's `training_authorized: false` field is intentional: it is an experiment utility and does not override the independent data/model admission gate.

## Topic coverage and current blockers

The runner recognizes all 11 canonical IDs. Seven have explicitly provisional scalar-classification adapters (C01, C02, S01, H02, N01, V01, M02); four are deliberately blocked until their canonical task outputs are implemented (S02 source attribution, H01 occupancy, V02 asynchronous risk, M01 continuous depth regression). A provisional adapter is not a complete topic implementation. The existing `src/pui89_core/topics.py` and `topic_generators.py` on main still describe a stale 12-topic taxonomy and old topic semantics, including the retired N02 and outdated N01/M01 scopes. They must not be treated as the current canonical source.

Before running experiments:
- reconcile legacy generators against `PUI89_CANONICAL_11_TOPIC_REGISTRY_20261218.md`;
- implement and independently verify topic-correct automatic GT for each topic;
- block datasets whose GT does not represent the canonical target;
- create task-specific regression/temporal/vision models where scalar classification is insufficient.

Known target gaps that this classifier does not solve:
- C02: 3D coordinate/range regression and geometric reconstruction;
- S02: source separation between terrain excitation and robot/system anomalies;
- H01: occupancy estimation (privacy action is not occupancy);
- N01: temporal event boundaries and physically grounded impact exposure;
- V02: asynchronous temporal risk estimation (evidence sufficiency alone is not risk);
- M01: continuous rider-view water-depth estimation.

The remaining classification adapters are only first-stage proxies, not full topic implementations. No proxy result may be reported as the canonical research result.

## Evidence and limitations

- Source files and tests are committed in this branch.
- Tests have NOT been executed in this environment; no PASS is claimed.
- No datasets were generated or admitted by this change.
- No model was trained on real data; no neural model was trained.
- No novelty clearance, Q1 readiness, physical validation, safety certification or product validation is claimed.
- The abstention threshold is a heuristic from training distances, not calibrated uncertainty. It must be calibrated on an independent validation set before scientific claims.
- Nearest-centroid is a transparent baseline only; compare against task-appropriate deterministic and classical ML baselines.

## Engineering policy

Do not impose 6-DoF on all topics. Add geometry, dynamics, contact mechanics, multibody or sensor simulation only when the AI task and measured failure analysis require that fidelity. The engineering model supports AI ground truth and controlled evaluation; AI remains the research centre.
