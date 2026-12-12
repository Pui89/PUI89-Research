# PUI89 Shared AI Core — Portfolio orchestration and execution gates

## Scope
This layer coordinates all six products and twelve shared research topics (72 workstreams). Each workstream receives a task-specific pipeline family and evaluation contract. It is a planning/preflight layer, not a claim that all neural models or product systems are trained.

## Execution order
1. Global intake: public/open datasets, universities/research institutions, manufacturers/operators, PUI89 field capture, opt-in contributors, open benchmarks, and licensed catalogues.
2. Source screening: commercial AI-training/adaptation rights, exact file scope, privacy/consent, provenance, data integrity, non-China technology origin/control/processing, and zero-cost access.
3. Quarantine: only where copying/retention is explicitly permitted; SHA-256 each exact file; never commit raw media to Git.
4. Annotation and splits: product-specific schemas, reviewer QA, sequence/group leakage controls, train/validation/test separation.
5. D7: Founder approval is run-specific and workstream-scoped. D2-D6 PASS does not itself authorize training.
6. Training: CPU/offline first; pin model code and weights separately; record revision, hashes, dependency inventory, hardware, seed, configuration and checkpoint.
7. Evaluation: use untouched TEST/EXTERNAL_TEST splits; report task-specific metrics and confidence intervals where supported; maintain per-domain/adverse-condition slices.
8. Release: separate model card, safety/privacy review, product integration test, and publication/commercial release approval.

## Shared topic contracts
| Topic | Family | Minimum evaluation contract |
|---|---|---|
| P01 | Detection | precision, recall, F1, mAP50 |
| P02 | Segmentation | mean IoU, Dice, boundary F1 |
| P03 | Metric 3D | MAE/RMSE in metres, absolute relative error |
| P04 | Localization | translation error, rotation error, success rate |
| P05 | Temporal tracking | IDF1, HOTA, ID switches |
| P06 | Sensor fusion | fusion F1, timestamp skew, calibration error |
| P07 | Uncertainty/OOD | ECE, OOD AUROC, selective risk |
| P08 | Robustness | worst-group score, corruption drop, failure rate |
| P09 | Physical interaction | action F1, contact precision, unsafe-action rate |
| P10 | Safety/privacy | policy violation, privacy leak, safe abstention rates |
| P11 | Data integrity | provenance completeness, duplicate/split leakage |
| P12 | System outcomes | task success, latency, failure-to-recover rate |

These are evaluation targets, not measured results. The generic scalar evaluator in `portfolio_orchestrator.py` is only a smoke utility and must not be substituted for specialist detection/segmentation/tracking/3D/fusion benchmarks.

## Current execution status
The orchestrator defaults to BLOCKED unless it finds all of:
- A workstream-linked asset with exact SHA-256 and D2-D6 evidence.
- An explicit D7 approval record naming that workstream, approver, approval ID and UTC timestamp.
- A registered adapter, implemented trainer, and approved model candidate.

It does not download files or weights, invoke network access, train models, or run benchmarks. No China-origin/controlled technology, paid services/APIs/cloud GPU, Kaggle, or unapproved GitHub Actions are introduced. China-origin media can be screened as data if its exact commercial rights, privacy, provenance and gates pass; this exception does not permit China-origin technology dependencies.

## Run
```bash
python -m tools.shared_ai_core.portfolio_orchestrator --out reports/shared_ai_core/PUI89_PORTFOLIO_EXECUTION_PLAN.json
python -m unittest tools.shared_ai_core.test_portfolio_orchestrator -v
```

The plan output is expected to show 72 workstreams and zero trainable workstreams until evidence and D7 approvals exist. Tests are authored but must be executed in a permitted local/cloud development runtime before being marked PASS.
