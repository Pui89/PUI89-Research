# N01 — Reproduced Temporal 10-Seed Synthetic Evidence

**Recorded:** 2027-01-03  
**Canonical title:** Luggage Handling-Event Reconstruction from Multimodal Sensor Data  
**Evidence class:** SYNTHETIC_ONLY  
**Scientific gate:** HOLD  
**Journal readiness:** NOT ESTABLISHED  
**Physical / real-world validation:** NOT PERFORMED

## 1. Reproducibility reconciliation

The first JSON evidence artifact was not accepted as final because its frame-level metrics did not match the archived evaluator when the same ten-seed experiment was rerun. The initial file `PUI89_N01_Temporal_10Seed_Evidence_20270102.json` (SHA-256 `8f636708a88c327ee56685ec4c9eacad455de1e9beb6421d65cd9d7f04f420ab`) is **SUPERSEDED** and must not be used for manuscript values.

The evaluator archived in this branch was rerun locally against the repository source snapshot. The evaluator file in GitHub was verified byte-for-byte using its Git blob SHA:
- `research_tools/n01_temporal_10seed_eval.py` Git blob SHA: `59672fead32a8519ff24f34cea874830feb90e97`; SHA-256: `a549543761c6fa3e34406ab0fd3c7e836d703218fb5718a438e7763b9321591e`.
- `research_tools/n01_temporal_10seed_evidence_writer.py` Git blob SHA: `5119e3be558bd186d3a9a3ee05cb1374e3d1d10b`; SHA-256: `082013ede7853efbe089769c0f8eadeaae950c346aa984cf5d912558935638cb`.

Reproduction command (run from repository root with the project source tree on PYTHONPATH):

```bash
PYTHONPATH=src:. python research_tools/n01_temporal_10seed_evidence_writer.py --output runs/n01_temporal_10seed_evidence_v2.json
```

Reproduced JSON artifact: `PUI89_N01_Temporal_10Seed_Evidence_REPRODUCED_20270103.json`  
SHA-256: `755e796045ad5ab2f8cb731a03b9e0669a7e0e71c034f810197c7f14775ba2b2`.

The discrepancy was resolved by adopting the archived evaluator's pooled frame confusion counts and deterministic SHA-256 group-level label permutation. A second, older evaluator used a different pseudo-random permutation and is not the source of the manuscript's negative-control result. The archived evaluator produced a 9/10 negative-control pass rate and the corrected frame metrics below. The original higher frame scores and 10/10 negative-control result are superseded.

## 2. Execution design and integrity

Ten seeds: `8901, 18901, 28901, 38901, 48901, 58901, 68901, 78901, 88901, 98901`. Each seed generated 600 trajectories, each with 120 frames at 50 ms sampling. Total: **6,000 trajectories and 720,000 frames**.

Each seed used trajectory-disjoint partitions of 420 training, 90 validation and 90 test trajectories. All ten split-leakage checks reported PASS. This verifies the recorded split contract only; it does not prove physical independence, simulator fidelity or real-world representativeness.

## 3. Aggregate results

| Metric | Mean | Sample SD | 95% seed-level t interval |
|---|---:|---:|---:|
| Nearest-centroid accuracy | 0.97667 | 0.01772 | 0.96399–0.98935 |
| Nearest-centroid macro-F1 | 0.97505 | 0.02045 | 0.96042–0.98968 |
| Gaussian Naive Bayes accuracy | 1.00000 | 0.00000 | 1.00000–1.00000 |
| Gaussian Naive Bayes macro-F1 | 1.00000 | 0.00000 | 1.00000–1.00000 |
| Majority accuracy | 0.15889 | 0.03554 | 0.13346–0.18432 |
| Negative-control mean accuracy | 0.16683 | 0.02310 | 0.15031–0.18336 |
| Frame precision | 1.00000 | 0.00000 | 1.00000–1.00000 |
| Frame recall | 0.63981 | 0.03323 | 0.61604–0.66359 |
| Frame F1 | 0.77990 | 0.02464 | 0.76228–0.79752 |
| Event-sequence detection recall | 0.82222 | 0.04506 | 0.78999–0.85445 |
| Onset MAE (s) | 0.04505 | 0.00517 | 0.04136–0.04875 |
| Offset MAE (s) | 0.06548 | 0.00425 | 0.06244–0.06852 |
| Noise stress accuracy, sigma 0.25 | 0.98111 | 0.01576 | 0.96984–0.99238 |
| Noise stress accuracy, sigma 0.50 | 0.95556 | 0.02283 | 0.93922–0.97189 |
| Noise stress accuracy, sigma 1.00 | 0.89667 | 0.03851 | 0.86912–0.92421 |
| Global +1 SD feature shift accuracy | 0.81778 | 0.04294 | 0.78706–0.84849 |

## 4. Per-seed record

