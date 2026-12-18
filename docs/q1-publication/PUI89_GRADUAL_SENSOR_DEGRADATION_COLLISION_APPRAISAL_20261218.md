# PUI89 gradual / silent sensor degradation — focused collision appraisal

**Screen date:** 2026-12-18  
**Scope:** Gradual sensor degradation that remains numerically plausible; reference-free detection, fault isolation, simultaneous/common-mode faults, and operating-condition confounding.  
**Decision:** Generic gradual-drift detection is already occupied. A narrower multi-fault identifiability question remains unresolved but is not a qualified paper candidate. No Novelty PASS.

## 1. Closest 2026 prior art

### Sivakumar et al. (6 Nov 2026), “Data-Driven Calibration and Reference-Free Drift Detection for Multi-Modal Sensor Systems”
Sensors 2026, 26(21), 7016. DOI: 10.3390/s26217016. Full open article and PMC text inspected.

**Question and method**
- Studies calibration transfer and reference-free drift monitoring on five custom multimodal environmental-sensing devices at two Brussels sites, with 9–68 days per device.
- For modalities without continuous reference instruments, predicts a target measurement from the remaining sensors, then monitors residuals with Z-score, CUSUM, EWMA and rolling-mean tests.
- Evaluates injected gradual additive drift, with one target sensor changed at a time and all predictors held unchanged.
- Detects injected drift well for UV bands, PM1, temperature, humidity and CO where cross-sensor reconstruction is strong; Lux, pressure, VOC and CO2 are more difficult or have unacceptable false-positive behavior in some settings.

**What it does not establish**
- It detects cross-sensor inconsistency, not the physical identity of the faulty sensor.
- It evaluates injected drift, not actual sensor ageing.
- It does not evaluate simultaneous faults, common-mode drift, gain errors, abrupt offsets, stuck-at or intermittent faults in the drift experiment.
- It does not report detection delay, ROC curves, or sensitivity across drift magnitudes at the selected operating point.
- It uses a global residual standard deviation, assumes stable healthy relationships, and notes that environmental regime changes can create false alarms while correlated drift can remain undetected.
- Calibration and drift monitoring are evaluated separately; calibration error propagation into monitoring is not studied.
- No embedded latency, memory, or energy measurement is reported.

**PUI89 implication:** Direct collision with generic reference-free gradual drift detection, cross-sensor residual prediction, CUSUM/EWMA monitoring, and single-channel injected-drift benchmark claims. Do not present these as new.

### Yildirim et al. (3 Jul 2026), “Turbofan Sensor-FDI-Bench”
PHM Society European Conference 9(1), DOI: 10.36001/phme.2026.v9i1.4966.

A synthetic physics-based turbofan benchmark provides clean references and controlled sensor faults under operating variability, including step/drift faults, stochastic disturbances, gradual multi-component engine degradation, and single-/multi-fault subsets. This occupies generic synthetic sensor-FDI benchmark construction and controlled degradation/fault combinations. Domain-specific turbofan transfer is not automatic evidence for robotics or home systems, but a new general-purpose benchmark claim would collide.

### Viktor (21 Aug 2026), “From Modality Performance to Graceful Degradation”
Sensors 2026, 26(16), 5316, DOI: 10.3390/s26165316. A PRISMA 2020 review of 65 primary studies from 2,143 records.

The review separates sensor health, task confidence and residual observability; discusses gradual contamination, plausible corrupted features, timing/calibration issues, false alarms, detection delay, severity at detection and downstream risk. It recommends severity-controlled physically interpretable faults and system-level consequences. These broad architecture and reporting ideas are already synthesized in the review.

### Additional collision sources
- Min et al., “A fault diagnosis framework for autonomous vehicles with sensor self-diagnosis,” Expert Systems with Applications (2023): residual-consistency diagnosis covers constant, gradual drift, bias, missing and spike faults; it includes sensor detection/isolation, with known limits for spikes.
- “Multiple sensor fault diagnosis for safe navigation of autonomous surface vessels,” Control Engineering Practice 168 (Mar 2026), DOI: 10.1016/j.conengprac.2025.106673: multiple residuals, adaptive thresholds, combinatorial multi-fault isolation, detectability analysis, and two real-world vessels.
- “Distributed State Estimation and Fault-Resilient Strategy for Safe Autonomous Driving under Multisensor Faults,” IEEE Systems Journal early access (26 Aug 2026), DOI: 10.1109/JSYST.2026.3720665: distributed state estimation, fault detection/isolation/severity and resilient state reconstruction under multisensor faults.
- “Resilient measurement reconstruction for pipelines: A sequential spatio-temporal fusion approach under concurrent sensor failures,” Measurement 274 (19 May 2026), DOI: 10.1016/j.measurement.2026.121184: concurrent sensor failures and sequential spatio-temporal reconstruction.

