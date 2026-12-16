# PUI89 Physical Intelligence Reliability Benchmark (PIRB)
**Master Specification | v0.1 | Proposed**

## Purpose and scope
PIRB is the shared reliability-evaluation framework for six PUI89 products and twelve research topics. It is Shared AI Core evaluation infrastructure, not a seventh product or thirteenth topic.

**Status:** DOCUMENTED / PROPOSED; dependency-free metrics engine IMPLEMENTED (initial scope). Deterministic analytical fixture generator for all 12 topics IMPLEMENTED; physically faithful scenario/simulator harness, execution evidence and independent validation are NOT YET VERIFIED. Unit tests have been authored but were not executed in this environment. No PASS may be declared without executed tests and traceable evidence.

## Seven reliability dimensions
| Dimension | Metric families |
|---|---|
| P1 Perception accuracy | Accuracy, precision, recall, F1, IoU, MAE/RMSE as appropriate |
| P2 Physical consistency | Physics constraint violation rate/magnitude; geometric or kinematic error |
| P3 Counterfactual consistency | Counterfactual error; sensitivity; physically justified monotonicity violations |
| P4 Uncertainty calibration | ECE, Brier score, calibration error; regression interval coverage |
| P5 Fault tolerance | Fault detection rate/recall; performance degradation; detection delay |
| P6 Generalization | Cross-domain performance; OOD detection |
| P7 Recovery and abstention | Abstention quality, risk–coverage, unsafe decision rate, recovery success in simulation |

All seven dimensions must be considered for every topic. Mark NOT APPLICABLE only with a technical rationale. Missing evidence is NOT TESTED, never PASS.

## Governing rules
- Ground truth is independent of model predictions.
- Allowed automatic GT: simulator states, synthetic geometry, physics, direct sensor measurements, deterministic rules and provenance-linked metadata.
- No human annotation and no pseudo-labels.
- Unobservable or unsupported targets are UNKNOWN; do not force labels.
- Keep synthetic GT and physical measurements in separate evidence strata.
- Pre-register scenarios, metrics, splits, thresholds and exclusions before locked-test evaluation.
- Report failures, abstentions, coverage, uncertainty and subgroup results.
- Simulation does not establish field safety, certification or product readiness.

## Lifecycle
Define ODD and target → freeze ontology/units/frames/UNKNOWN rules → rights and provenance review → freeze generator/seeds/splits → validate GT independently → run physics/classical baselines → run nominal/counterfactual/fault tests → calibrate on validation only → evaluate locked test → report all dimensions → independent review.

## Evidence states
PROPOSED → DISCOVERED → SCREENED → APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED.
DOCUMENTED means a specification exists; IMPLEMENTED means versioned code exists; TESTED means a named run and logs exist; VALIDATED means independent review confirms criteria. Otherwise use NOT YET VERIFIED.

Decision states: PASS only when all pre-registered mandatory criteria pass; CONDITIONAL / HOLD for incomplete or unresolved evidence; REJECT for critical failure or unsuitable scope. No run = NOT TESTED.

## Scoring
No universal weighted score or cross-topic thresholds are prescribed. Pre-register metric direction, unit, denominator, aggregation, acceptance threshold, confidence interval and subgroup breakdown per topic. Report P1–P7 separately. Optional composites must publish normalization, weights, missing-dimension handling and sensitivity analysis; they cannot hide a critical failure.

## Required companion documents
- PIRB_7_DIMENSION_PROTOCOL.md
- PIRB_12_TOPIC_MAPPING.md
- PIRB_6_PRODUCT_PROFILES.md
- PIRB_METRICS_AND_SCORING.md
- PIRB_SYNTHETIC_TEST_SCENARIOS.md
- PIRB_FAILURE_AND_ABSTENTION.md
- PIRB_REPRODUCIBILITY_PROTOCOL.md

## Limitations
Scores apply only to the declared task, data distribution, simulator assumptions and ODD. Synthetic performance is not real-world validation. Physical testing requires separate risk assessment and product-specific approval.


## Initial software implementation (v0.1.0)
A dependency-free Python metrics calculator is available at `src/pui89_core/pirb.py`. It computes available classification metrics, IoU for supplied binary masks, numeric MAE, coordinate-vector Euclidean error (mean/median/max), physical constraint violation summaries, counterfactual error/sensitivity/monotonicity, ECE/Brier where probabilities are supplied, injected-fault detection, false alarms, performance degradation and measured fault-detection delay, per-domain accuracy, OOD AUROC, abstention/coverage, confidence-ranked risk–coverage curve/AURC, unsafe-decision rate and simulated recovery success.

Run locally from the repository root:
```bash
python -m pui89_core.pirb examples/pirb/c01_demo.json --output reports/pirb/c01_demo_report.json
python -m unittest discover -s tests -p 'test_pirb*.py'
```
The example and outputs from `pui89_core.pirb_scenarios` are software fixtures, not scientific evidence. The generator is deterministic and synthetic-only; its prediction field is a toy baseline, not a trained AI model. The engine always emits `METRICS_COMPUTED_NOT_VALIDATED` and `pass_declared=false`. It does not run a physics simulator, train models, establish topic thresholds, provide depth-specific metrics or production-grade confidence intervals, or certify physical safety. The analytical generator does not establish physical validity. Unit tests are authored but remain NOT YET VERIFIED because they have not been executed in an accessible runtime.
