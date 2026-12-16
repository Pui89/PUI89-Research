# PUI89 G1 Preliminary Evidence-Based Literature Screen — 12 Topics

**Date:** 17 December 2026  
**Portfolio:** 6 products × 12 topics  
**Branch:** `feat/master-gap-execution-control-20261216`  
**Status:** PRELIMINARY SEARCH / SCREEN — NOT A SYSTEMATIC REVIEW; NO TOPIC CLEARED FOR A NOVELTY CLAIM.

## 1. Purpose and limits

This document records an initial targeted web-literature screen to identify close prior work and prevent unsupported novelty claims. It is a triage artifact, not a completed PRISMA/systematic/scoping review. Search coverage, databases, search strings, deduplication, full-text eligibility and citation chaining are not yet exhaustive. Search-result snippets/abstracts are not substitutes for full-text appraisal.

**Interpretation:** a topic marked HIGH_COLLISION is not necessarily unpublishable; it means the current broad framing is already close to published work and must be narrowed, differentiated and tested. POTENTIAL GAP and INSUFFICIENT DIRECT LITERATURE are hypotheses about the search results, not proof that no prior work exists.

## 2. Initial screening findings

| Topic | Initial closest-work finding | Required differentiation | Preliminary decision | Key sources |
|---|---|---|---|---|
| C01 | Coconut maturity/appearance classification already exists, including a 2024 deep-learning study and a 2026 tender-coconut model comparison. Existing work makes broad 'coconut stage classification' an unsafe novelty claim. | Narrow the target to four operational external-appearance groups only; explicitly exclude biological maturity, harvest readiness and internal quality. Test nuisance invariance, open-set rejection and deterministic synthetic GT against simple visual baselines. | **HIGH_COLLISION / HOLD** | [source](https://doi.org/10.1016/j.matpr.2023.09.071); [source](https://doi.org/10.14569/IJACSA.2024.0151175); [source](https://www.sciencedirect.com/science/article/pii/S1877050926013980) |
| C02 | Occlusion-aware fruit localization, RGB-D geometry, dual-view orchard localization and 3D reconstruction are active topics. A 2025 dual-view fruit localization method directly overlaps the current multi-view claim. | Do not claim multi-view localization itself as novel. Investigate calibrated uncertainty propagation, explicit visibility/UNKNOWN states, counterfactual camera-pose/occlusion tests and coconut-specific geometry; verify that this combination is absent in a deeper review. | **HIGH_COLLISION / HOLD** | [source](https://doi.org/10.1016/j.compag.2025.110634); [source](https://doi.org/10.1016/j.compag.2025.111335); [source](https://doi.org/10.1016/j.compag.2025.109164) |
| S01 | Quadruped traversability maps already combine terrain geometry, stiffness, slip, multiple costs and physics-simulator labels; simulation and physical experiments have been reported. | Differentiate through explicit robot/gait-conditioned operating envelopes, calibrated abstention and out-of-envelope terrain rather than generic terrain classification. Compare against physics and learned multi-cost baselines. | **HIGH_COLLISION / HOLD** | [source](https://doi.org/10.1002/rob.22175); [source](https://doi.org/10.1109/ACCESS.2024.3371579); [source](https://doi.org/10.1109/ICARM58088.2023.10218853) |
| S02 | Quadruped robot fault diagnosis with physics-informed ensemble learning was published in 2026; terrain/proprioceptive temporal recognition and multimodal terrain signals are also established. | Focus narrowly on separating expected terrain-induced excitation from robot-system anomaly through paired causal interventions, temporal onset and sensor-fault injection. Avoid broad 'physics-informed robot fault detection' novelty claims. | **HIGH_COLLISION / HOLD** | [source](https://www.sciencedirect.com/science/article/pii/S2590123026012909); [source](https://doi.org/10.3390/s26134050); [source](https://doi.org/10.3390/s26020594) |
| H01 | Privacy-preserving occupancy sensing has been studied using ToF with clustering and radar-based occupancy estimation. Privacy-aware ambient sensing also combines radar, thermal and appliance telemetry. | A possible contribution is an identity-free, deterministic-GT benchmark that jointly measures occupancy utility, identity leakage, retention and sensor-minimization trade-offs. Need compare against existing non-imaging sensors and formalize the threat model. | **MEDIUM-HIGH COLLISION / HOLD** | [source](https://doi.org/10.4218/etrij.2025-0022); [source](https://www.nature.com/articles/s41598-025-95752-x); [source](https://www.mdpi.com/1424-8220/26/16/5066) |
| H02 | Sensor fault diagnosis for gas-leak monitoring and broad multimodal hazard detection/fusion literature exist. The search did not yet establish a directly matching home-level three-way evidence decision protocol. | Potential distinction: separate supported hazard, supported no-hazard and insufficient evidence; test delayed, stuck, drifting and missing sensors with deterministic event-state GT. Review fire, gas, water-leak and electrical monitoring separately. | **POTENTIAL GAP / HOLD** | [source](https://doi.org/10.1016/j.measurement.2022.111037); [source](https://link.springer.com/article/10.1007/s44443-026-01269-2) |
| N01 | Baggage computer-vision work detects visible bag-component damage, while commercial shock loggers record impact magnitude/time/axis. Academic evidence directly linking inertial impact histories to luggage condition remains insufficient in this initial search. | Do not claim impact-to-damage inference without physical damage ground truth. Reframe as handling-event reconstruction and exposure indicators; keep confirmed damage as a separate measured outcome. Conduct a deeper luggage/package shock and transport-monitoring review. | **INSUFFICIENT DIRECT LITERATURE / HOLD** | [source](https://pubmed.ncbi.nlm.nih.gov/41168310/); [source](https://help.logmore.com/hc/en-us/articles/39414248251409-Shock-monitoring-explained) |
| N02 | A 2026 study directly addresses privacy-preserving visual perception for mobile robot navigation and user privacy preferences. This overlaps the general privacy-aware navigation claim. | Narrow to luggage-assistant operating context, dynamic obstacle/free-space prediction and measurable privacy-utility/identity-leakage under travel scenes. Avoid claiming privacy-preserving robot navigation broadly as novel. | **HIGH_COLLISION / HOLD** | [source](https://arxiv.org/abs/2604.06382); [source](https://doi.org/10.1109/RO-MAN72286.2026.11714962) |
| V01 | Road-flood depth estimation from surveillance cameras, LiDAR/DEM, reference objects, flooded-vehicle images and refraction-based methods already exist, including 2025–2026 work. | Do not claim image-based flood depth estimation as novel. Differentiate through vehicle-centric road/water interaction, explicit observability/UNKNOWN and uncertainty-aware hazard state under weather and vehicle motion; compare to geometric flood-depth methods. | **HIGH_COLLISION / HOLD** | [source](https://doi.org/10.1016/j.envsoft.2025.106572); [source](https://doi.org/10.1016/j.jhydrol.2025.132917); [source](https://doi.org/10.1111/jfr3.12948); [source](https://doi.org/10.1016/j.jhydrol.2024.131625) |
| V02 | Recent sensor-centric autonomous-driving surveys cover measurement physics, calibration/synchronization drift, uncertainty propagation, sensor health and fault-tolerant fusion. The broad architecture claim is therefore not new. | Define a testable narrower contribution: asynchronous timestamp uncertainty + explicit contradiction/fault outputs + risk-calibrated abstention, evaluated under controlled faults and deterministic replay. Benchmark against established fusion and integrity-monitoring methods. | **HIGH_COLLISION / HOLD** | [source](https://www.mdpi.com/1424-8220/26/12/3801); [source](https://www.mdpi.com/1424-8220/26/16/5316) |
| M01 | Street-camera flood-depth estimation, reference-object methods, LiDAR/DEM projection and refraction-based depth estimation are already well developed. This also overlaps V01. | Do not claim generic road-water depth estimation as novel. Keep the rider-view reference geometry and two-wheel-specific hazard envelope central; define a distinct camera viewpoint, road-profile GT, sampling geometry and primary risk outcome from V01. | **HIGH_COLLISION / HOLD** | [source](https://doi.org/10.1016/j.envsoft.2025.106572); [source](https://doi.org/10.1111/jfr3.12948); [source](https://doi.org/10.1016/j.jhydrol.2025.132917) |
| M02 | Motorcycle/single-track roll-angle and sideslip estimation is a mature area with model-based, Kalman-filter and newer drift-compensation methods, including real-motorcycle validation. | Avoid presenting roll-angle estimation or generic physics-based stability estimation as novel. A candidate gap is anomaly/fault diagnosis and out-of-envelope detection using physics residuals under sensor faults and parameter shifts; verify via systematic review. | **HIGH_COLLISION / HOLD** | [source](https://doi.org/10.1080/00423114.2026.2682933); [source](https://doi.org/10.3390/s22228991); [source](https://doi.org/10.3390/machines12010053) |

## 3. Topic-by-topic gap hypotheses and stop conditions

### C01 — Coconut appearance-stage classification

**What prior work indicates:** Coconut maturity/appearance classification already exists, including a 2024 deep-learning study and a 2026 tender-coconut model comparison. Existing work makes broad 'coconut stage classification' an unsafe novelty claim.

**Candidate differentiation:** Narrow the target to four operational external-appearance groups only; explicitly exclude biological maturity, harvest readiness and internal quality. Test nuisance invariance, open-set rejection and deterministic synthetic GT against simple visual baselines.

**Status:** `HIGH_COLLISION / HOLD`

**Initial references:** - https://doi.org/10.1016/j.matpr.2023.09.071
- https://doi.org/10.14569/IJACSA.2024.0151175
- https://www.sciencedirect.com/science/article/pii/S1877050926013980

**Stop condition:** do not use "novel", "first", "state-of-the-art" or "unexplored" in the paper until a full-text closest-work comparison supports the exact claim and experiments establish the contribution.

### C02 — Multi-view coconut localization and geometric reconstruction

**What prior work indicates:** Occlusion-aware fruit localization, RGB-D geometry, dual-view orchard localization and 3D reconstruction are active topics. A 2025 dual-view fruit localization method directly overlaps the current multi-view claim.

**Candidate differentiation:** Do not claim multi-view localization itself as novel. Investigate calibrated uncertainty propagation, explicit visibility/UNKNOWN states, counterfactual camera-pose/occlusion tests and coconut-specific geometry; verify that this combination is absent in a deeper review.

**Status:** `HIGH_COLLISION / HOLD`

**Initial references:** - https://doi.org/10.1016/j.compag.2025.110634
- https://doi.org/10.1016/j.compag.2025.111335
- https://doi.org/10.1016/j.compag.2025.109164

**Stop condition:** do not use "novel", "first", "state-of-the-art" or "unexplored" in the paper until a full-text closest-work comparison supports the exact claim and experiments establish the contribution.

### S01 — Robot-conditioned terrain traversability

**What prior work indicates:** Quadruped traversability maps already combine terrain geometry, stiffness, slip, multiple costs and physics-simulator labels; simulation and physical experiments have been reported.

**Candidate differentiation:** Differentiate through explicit robot/gait-conditioned operating envelopes, calibrated abstention and out-of-envelope terrain rather than generic terrain classification. Compare against physics and learned multi-cost baselines.

**Status:** `HIGH_COLLISION / HOLD`

**Initial references:** - https://doi.org/10.1002/rob.22175
- https://doi.org/10.1109/ACCESS.2024.3371579
- https://doi.org/10.1109/ICARM58088.2023.10218853

**Stop condition:** do not use "novel", "first", "state-of-the-art" or "unexplored" in the paper until a full-text closest-work comparison supports the exact claim and experiments establish the contribution.

### S02 — Physics-guided vibration and motion anomaly detection

**What prior work indicates:** Quadruped robot fault diagnosis with physics-informed ensemble learning was published in 2026; terrain/proprioceptive temporal recognition and multimodal terrain signals are also established.

**Candidate differentiation:** Focus narrowly on separating expected terrain-induced excitation from robot-system anomaly through paired causal interventions, temporal onset and sensor-fault injection. Avoid broad 'physics-informed robot fault detection' novelty claims.

**Status:** `HIGH_COLLISION / HOLD`

**Initial references:** - https://www.sciencedirect.com/science/article/pii/S2590123026012909
- https://doi.org/10.3390/s26134050
- https://doi.org/10.3390/s26020594

**Stop condition:** do not use "novel", "first", "state-of-the-art" or "unexplored" in the paper until a full-text closest-work comparison supports the exact claim and experiments establish the contribution.

### H01 — Privacy-preserving occupancy estimation

**What prior work indicates:** Privacy-preserving occupancy sensing has been studied using ToF with clustering and radar-based occupancy estimation. Privacy-aware ambient sensing also combines radar, thermal and appliance telemetry.

**Candidate differentiation:** A possible contribution is an identity-free, deterministic-GT benchmark that jointly measures occupancy utility, identity leakage, retention and sensor-minimization trade-offs. Need compare against existing non-imaging sensors and formalize the threat model.

**Status:** `MEDIUM-HIGH COLLISION / HOLD`

**Initial references:** - https://doi.org/10.4218/etrij.2025-0022
- https://www.nature.com/articles/s41598-025-95752-x
- https://www.mdpi.com/1424-8220/26/16/5066

**Stop condition:** do not use "novel", "first", "state-of-the-art" or "unexplored" in the paper until a full-text closest-work comparison supports the exact claim and experiments establish the contribution.

### H02 — Multimodal home hazard detection with sensor-failure awareness

**What prior work indicates:** Sensor fault diagnosis for gas-leak monitoring and broad multimodal hazard detection/fusion literature exist. The search did not yet establish a directly matching home-level three-way evidence decision protocol.

**Candidate differentiation:** Potential distinction: separate supported hazard, supported no-hazard and insufficient evidence; test delayed, stuck, drifting and missing sensors with deterministic event-state GT. Review fire, gas, water-leak and electrical monitoring separately.

**Status:** `POTENTIAL GAP / HOLD`

**Initial references:** - https://doi.org/10.1016/j.measurement.2022.111037
- https://link.springer.com/article/10.1007/s44443-026-01269-2

**Stop condition:** do not use "novel", "first", "state-of-the-art" or "unexplored" in the paper until a full-text closest-work comparison supports the exact claim and experiments establish the contribution.

### N01 — Luggage condition and handling-anomaly detection

**What prior work indicates:** Baggage computer-vision work detects visible bag-component damage, while commercial shock loggers record impact magnitude/time/axis. Academic evidence directly linking inertial impact histories to luggage condition remains insufficient in this initial search.

**Candidate differentiation:** Do not claim impact-to-damage inference without physical damage ground truth. Reframe as handling-event reconstruction and exposure indicators; keep confirmed damage as a separate measured outcome. Conduct a deeper luggage/package shock and transport-monitoring review.

**Status:** `INSUFFICIENT DIRECT LITERATURE / HOLD`

**Initial references:** - https://pubmed.ncbi.nlm.nih.gov/41168310/
- https://help.logmore.com/hc/en-us/articles/39414248251409-Shock-monitoring-explained

**Stop condition:** do not use "novel", "first", "state-of-the-art" or "unexplored" in the paper until a full-text closest-work comparison supports the exact claim and experiments establish the contribution.

### N02 — Privacy-preserving context-aware travel perception

**What prior work indicates:** A 2026 study directly addresses privacy-preserving visual perception for mobile robot navigation and user privacy preferences. This overlaps the general privacy-aware navigation claim.

**Candidate differentiation:** Narrow to luggage-assistant operating context, dynamic obstacle/free-space prediction and measurable privacy-utility/identity-leakage under travel scenes. Avoid claiming privacy-preserving robot navigation broadly as novel.

**Status:** `HIGH_COLLISION / HOLD`

**Initial references:** - https://arxiv.org/abs/2604.06382
- https://doi.org/10.1109/RO-MAN72286.2026.11714962

**Stop condition:** do not use "novel", "first", "state-of-the-art" or "unexplored" in the paper until a full-text closest-work comparison supports the exact claim and experiments establish the contribution.

### V01 — All-weather road and water-hazard perception for SUVs

**What prior work indicates:** Road-flood depth estimation from surveillance cameras, LiDAR/DEM, reference objects, flooded-vehicle images and refraction-based methods already exist, including 2025–2026 work.

**Candidate differentiation:** Do not claim image-based flood depth estimation as novel. Differentiate through vehicle-centric road/water interaction, explicit observability/UNKNOWN and uncertainty-aware hazard state under weather and vehicle motion; compare to geometric flood-depth methods.

**Status:** `HIGH_COLLISION / HOLD`

**Initial references:** - https://doi.org/10.1016/j.envsoft.2025.106572
- https://doi.org/10.1016/j.jhydrol.2025.132917
- https://doi.org/10.1111/jfr3.12948
- https://doi.org/10.1016/j.jhydrol.2024.131625

**Stop condition:** do not use "novel", "first", "state-of-the-art" or "unexplored" in the paper until a full-text closest-work comparison supports the exact claim and experiments establish the contribution.

### V02 — Uncertainty-aware multimodal vehicle risk-state estimation

**What prior work indicates:** Recent sensor-centric autonomous-driving surveys cover measurement physics, calibration/synchronization drift, uncertainty propagation, sensor health and fault-tolerant fusion. The broad architecture claim is therefore not new.

**Candidate differentiation:** Define a testable narrower contribution: asynchronous timestamp uncertainty + explicit contradiction/fault outputs + risk-calibrated abstention, evaluated under controlled faults and deterministic replay. Benchmark against established fusion and integrity-monitoring methods.

**Status:** `HIGH_COLLISION / HOLD`

**Initial references:** - https://www.mdpi.com/1424-8220/26/12/3801
- https://www.mdpi.com/1424-8220/26/16/5316

**Stop condition:** do not use "novel", "first", "state-of-the-art" or "unexplored" in the paper until a full-text closest-work comparison supports the exact claim and experiments establish the contribution.

### M01 — Flooded-road depth and two-wheel mobility hazard

**What prior work indicates:** Street-camera flood-depth estimation, reference-object methods, LiDAR/DEM projection and refraction-based depth estimation are already well developed. This also overlaps V01.

**Candidate differentiation:** Do not claim generic road-water depth estimation as novel. Keep the rider-view reference geometry and two-wheel-specific hazard envelope central; define a distinct camera viewpoint, road-profile GT, sampling geometry and primary risk outcome from V01.

**Status:** `HIGH_COLLISION / HOLD`

**Initial references:** - https://doi.org/10.1016/j.envsoft.2025.106572
- https://doi.org/10.1111/jfr3.12948
- https://doi.org/10.1016/j.jhydrol.2025.132917

**Stop condition:** do not use "novel", "first", "state-of-the-art" or "unexplored" in the paper until a full-text closest-work comparison supports the exact claim and experiments establish the contribution.

### M02 — Physics-guided two-wheel stability and anomaly assessment

**What prior work indicates:** Motorcycle/single-track roll-angle and sideslip estimation is a mature area with model-based, Kalman-filter and newer drift-compensation methods, including real-motorcycle validation.

**Candidate differentiation:** Avoid presenting roll-angle estimation or generic physics-based stability estimation as novel. A candidate gap is anomaly/fault diagnosis and out-of-envelope detection using physics residuals under sensor faults and parameter shifts; verify via systematic review.

**Status:** `HIGH_COLLISION / HOLD`

**Initial references:** - https://doi.org/10.1080/00423114.2026.2682933
- https://doi.org/10.3390/s22228991
- https://doi.org/10.3390/machines12010053

**Stop condition:** do not use "novel", "first", "state-of-the-art" or "unexplored" in the paper until a full-text closest-work comparison supports the exact claim and experiments establish the contribution.

## 4. Portfolio-level conclusions

1. **C01:** Coconut appearance/maturity classification is already studied. The defensible scope is observable appearance grouping, explicitly not biological maturity or harvest readiness.
2. **C02:** Occlusion-aware and dual-view fruit localization already exists. Multi-view localization alone is not a defensible novelty claim.
3. **S01/S02:** Quadruped traversability and physics-informed fault diagnosis both have close prior art, including 2026 work. These require careful separation and a sharper question.
4. **H01/N02:** Privacy-preserving occupancy and privacy-preserving robot navigation have direct prior art. A broad privacy-preserving perception claim is not new.
5. **H02:** There may be a focused research question around three-way hazard evidence decisions under sensor faults, but the current search is insufficient to clear it.
6. **N01:** The initial search did not find enough peer-reviewed work directly linking luggage impact telemetry to condition/damage. This is an evidence gap in our search, not proof of a literature gap.
7. **V01/M01:** Generic camera-based flood depth estimation is already well studied. Their separation must be much stronger than changing vehicle type in the title.
8. **V02:** Sensor uncertainty, asynchronous fusion and fault tolerance are established themes. The contribution must be a precise testable mechanism, not a broad architecture.
9. **M02:** Motorcycle roll-angle and state estimation are mature. Novelty should not be claimed for generic roll estimation.

## 5. Required next G1 work before any topic is cleared

For each topic:

- Search at least two scholarly indexes plus publisher/DOI pages; use backward and forward citation chaining.
- Record exact search strings, date, databases, filters and deduplication decisions.
- Retrieve full text where legally accessible; assess methods, datasets, GT, baselines, metrics, limitations and claims.
- Compare at least 5–10 closest papers where the field supports that volume; include older foundational work when needed.
- Create a claim-by-claim novelty table: prior work / PUI89 proposed difference / measurable test / evidence / residual overlap.
- Record data and code availability separately from publication access; do not infer reuse rights from open access alone.
- Assign G1 PASS only when the exact gap and contribution survive this comparison. Otherwise HOLD, narrow, merge or reject.

## 6. G1 preliminary status

| Topic | Preliminary screen | G1 gate |
|---|---|---|
| C01 | HIGH_COLLISION / HOLD | **HOLD — systematic/full-text review incomplete** |
| C02 | HIGH_COLLISION / HOLD | **HOLD — systematic/full-text review incomplete** |
| S01 | HIGH_COLLISION / HOLD | **HOLD — systematic/full-text review incomplete** |
| S02 | HIGH_COLLISION / HOLD | **HOLD — systematic/full-text review incomplete** |
| H01 | MEDIUM-HIGH COLLISION / HOLD | **HOLD — systematic/full-text review incomplete** |
| H02 | POTENTIAL GAP / HOLD | **HOLD — systematic/full-text review incomplete** |
| N01 | INSUFFICIENT DIRECT LITERATURE / HOLD | **HOLD — systematic/full-text review incomplete** |
| N02 | HIGH_COLLISION / HOLD | **HOLD — systematic/full-text review incomplete** |
| V01 | HIGH_COLLISION / HOLD | **HOLD — systematic/full-text review incomplete** |
| V02 | HIGH_COLLISION / HOLD | **HOLD — systematic/full-text review incomplete** |
| M01 | HIGH_COLLISION / HOLD | **HOLD — systematic/full-text review incomplete** |
| M02 | HIGH_COLLISION / HOLD | **HOLD — systematic/full-text review incomplete** |

**Portfolio G1:** HOLD. The preliminary search has found substantial prior art and sharpened several topic boundaries, but it does not satisfy the evidence standard for G1 PASS. No novelty is confirmed by this document.

## 7. Search and evidence policy

- Include relevant prior work regardless of country of origin for scholarly comparison. PUI89's China-origin/China-controlled exclusions continue to govern selected hardware, models/weights, compute, cloud and platform dependencies; they do not erase prior art from the literature review.
- A paper's open-access status does not automatically grant dataset/model commercial-use or AI-training rights.
- Do not use model predictions, pseudo-labels or human annotations as PUI89 ground truth.
- Keep synthetic, simulated and physical evidence separate.
- Record negative findings and contradictory results; do not cherry-pick supportive studies.


## 8. Canonical scope alignment update — 17 December 2026

The portfolio's authoritative topic identities, product mapping, research questions, hypotheses, automatic GT, primary outcomes and falsification conditions are now maintained in:
- [Canonical 12-Topic Research Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md)
- [12-Topic Research Alignment Matrix](PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md)
- [12-Topic Research Protocols, Version 1.1](PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md)

The AI NOMAD N01/N02 scope correction and the tightened S02, H02, V01, V02, M01 and M02 definitions must be used for future closest-work screening. Earlier broad search notes remain useful as preliminary evidence, but do not by themselves establish that the corrected, narrower claim is novel. Re-run and document the closest-work comparison against the exact canonical RQ, context, GT, method and evaluation before any G1 PASS decision. All 12 G1 gates remain HOLD; no novelty claim is cleared by this alignment update.
