# Stage 2 — Full-manuscript execution specification (12-topic parallel programme)

**Purpose.** Convert the twelve working drafts into auditable, results-bearing research manuscripts without inventing results or changing Founder-approved topic scope.

## Portfolio-wide scientific rules
1. Treat every topic as a separate study with its own target definition, simulator assumptions, input allowlist, deterministic label authority, UNKNOWN rule and evaluation protocol.
2. No human annotation, manual label correction or AI pseudo-labels. Ground truth must come only from deterministic rules, simulator state, geometry, physics, direct sensor measurements or metadata. A model prediction is never ground truth.
3. Keep model-visible features separate from oracle-only simulator fields. Store oracle fields in an audit channel; fail the run if any oracle field appears in the training matrix.
4. UNKNOWN is a first-class outcome. Report both conditional performance on known cases and coverage/risk over all cases. Never silently convert missing, stale, faulted or out-of-envelope evidence into a negative label.
5. Split by independent scenario seeds and held-out physical/simulation factors, not random rows alone. Fit preprocessing on training data only. Freeze the test set before model selection.
6. Report synthetic evidence as synthetic. No claim of real-world accuracy, safety, product readiness or deployment generalization follows from simulator-only results.
7. No paid APIs, cloud/GPU, metered compute, Kaggle, or unapproved GitHub Actions. Record actual runtime and resource use. If local/Colab Free execution is unavailable, mark experiments NOT RUN.

## Required manuscript structure
- Structured abstract: problem, precise target, method, evidence type, numerical findings only after verified execution, limitations.
- Introduction: practical context, narrowly stated research gap, research questions and contributions.
- Related work: directly relevant primary studies; compare task, modality, labels, data, metrics and limitations. Verify every bibliographic field and DOI.
- Problem formulation: symbols, units, assumptions, observability and decision boundary.
- Data and methods: generator version, parameter ranges, deterministic GT, UNKNOWN policy, leakage controls, split hashes, baselines, models, metrics and compute environment.
- Results: dataset audit, primary comparison, per-condition results, ablations, robustness, calibration/abstention, uncertainty intervals.
- Discussion: compare with prior work; explain negative results and failure modes; distinguish rule recovery from external validity.
- Limitations, reproducibility, data rights/ethics, conclusion and complete references.

## Statistical analysis plan
Use independent generator seeds as the unit of replication. Report per-seed metrics and aggregate mean, standard deviation and 95% confidence interval; use paired bootstrap over seeds or scenario groups for model comparisons. For classification, report macro-F1, balanced accuracy, per-class precision/recall, confusion matrix and calibration. For regression, report MAE/RMSE and error quantiles. For detection, report AUROC/AUPRC, false-alarm rate and detection delay. For abstention, report coverage-risk curves and UNKNOWN rate. Do not treat millions of correlated time steps as independent samples. Correct for multiple comparisons when making multiple confirmatory claims; label exploratory analyses as exploratory.

## Required release artifacts
For each paper preserve: immutable raw synthetic data; SHA-256 manifest; generator commit and command; seed list; schema; label-rule audit; oracle-leakage report; split manifest; environment/dependency versions; training configuration; model/checkpoint hash if training occurs; prediction file; metric script; logs; figures/tables generated from machine-readable outputs. Independent reproduction must regenerate every reported table and figure from frozen artifacts.

## Result-table templates (populate only after execution)
1. Dataset: samples by split/class/UNKNOWN, parameter ranges, seeds, integrity checks.
2. Main comparison: baseline/model, primary metric, 95% CI, coverage, runtime.
3. Robustness: factor/fault condition, metric, degradation relative to nominal, UNKNOWN rate.
4. Ablation: removed component, metric delta, confidence interval.
5. Reproducibility: artifact, hash, independent reproduction status.

## Stop conditions
Stop and report HOLD if canonical scope is unresolved; label provenance fails; oracle leakage is detected; rights/privacy admission fails; test leakage is detected; compute exceeds the approved zero-cost boundary; or a required signal is not represented by the generator. Do not paper over a failed gate by changing the target after seeing results.