## 2. Collision matrix

| Proposed framing | Decision | Evidence |
|---|---|---|
| Silent/gradual drift detection in general | REJECT as novel | Direct 2026 reference-free drift paper; automotive and industrial precedent. |
| Cross-sensor residual + CUSUM/EWMA | REJECT as novel | Explicitly implemented and evaluated in Sensors 2026, 7016. |
| Synthetic gradual sensor-fault benchmark | REJECT as novel | Turbofan Sensor-FDI-Bench already provides physics-based labelled drift/fault cases. |
| Multi-sensor fault isolation and graceful fallback | REJECT as broad novelty claim | Autonomous vessels and vehicles have multi-fault isolation and resilient reconstruction; systematic review synthesizes the architecture. |
| Common-mode or correlated gradual drift that preserves cross-sensor consistency | OPEN QUESTION ONLY | The 2026 reference-free paper explicitly identifies correlated drift as a blind spot, but this alone is not a new contribution. |
| Separating true environmental/system change from sensor degradation under changing operating regimes | OPEN QUESTION ONLY | Known confounding and health-vs-task-confidence problem; requires a distinct identifiable formulation and baselines. |
| Joint calibration-monitoring error propagation with bounded abstention under partial observability | OPEN QUESTION ONLY | 2026 paper evaluates calibration and monitoring separately and does not quantify propagation; existing fault isolation, conformal and graceful-degradation literature must be checked before any candidate decision. |

## 3. Potential residual problem — not an approved candidate

The most defensible remaining *question to investigate* is:

**When multiple sensors share a correlated or common-mode gradual degradation, can a system distinguish (a) a real change in the environment or robot state, (b) one sensor drifting, and (c) several sensors drifting together — or must it declare the cause unidentifiable and abstain?**

This is more precise than generic drift detection, but remains unqualified:
- Common-cause failures and multi-sensor isolation are established fields; targeted full-text review is still needed.
- Without an independent physical reference, simulator state, known physical constraints or a redundant measurement path, some common-mode faults may be fundamentally unidentifiable. The paper must prove the boundary, not promise universal detection.
- A valid experiment needs independent evaluator-only fault-state and physical-state ground truth, no leakage into model inputs, explicit healthy environmental shifts, single-sensor drift, correlated drift, common-mode drift, mixed faults, and held-out operating regimes.
- Metrics must include false alarms per operating hour, detection delay, severity at detection, isolation accuracy only when identifiable, abstention coverage, missed-degradation risk and downstream task-risk change.
- AI predictions cannot serve as ground truth; no human labels or pseudo-labels.
- Synthetic results alone cannot establish physical sensor-ageing performance or real-world safety.

## 4. PUI89 disposition

**HOLD — NO NOVELTY PASS; NO FIRST-PAPER CANDIDATE.**

Do not create a new generic “Silent Sensor Degradation Detection” topic or rename S02/V02/H02. Keep the residual question as a bounded research lead only. Continue only after a targeted full-text collision audit of common-cause sensor diagnosis, fault detectability/isolability, observability, and selective prediction, plus a feasible zero-cost simulator/physics protocol.

No dataset was downloaded, no rights were approved, no SHA-256 manifest was created, no simulator or code was run, and no training, experiment or validation was performed.

## 5. Sources
1. Sivakumar et al. (2026), Sensors 26(21), 7016: https://doi.org/10.3390/s26217016 ; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13766432/
2. Yildirim et al. (2026), PHM Society European Conference: https://doi.org/10.36001/phme.2026.v9i1.4966
3. Viktor (2026), Sensors 26(16), 5316: https://doi.org/10.3390/s26165316
4. Min et al. (2023), Expert Systems with Applications: https://www.sciencedirect.com/science/article/abs/pii/S0957417423005043
5. Multiple sensor fault diagnosis for safe navigation of autonomous surface vessels (2026): https://doi.org/10.1016/j.conengprac.2025.106673
6. Distributed State Estimation and Fault-Resilient Strategy for Safe Autonomous Driving under Multisensor Faults (2026): https://doi.org/10.1109/JSYST.2026.3720665
7. Resilient measurement reconstruction for pipelines under concurrent sensor failures (2026): https://doi.org/10.1016/j.measurement.2026.121184
