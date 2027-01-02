# H02 — Current-Branch Local 10-Seed Re-Execution

**Recorded:** 2027-01-03  
**Topic:** H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment  
**Execution status:** PASS_SYNTHETIC_EXECUTION_ONLY  
**Scientific gate:** HOLD  
**Journal readiness:** NOT ESTABLISHED  
**Evidence class:** SYNTHETIC_ONLY  
**Physical / real-world validation:** NOT PERFORMED

## 1. Current-branch source verification

The local source snapshot used for this run was checked against the current development branch by Git blob SHA. The following files matched the branch exactly:

| Source file | Git blob SHA | Local SHA-256 |
|---|---|---|
| `research_tools/run_h02_priority.py` | `d740068e7575e4778e7f7ee1353a32c3f482a853` | `7e0a253e03d14c738ec12add7b74f6f0a78c64d16fde49d75e12bf110b6625d4` |
| `research_tools/generate_audit_12topic_dataset.py` | `62b21bc09feb304b8ce5eceddebcc3eb7e34c0da` | `4690e808abe398ca3e064af05dcf8a063cf3e965f8d3852d6547e5b9a9336cc5` |
| `research_tools/audit_h02_evidence_outcomes.py` | `b1522bad9359c7222265d1ef510a15a5abd28eca` | `67e69112a42b8535075a205d47c7f345e7ea489e9f03a11e4067d18828fbc387` |
| `research_tools/integrated_synthetic_baseline.py` | `5b3576420fc34ecf5082fc55d1040eb0ce5a4ea1` | `a370a0c299de115045558b15a43d0a342d4a6c8c3c1f1db95c08d8303ac48906` |
| `src/pui89_core/synthetic_semantics.py` | `44010a782039e7e8e65ad244a1dc66fc2666493f` | `c8df0c6ed318416b6c8c2d13e6953e57ec3e910472e5b57871b207b75dff95b4` |

## 2. Actual re-execution

Command:

```bash
PYTHONPATH=src:. python research_tools/run_h02_priority.py \
  --output-dir runs/h02_rerun_20270103 \
  --count 3600 \
  --authorize-synthetic-baseline
```

Result: **10/10 seeds completed; 36,000 synthetic records; PASS_SYNTHETIC_EXECUTION_ONLY**. The runner's scientific gate correctly remained **HOLD**.

Report file: `h02_priority_execution_report.json`  
Report SHA-256: `98bc58f0a7792af0acd0247ef5fc337f831cb2183da30d4f3d5fb977087301fd`  
SHA-256 manifest: 31 files; independently recomputed **31/31 match, zero mismatches**.

## 3. Reproduced aggregate metrics

| Metric | Mean | Sample SD |
|---|---:|---:|
| KNOWN evidence coverage | 27.4083% | 0.6587 pp |
| UNKNOWN evidence rate | 72.5917% | 0.6587 pp |
| Fault-diagnostic sensitivity | 88.9472% | 1.2983 pp |
| Fault-diagnostic specificity | 89.1237% | 0.2388 pp |
| Nearest-centroid accuracy (KNOWN subset) | 93.0909% | 3.3170 pp |
| Nearest-centroid macro-F1 (KNOWN subset) | 88.2341% | 4.7161 pp |
| Gaussian Naive Bayes accuracy | 100.0000% | 0.0000 pp |
| Gaussian Naive Bayes macro-F1 | 100.0000% | 0.0000 pp |
| Majority-class accuracy | 57.3872% | 36.9736 pp |

The 100% Gaussian Naive Bayes result is a target-reconstructibility warning, not evidence of deployable AI. Nearest-centroid and other classifier scores apply only to KNOWN records; they must always be interpreted with the 27.41% overall KNOWN coverage and 72.59% UNKNOWN burden.

## 4. Prior artifact reconciliation

A separate local ZIP, `PUI89-H02-Ten-Seed-Repair-Evidence.zip`, contains a report identifying repository commit `2a8c5721031c4ed4dfc2727655f24c07cc942be4` and different aggregate model scores. GitHub comparison shows that commit and the current development branch are **diverged** (current branch is 59 commits ahead and 9 behind that commit). That ZIP is therefore not interchangeable with the current-branch run and must not be mixed into the present manuscript evidence. The current-branch re-execution above reproduces the H02 values already reflected in the current H02 manuscript and 2027-01-02 branch evidence report.

## 5. Tests and remaining scientific limitations

Local tests executed against the matching source snapshot:
- `tests/test_h02_evidence_outcomes.py`: **4 passed**.
- `tests/test_h02_priority_runner.py`: **3 passed**.
- Combined: **7 passed**.

These are local source-snapshot tests, not a GitHub Actions run. The scientific HOLD remains because the deterministic evidence rule is generator-consistent rather than independent scientific validation; per-sensor threshold and naive OR/majority comparators are missing; the KNOWN-only classifier does not predict UNKNOWN; full risk–coverage and confirmatory cost-threshold protocol remain incomplete; no independent physical ground truth, real-home sensor testing, novelty clearance or independent expert review exists.

**H02 disposition: C — SCIENTIFIC HOLD.** Software and synthetic execution are reproducible on current-branch source, but this is not a validated home-hazard detector and is not Q1 submission-ready.