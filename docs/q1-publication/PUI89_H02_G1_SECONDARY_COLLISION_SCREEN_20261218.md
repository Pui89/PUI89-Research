# PUI89 — H02 G1 Secondary Collision Screen

**Date:** 18 December 2026  
**Status:** TARGETED SECONDARY SCREEN — G1 HOLD / HIGH COLLISION RISK  
**Parent:** `PUI89_H02_G1_FULLTEXT_APPRAISAL_ADDENDUM_20261218.md`  
**Scope:** Additional targeted search for fault-resilient in-home fusion and common/correlated sensor degradation. This is not a systematic review, complete full-text audit, or novelty pass.

## 1. Decision

H02 remains **HOLD**. The secondary search strengthens the conclusion that generic reliability-aware multimodal fusion, sensor-health weighting, multi-sensor fault robustness, missing-modality handling, and sensor-degradation evaluation are already active research areas.

No evidence from this screen establishes a novel H02 contribution. The only remaining candidate distinction—jointly evaluating hazard state and sensor-fault state for operational hazard decisions under common-cause failures—remains unresolved.

## 2. New or strengthened collision evidence

| Work | Source inspected | What is already covered | Remaining limitation |
|---|---|---|---|
| Xu et al., SAFE, IEEE/ACM CHASE 2026, DOI 10.1109/CHASE69719.2026.00018 | IEEE Xplore publisher abstract and bibliographic record; independent proceedings metadata also surfaced. | Fault-resilient in-home multimodal environmental-sensor fusion; estimates modality health; dynamically reweights modalities; uses normal-only self-reconstruction to infer degradation without fault annotations; evaluates five fault types including single- and dual-sensor faults. | Full 12-page paper not obtained/read in this screen. Exact sensors, fault-generation equations, split protocol, labels and limitations remain unverified. Do not state that this work evaluates hazard-state decisions. |
| Ejaz et al., “Reliability-Aware Framework for Fault-Tolerant Multi-Sensor Fusion Using Neuromorphic Hardware-Native Learning,” Advanced Computing (2026), DOI 10.1002/adco.70013 | Wiley open-access article page and abstract. | Explicit reliability verification of multimodal sensor inputs before learning/association; introduces FaultynuScenes with imperfect multimodal inputs and rule-based reliability criteria; simulation reports reduction in false activations. | Autonomous-driving / neuromorphic hardware context, not home hazards; full fault taxonomy and benchmark details need appraisal. |
| “From Modality Performance to Graceful Degradation: A PRISMA 2020 Systematic Review of Sensor Architectures for Autonomous Vehicles,” Sensors (2026), 26(16), 5316 | Open review text and taxonomy sections. | Reviews correlated environmental degradation, timing/calibration faults, sensor health, uncertainty propagation, missing modalities, failure detection and safe fallback. Emphasizes that sensor health, task confidence and residual observability are distinct quantities. | Vehicle-focused review, not direct home-hazard evidence. Its cited primary studies need mining for transferable joint decision-policy methods. |
| Fallahy et al., “Reliability-Aware Selective Fusion of Visual and Class-Associated Acoustic Data for Concrete-Surface Classification Under Simulated Sensor Degradation,” Buildings (2026), 16(17), 3518 | Open publisher article page and abstract. | Explicitly combines reliability-aware fusion and selective decisions under simulated sensor degradation. | Different task/domain; inspect full method and selective output semantics before making any claim about novelty of abstention under sensor degradation. |
| Jia, “Reliability-aware multisensor fusion for autonomous driving under controlled sensor degradation: a simulation study,” SPIE Proceedings 14550 (Dec 2026), DOI 10.1117/12.3137166 | Abstract/metadata source. | Joint degradation of camera and LiDAR, dynamic quality estimation, fusion weights, and safe fallback logic in simulation. | Six-page proof-of-concept abstract-level evidence only; vehicle rather than home hazard domain. |

## 3. Updated collision interpretation

The H02 claim must not be framed as any of the following:

- A new reliability-aware multimodal fusion architecture.
- A new method for identifying degraded modalities from normal-only data.
- A new multi-sensor or dual-sensor fault robustness benchmark in a home.
- A new selective fusion / abstention method under sensor degradation.
- A new synthetic fault-injection or simulator-derived-label method.
- A new safe fallback concept for correlated sensor degradation.

These directions have direct or adjacent prior art. A different application domain or a combination of known components is not sufficient on its own.

## 4. Remaining testable question — not a novelty claim

The only H02 direction still worth checking is whether prior work has already evaluated a **joint, state-separated hazard and sensor-fault decision policy** with all of the following:

1. Simulator/evaluator ground truth separately records physical hazard state and each sensor's fault cause/severity; neither evaluator-only state is exposed as model input.
2. Operational outputs distinguish `HAZARD_SUPPORTED`, `NO_HAZARD_SUPPORTED`, and `INSUFFICIENT_EVIDENCE`.
3. Common-cause failures are modeled separately from independent sensor failures.
4. Primary evaluation jointly reports missed-hazard risk, unsupported-alert risk, abstention coverage, and conditional risk at fixed coverage.
5. Strong baselines include deterministic safety rules, reliability-weighted fusion, dependency-aware conformal fusion, and selective prediction.
6. Evaluation holds out hazard × fault-cause × severity × layout combinations, with no episode/scene leakage.
7. The study makes no physical safety claim unless independently validated beyond synthetic simulation.

This is a research question to falsify through literature review—not a claim that the gap exists.

## 5. Immediate next G1 tasks

1. Obtain and read the full SAFE paper; if access is unavailable, record it as inaccessible and do not infer unreported details from its abstract.
2. Read the full Fallahy et al. paper to determine whether selective abstention under degraded multimodal evidence already covers the proposed output-policy idea.
3. Mine the 2026 graceful-degradation review's cited primary studies for common-cause failures, sensor-health/task-confidence separation, risk-coverage evaluation and fallback policies.
4. Search safety engineering, fault-tolerant control, building automation, fire detection and selective classification—not only smart-home AI—for equivalent joint hazard/fault-state decision logic.
5. Update the claim matrix with exact page/section/table references and record inaccessible full texts.
6. Only after this work, decide REFRAME or REJECT. Do not proceed to implementation merely because the unresolved question sounds plausible.

## 6. Gate status

| Gate | Status |
|---|---|
| G1 — Novelty | **HIGH COLLISION RISK / HOLD** |
| G2 — Rights | HOLD — no dataset/model approved |
| G3 — Ground truth | PROPOSED — not implemented |
| G4 — Protocol | NOT FROZEN |
| G5 — Experiments | NOT RUN |
| G6 — Independent validation | NOT RUN |
| G7 — Journal fit | NOT ASSESSED |

## 7. Sources

- SAFE, IEEE Xplore: https://ieeexplore.ieee.org/abstract/document/11668067
- SAFE proceedings metadata: https://eurekamag.com/research/110/873/110873776.php
- Ejaz et al., Wiley: https://advanced.onlinelibrary.wiley.com/doi/10.1002/adco.70013
- Graceful-degradation systematic review: https://www.mdpi.com/1424-8220/26/16/5316
- Fallahy et al., Buildings: https://www.mdpi.com/2075-5309/16/17/3518
- Jia, SPIE 2026 abstract: https://scixplorer.org/abs/2026SPIE14550E..0YJ/abstract

**Decision:** H02 remains HOLD. No Novelty PASS. No implementation, data download, training, or experiment authorization.
