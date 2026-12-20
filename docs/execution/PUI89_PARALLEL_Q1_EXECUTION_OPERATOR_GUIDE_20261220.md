# PUI89 Parallel Q1 Execution — Operator Guide

## Objective
Advance the 12 canonical topics concurrently without allowing one topic's novelty, data or hardware blockers to stall the others. The system is zero-cost-first and evidence-led. It is a workflow scaffold, not an autonomous cloud agent.

## Start locally
From the repository root:

```bash
python scripts/pui89_execution.py plan
python scripts/pui89_execution.py new-run C01
python scripts/pui89_execution.py new-run C02
```

Repeat `new-run` for each topic as work actually starts. A created run file is explicitly `NOT_RUN`; it is not evidence of an experiment.

## Rights gates
Copy the appropriate template under `research/manifests/`, fill every field using primary source evidence, and independently verify the exact file/checkpoint hash.

```bash
python scripts/pui89_execution.py validate-model research/manifests/model_TEMPLATE.json
python scripts/pui89_execution.py validate-dataset research/manifests/dataset_TEMPLATE.json
```

A HOLD is expected until all required fields and evidence exist. A local PASS only means the manifest fields satisfy this mechanical gate; it is not legal advice and does not independently establish that a licence grants the stated rights. Never set a field to true merely to pass the tool.

**Model restriction:** model checkpoints from China-origin or China-controlled developers/entities are excluded under PUI89 policy. This restriction also applies to hardware, sensors, compute, cloud/infrastructure and platform dependencies; those are not approved by this model manifest tool.

**Dataset policy:** datasets from any country, including China, may be considered if each file's provenance, commercial-use and AI-training rights, privacy and hash checks pass. Do not infer rights from dataset registration or hosting availability.

## Four concurrent lanes
1. **Model governance:** identify exact model/checkpoint revisions and verify origin, control, dependencies, licences and rights before any download.
2. **Synthetic ground truth:** implement deterministic generators and labels from simulator state, geometry, physics, sensor measurements or metadata. No human annotation, manual label correction or AI pseudo-labels.
3. **Baselines and benchmarks:** first establish deterministic/classical/physics baselines; then learned models only after model/data gates pass. Pre-register splits, seeds, metrics, ablations and uncertainty handling.
4. **Paper pipeline:** maintain claim-to-evidence traceability, related-work/patent screening, reproducibility artifacts, journal scope fit and current fee/indexing checks.

## Minimum publication evidence per topic
- Precisely bounded research question and claim-level novelty assessment.
- Related work and patent landscape search with dated search strategy; distinguish adjacent work from demonstrated novelty.
- Rights-cleared data or fully specified synthetic generator; leakage-safe splits and reproducible seeds.
- Automatic ground-truth specification and label integrity tests.
- Strong relevant baselines, ablations, uncertainty/calibration and robustness tests.
- Independent validation appropriate to the claim; synthetic-only work must be described as synthetic-only.
- Limitations, failure cases, compute/memory/latency and reproducibility details.
- Journal-specific scope fit and current verification of indexing, quartile category/year, peer-review policy and all mandatory charges.

## Journal strategy
Target high-ranking Q1 journals where the contribution and evidence genuinely fit. Do not select a journal by quartile alone. Verify quartile in the relevant subject category and year, indexing status, scope, editorial/review practices, and all APC/submission/page/mandatory charges immediately before submission. A genuinely free subscription/traditional route may be considered. No tool can guarantee acceptance; editorial decisions depend on novelty, significance, evidence, fit and peer review.

## Status vocabulary
Use PROPOSED, DISCOVERED, SCREENED, RIGHTS_APPROVED, IMPLEMENTED, TRAINED, TESTED, VALIDATED only when the corresponding evidence exists. Otherwise use HOLD, NOT_RUN or NOT_YET_VERIFIED. Synthetic results and physical results must remain separate.

## Zero-cost execution boundaries
No paid API, cloud/GPU, paid dataset, Kaggle, purchases, GitHub Actions or Codespaces. Use local CPU and free resources only when available and policy-compliant. Do not trigger external submissions, merges, deployments or purchases without explicit approval.