| Seed | Nearest-centroid accuracy | Macro-F1 | Frame F1 | Frame recall | Onset MAE (s) | Offset MAE (s) | Negative control |
|---:|---:|---:|---:|---:|---:|---:|---|
| 8901 | 0.9444 | 0.9367 | 0.7664 | 0.6213 | 0.0433 | 0.0607 | PASS |
| 18901 | 1.0000 | 1.0000 | 0.7840 | 0.6447 | 0.0493 | 0.0669 | HOLD |
| 28901 | 0.9667 | 0.9636 | 0.7418 | 0.5896 | 0.0409 | 0.0636 | PASS |
| 38901 | 0.9778 | 0.9777 | 0.8220 | 0.6978 | 0.0456 | 0.0619 | PASS |
| 48901 | 0.9889 | 0.9876 | 0.7855 | 0.6468 | 0.0403 | 0.0653 | PASS |
| 58901 | 0.9556 | 0.9521 | 0.7907 | 0.6538 | 0.0435 | 0.0649 | PASS |
| 68901 | 0.9667 | 0.9624 | 0.8099 | 0.6806 | 0.0437 | 0.0620 | PASS |
| 78901 | 0.9889 | 0.9882 | 0.7670 | 0.6221 | 0.0472 | 0.0674 | PASS |
| 88901 | 0.9889 | 0.9915 | 0.7805 | 0.6400 | 0.0397 | 0.0664 | PASS |
| 98901 | 0.9889 | 0.9907 | 0.7512 | 0.6015 | 0.0569 | 0.0757 | PASS |

## 5. Interpretation and unresolved defects

1. **Negative control:** only 9/10 seeds passed the deterministic permutation gate. Seed 18901 remains HOLD.
2. **Synthetic shortcut risk:** Gaussian Naive Bayes achieved 100% accuracy and macro-F1 in all ten seeds, strongly suggesting that the synthetic task may be too separable or contain generator-specific shortcuts.
3. **Frame detector:** precision is 100% but recall is only 63.98%; event-sequence detection recall is 82.22%. The detector misses substantial portions of active frames and fails to detect some event-bearing trajectories.
4. **Threshold:** 0.25 is a synthetic proxy threshold, not calibrated to physical luggage sensors.
5. **Generator dependence:** one deterministic simulator supplies both observations and labels. No independent simulator or measured luggage event reference is available.
6. **Unmeasured requirements:** event ordering under overlapping events, calibrated clock drift, payload-band generalization, shell/wheel dynamics, physical contact-force calibration, damage labels, false alarms per hour and calibrated uncertainty remain unverified.
7. **Statistics:** intervals summarize variation across ten seeds; they do not replace independent physical replications, paired model comparisons, effect-size analysis or a frozen confirmatory protocol.

## 6. Required next repairs

- Diagnose the failed negative-control seed and preserve the failure.
- Audit feature-target dependence and remove generator-specific shortcuts.
- Independently vary payload, orientation, surface, contact dynamics, shell response, event duration, overlap and sensor-clock faults.
- Add a second independently implemented simulator or physical reference.
- Compare IMU-only, contact-only, late-fusion, threshold and temporal sequence baselines on identical frozen splits.
- Calibrate thresholds and uncertainty on validation data only; report interval IoU, event-order accuracy, false alarms per hour and risk/coverage.
- Keep physical validation and damage inference out of claims until measured reference data exists.

## 7. Gate decision

**N01 disposition: C — SCIENTIFIC HOLD.** The reproduced ten-seed experiment is a meaningful synthetic temporal benchmark, but it does not establish Q1 submission readiness, novelty, physical validity or generalization. The manuscript and supplement have been corrected to use the archived evaluator's results. The superseded JSON must not be used for future reporting.

## 8. Independent local reproduction and test record

A second full execution used the packaged N01 evaluator `research_tools/evaluate_n01_trajectory_baselines.py` from the local source snapshot, with the core generator, frozen split, baseline and statistical utility files verified against the current branch by Git blob SHA. It generated the same aggregate classification, frame-level, timing, stress and 9/10 negative-control results. Its machine-readable output SHA-256 was `045d0674e6634bb7d7ed8bfd5ae227b3be3587b8817b217be5ebccef78d3c9ff`. The runner returned process exit code 1 because its scientific gate is HOLD; the JSON report itself records all ten seeds as completed and the scientific gate as HOLD. This is an intentional fail-closed exit, not an execution crash.

Local package-snapshot tests:
- N01 temporal evaluation + temporal sequence tests: **27 passed**.
- H02 evidence outcome + H02 priority runner tests: **7 passed**.
- These are local test executions against a source snapshot whose core files were matched to the current branch; they are not GitHub Actions results.

The first JSON artifact remains superseded. The manuscript values use the archived current-branch evaluator's reproducible output and are not based on the earlier, unreconciled frame metrics.
