# V02 — Ten-Seed Freshness-Aware Asynchronous Fusion Diagnostic

**Recorded:** 2027-01-03  
**Canonical title:** Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention  
**Execution status:** PASS_SYNTHETIC_EXECUTION_ONLY  
**Scientific gate:** HOLD  
**Evidence class:** SYNTHETIC_ONLY  
**Physical / real-world validation:** NOT PERFORMED

## 1. Execution and integrity

Ten deterministic seeds were evaluated with 3,600 records per seed: **36,000 synthetic V02 records**. All structural and semantic audits passed. All ten scenario-group-disjoint split checks passed. Held-out scenario-group counts ranged from 68 to 76 per seed.

The diagnostic compared:
- synchronous unweighted mean across all four scalar sensor estimates;
- quality-weighted fusion without timestamp-age gating;
- freshness-aware asynchronous fusion, using only sensors with quality ≥0.5 and age ≤0.2 s, requiring at least three usable sensors and estimate spread ≤0.2, with weight (q_i e^{-age_i/0.1});
- nearest-centroid, Gaussian Naive Bayes and majority-class references.

Fault stress tests separately dropped the highest-quality sensor, made it stale, or injected a +0.25 bias into its normalized hazard estimate.

Report file: `v02_async_fusion_report.json`  
SHA-256: `f914572fc32db154aaa2d32f47e6ff81174f23022461c543fd841b6807d21c68`.

The diagnostic source is committed at `research_tools/v02_async_fusion_baselines.py`; unit tests are committed at `tests/test_v02_async_fusion_baselines.py`. The four unit tests passed locally. Core generator and baseline dependencies were verified against the current development branch. This was a local run, not GitHub Actions.

## 2. Aggregate results

All classification metrics are conditional on KNOWN test records. Coverage is accepted predictions divided by all test records, so it includes the UNKNOWN burden.

| Method | Accuracy | Macro-F1 | Coverage | Selective risk | False-safe rate | False-alarm rate |
|---|---:|---:|---:|---:|---:|---:|
| Synchronous mean | 97.45% | 97.44% | 28.32% | 2.55% | 2.43% | 2.67% |
| Quality-weighted | 97.31% | 97.30% | 28.32% | 2.69% | 2.58% | 2.80% |
| Freshness-aware asynchronous | 96.87% | 96.86% | 28.32% | 3.13% | 3.14% | 3.12% |
| Nearest-centroid | 97.20% | 97.19% | KNOWN subset only | — | — | — |
| Gaussian Naive Bayes | 97.42% | 97.42% | KNOWN subset only | — | — | — |
| Majority class | 48.26% | — | KNOWN subset only | — | — | — |

The freshness-aware rule did not outperform synchronous or quality-weighted fusion on this static synthetic task. Its main differentiator is explicit freshness gating and abstention, not higher accuracy.

## 3. Fault-injection results

| Fault applied to highest-quality sensor | Accuracy among accepted | Coverage of all test records | Selective risk | False-safe rate | False-alarm rate |
|---|---:|---:|---:|---:|---:|
| Single-sensor dropout | 97.37% | 9.03% | 2.63% | 2.43% | 2.93% |
| Single-sensor stale timestamp | 97.37% | 9.03% | 2.63% | 2.43% | 2.93% |
| Single-sensor +0.25 bias | 97.02% | 9.78% | 2.98% | 0.69% | 8.96% |

The sharp coverage decrease is the intended fail-closed response when the selected sensor is removed, becomes stale or disagrees with other channels. The result also shows the cost: the system abstains on most test records under these stress interventions. The dropout and stale interventions produce identical outputs here because both remove the same selected channel from the eligible set.

## 4. Critical limitations

1. **Not true temporal fusion:** each record contains one static latent risk value and scalar sensor estimates. The run does not reconstruct a changing risk trajectory, handle event ordering, interpolate out-of-order packets, propagate a dynamic state model or measure decision latency.
2. **Target/gate coupling:** KNOWN ground truth uses the same quality threshold, timestamp-age threshold, minimum modality count and estimate-spread threshold as the asynchronous abstention gate. Therefore the 28.32% coverage is structurally coupled to the target definition.
3. **Scalar proxies only:** no camera frames, radar point clouds, wheel-speed time series, IMU trajectories, calibrated sensor clocks or vehicle dynamics are present.
4. **Synthetic-only:** noise, quality, age and bias distributions are simulator assumptions; no physical vehicle, road or sensor validation was performed.
5. **No calibrated uncertainty:** the exponential age-decay constant and hazard threshold are declared diagnostic parameters, not validated operational calibration.
6. **No safety inference:** the scores do not support vehicle safety, braking, roadworthiness or wading claims.

## 5. Required next repairs

- Replace static risk samples with time-varying latent hazard trajectories and independently sampled sensor event streams.
- Implement event-time alignment, out-of-order handling, stale-data propagation and state prediction.
- Separate ground-truth sufficiency rules from the model's abstention gate; test on independent eligibility criteria.
- Compare synchronous fusion, late fusion, event-time fusion, Kalman/particle filtering where assumptions permit, and learned baselines on identical held-out episodes.
- Report risk–coverage curves, calibration, false-safe event rates, time-to-warning and decision latency under clock drift, delay, dropout and bias.
- Validate with a separate reference simulator before any physical vehicle protocol.

**V02 disposition: C — SCIENTIFIC HOLD.** This is a useful freshness-aware scalar fusion diagnostic, not a completed asynchronous temporal vehicle-risk method and not Q1 submission-ready.