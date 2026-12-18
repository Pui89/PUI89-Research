# AI NOMAD N02 — Adjacent-Field G1 Screen (Pass 3)

**Date:** 19 December 2026  
**Branch:** `feat/nomad-n02-fast-track-reopen-20261219`  
**Purpose:** Extend the existing G1 prior-art screen into observability, simultaneous-fault isolation, open-set rejection and conformal risk-control literature.  
**Decision:** **HOLD — HIGH COLLISION RISK; NO NOVELTY PASS.**  
**Canonical status:** Review candidate only. This document does not amend the canonical topic registry or approve N02.

## 1. Executive result

Pass 3 finds that several apparently promising differentiators are already established in adjacent fields:

- simultaneous sensor-fault isolation and estimation;
- explicit fault-versus-real-event differentiation in environmental monitoring;
- open-set fault diagnosis with class-conditional conformal prediction and rejection;
- conformal handling of distorted / out-of-distribution time series;
- adaptive residual thresholds and fault detectability analysis.

Consequently, N02 must not claim generic sensor-fault isolation, open-set rejection, conformal UNKNOWN, or simultaneous-fault robustness as novel.

The remaining research question is narrower and still unproven: **how to characterize the limits of environmental-event identifiability for a moving, thermally heterogeneous luggage enclosure, and how an evidence-acquisition policy should trade measurement energy against the probability of an unsupported attribution or an UNKNOWN decision.** This is an open research question, not a novelty finding. The search sample does not establish that it is new.

## 2. Additional adjacent-field records

### A1 — Toward trustworthy water quality monitoring under sensor unreliability (2026)
- Publisher: Nature Water.
- URL: https://www.nature.com/articles/s41545-026-00595-2
- Also indexed at: https://pmc.ncbi.nlm.nih.gov/articles/PMC13766432/
- The framework jointly performs sensor fault detection, localization, isolation, reconstruction and contamination-source prioritization. It explicitly differentiates fault-induced deviations from genuine contamination signatures and tests concurrent sensor faults and fault-contamination coexistence in realistic network layouts with synthetic scenarios.
- **Collision:** VERY HIGH for generic fault-versus-environment-event differentiation, simultaneous sensor-fault handling and synthetic fault/event coexistence.
- **N02 implication:** A luggage application alone is not enough. Any proposed contribution must be materially different from the existing fault/contamination separation pipeline and must not claim generic simultaneous-fault isolation.

### A2 — Class-conditional conformal prediction with discriminant-analysis backbones for reliable open-set fault diagnosis in safety-critical industrial systems (2026)
- Journal of Process Control, 161, article 103701.
- DOI: https://doi.org/10.1016/j.jprocont.2026.103701
- Publisher: https://www.sciencedirect.com/science/article/pii/S0959152426000843
- Uses class-conditional / Mondrian conformal prediction for class-wise coverage, prediction sets for uncertainty, and empty prediction sets to reject unknown faults; evaluated on DAMADICS and TEP benchmarks.
- **Collision:** VERY HIGH for conformal UNKNOWN / abstention and open-set fault diagnosis as generic methodological novelty.
- **N02 implication:** UNKNOWN is a required safety/evidence state, not a novelty claim. If retained, it must be evaluated as part of a distinct physical observability and energy-acquisition problem.

### A3 — Conformal prediction for out-of-distribution time-series classification (2025)
- Published 26 June 2025, Applied Intelligence 55, article 823.
- DOI: https://doi.org/10.1007/s10489-025-06708-7
- Publisher: https://link.springer.com/article/10.1007/s10489-025-06708-7
- Studies conformal prediction for uncertainty under time-series distortions, including gaps and production operating-condition changes.
- **Collision:** HIGH for generic conformal OOD rejection on distorted time series.
- **N02 implication:** Missing samples, timestamp gaps and OOD time series cannot be presented as novel by themselves.

### A4 — Multiple sensor fault diagnosis for safe navigation of autonomous surface vessels (2026)
- Control Engineering Practice, 168, article 106673.
- DOI: https://doi.org/10.1016/j.conengprac.2025.106673
- Publisher: https://www.sciencedirect.com/science/article/pii/S0967066125004344
- Uses multiple residuals, adaptive thresholds, combinatorial decisions and fault-detectability analysis to isolate multiple navigation-sensor faults; evaluated using two real vessels.
- **Collision:** HIGH for generic multiple-fault isolation, adaptive thresholds and detectability analysis on a moving platform.
- **N02 implication:** A moving platform and multiple sensor faults are not a differentiator alone.

### A5 — Data-Driven Distributed Kalman Filter-Based Sensor Fault Isolation and Estimation for Large-Scale Interconnected Systems (2026)
- IEEE Transactions on Cybernetics, 56(4), 2187–2199.
- DOI: https://doi.org/10.1109/TCYB.2025.3635766
- PubMed: https://pubmed.ncbi.nlm.nih.gov/41329571/
- Uses distributed Kalman-filter residuals to isolate and estimate simultaneous faults at subsystem and sensor-element levels.
- **Collision:** HIGH for generic simultaneous sensor fault isolation and estimation.

### A6 — Fault detection and isolation for uncertain systems with both actuator and sensor faults (2026)
- Communications in Nonlinear Science and Numerical Simulation, 161, article 110167.
- DOI: https://doi.org/10.1016/j.cnsns.2026.110167
- Publisher: https://www.sciencedirect.com/science/article/pii/S1007570426005265
- Combines unknown-input observers and interval observers to detect and isolate simultaneous actuator and sensor faults under uncertainty.
- **Collision:** HIGH for generic simultaneous fault detection/isolation under uncertainty.

### A7 — Data-Driven Calibration and Reference-Free Drift Detection for Multi-Modal Sensor Systems (2026)
- Sensors, 26(21), 7016.
- Publisher: https://www.mdpi.com/1424-8220/26/21/7016
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13766432/
- Evaluates cross-sensor residual monitoring for injected gradual drift and calibration transfer across devices/sites. It explicitly distinguishes inconsistency detection from reliable isolation of the faulty sensor.
- **Collision:** HIGH for generic reference-free drift monitoring and cross-sensor residuals.
- **N02 implication:** A remaining limitation in a prior method is not automatically a research gap; it must be tested against other established isolation approaches.

### A8 — Resilient measurement reconstruction for pipelines: A sequential spatio-temporal fusion approach under concurrent sensor failures (2026)
- Measurement, article 121184; published 19 May 2026.
- DOI: https://doi.org/10.1016/j.measurement.2026.121184
- Publisher: https://www.sciencedirect.com/science/article/abs/pii/S0263224126008936
- Studies sequential spatio-temporal fusion under simultaneous multi-sensor failures.
- **Collision:** HIGH for generic resilient multi-sensor fusion under concurrent failures.

## 3. Claim-element update

| Proposed N02 element | Adjacent prior art | Result |
|---|---|---|
| Distinguish sensor fault from genuine environmental event | A1 | REJECT as standalone novelty |
| Simultaneous sensor-fault isolation | A1, A4, A5, A6, A8 | REJECT as standalone novelty |
| UNKNOWN / abstention for unknown faults | A2 | REJECT as standalone novelty |
| Conformal OOD handling for distorted time series | A2, A3 | REJECT as standalone novelty |
| Adaptive thresholds and detectability analysis | A4 | REJECT as standalone novelty |
| Reference-free drift / cross-sensor residual monitoring | A7 | REJECT as standalone novelty |
| Luggage-specific environmental identifiability boundaries under coupled payload thermal mass × orientation × enclosure airflow × motion × sensor response × clock uncertainty | No exact single disclosure established in this limited pass | OPEN QUESTION ONLY; no novelty inference |
| Energy-aware evidence acquisition that explicitly prices the risk of an unidentifiable event and an UNKNOWN decision under those coupled physical conditions | No exact single disclosure established in this limited pass | OPEN QUESTION ONLY; must be screened against active sensing, value-of-information, event-triggered sensing and thermal system identification |

## 4. Revised candidate question for further screening only

Do not use the broad title as a claim of novelty. The next investigation should test this narrower question:

> For a moving, thermally heterogeneous luggage enclosure, can a physics-constrained observability model identify when external environmental exposure is not distinguishable from payload/enclosure thermal dynamics, motion, sensor response lag and concurrent sensor faults; and can an evidence-acquisition policy choose when to sample again or abstain, under a measured energy budget, while controlling unsupported event attribution?

Potential scientific contribution, if and only if it survives prior-art review:
1. Define a physical state/measurement model separating external exposure, enclosure/payload thermal state, luggage pose/motion, sensor dynamics, clock uncertainty and fault state.
2. Derive or empirically estimate identifiability / observability conditions, including explicit non-identifiable cases.
3. Construct paired counterfactual episodes that vary one physical cause at a time and jointly vary causes in held-out combinations.
4. Evaluate decision sets / abstention using appropriate risk-coverage and calibration methods as established baselines, not as novelty.
5. Compare fixed-rate, event-triggered and value-of-information acquisition policies under the same measured energy budget.
6. Report when no sensor configuration can support attribution; do not force a class label when the physical state is unobservable.

This is not approved as the N02 contribution. It may still be covered by active sensing, thermal system identification, observability theory, selective prediction, or sensor scheduling literature.

## 5. Mandatory next searches before any model build

1. Active sensing / value-of-information policies for energy-constrained sensor networks.
2. Thermal system identification and observability with multiple thermal masses, enclosure airflow, changing orientation and moving boundary conditions.
3. Identifiability under unknown sensor dynamics, clock offset, missing observations and simultaneous faults.
4. Risk-controlled selective prediction when the calibration and test environments differ.
5. Patents on luggage/container thermal monitoring, cargo environmental attribution, event-triggered acquisition and measurement sufficiency.
6. Exact claim and family verification for the closest documents already recorded in Passes 1–2.

## 6. Evidence and governance

- This pass is a targeted public-source discovery screen, not a systematic review.
- Publisher abstracts and indexed records are discovery evidence; complete papers, supplements, official patent publications, priority chains and legal status remain to be verified.
- No claim is made that a particular method is absent from the literature because it did not appear in this search sample.
- No physical sensor model, dataset, trained model, product safety claim, energy measurement or independent validation is established by this document.
- No China-origin hardware, sensors, models, compute, cloud or platform dependencies are approved; China-origin patent documents may be considered as prior-art evidence under the research policy.
- No merge, Actions run, deployment or canonical registry change is requested or performed.

**Final Pass 3 status:** DOCUMENTED. G1 = HOLD — HIGH COLLISION RISK. Novelty PASS = NOT ESTABLISHED. N02 canonical approval = NOT APPROVED.
