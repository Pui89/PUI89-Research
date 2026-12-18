# PUI89 — H02 G1 Full-Text Appraisal Addendum

**Date:** 18 December 2026  
**Status:** PARTIAL FULL-TEXT APPRAISAL — G1 HOLD / HIGH COLLISION RISK  
**Parent checkpoint:** `PUI89_H02_G1_LITERATURE_COLLISION_CHECKPOINT_20261218.md`  
**Scope:** Targeted appraisal of accessible primary sources; not a systematic review and not a novelty pass.

## 1. Executive decision

H02 remains **HOLD**. The accessible full texts materially narrow the candidate contribution. In particular:

- SAFIRE already implements residential fire evidence correlation using smoke, temperature, humidity and temporal rules, and evaluates fire/nuisance cases using Fire Dynamics Simulator (FDS) time series plus sensor-loss handling.
- Heng et al. already evaluate multimodal hazard classification under physical degradation and document substantial external-validity and missed-hazard limitations.
- Siahkali & Gupta already directly model dependencies among sensor conformal p-values, with synthetic correlated-view experiments and real datasets. This is a major collision with any generic claim of correlated sensor evidence fusion or uncertainty-aware fusion.
- SAFE already performs reliability-aware in-home multimodal fusion under five fault types, including dual-sensor faults, albeit for activity recognition rather than hazard decisions.
- Azizi (2026) and recent missing-modality preprints cover modality-conditioned calibration, missing-view robustness and conditional coverage.

No specific H02 method or benchmark distinction is yet proven novel. Do not begin bespoke model implementation or training.

## 2. Appraisal record

| Work | Primary-source evidence inspected | Established contribution / overlap | Remaining uncertainty |
|---|---|---|---|
| Boubeta-Puig et al., SAFIRE, Fire Technology (online 15 Dec 2026), DOI 10.1007/s10694-026-02038-3 | Publisher full text: abstract, event-processing architecture, FDS scenario design, nuisance scenarios, sensor-loss test, discussion/limitations. | Smart-home fire detection correlates smoke-detector state, temperature, humidity and temporal patterns; CEP rules distinguish fire from nuisance smoke. Uses FDS 6.11.1 for physically based time series, and includes explicit sensor-loss detection. Four scenarios illustrate rule behaviour; authors explicitly state limitations: one room/fuel/layout, no grid-convergence study, no validation against measurements in their own test room, and no false-alarm-rate inference from four scenarios. | Full reference-chain extraction and exact comparison of all rule patterns with any proposed tri-state policy remain outstanding. |
| Heng et al., Sensors 26(23), 7472 (2026), DOI 10.3390/s26237472 | PubMed Central full text: abstract, dataset cleaning/splits, physical adverse-condition benchmark, sensor/degradation analysis, deployment and limitations sections. | Vision/audio hazard classification under real physical noise, low-light and occlusion; compares learned fusion, late fusion and individual modalities; examines quantization effects and on-device operation. Reports limited single-room/single-device external validity, low per-class test counts and no safety-critical validation. | Extract full model/metric tables and conference predecessor differences; evaluate whether any specific sensor-fault state estimation exists (not established from inspected sections). |
| Siahkali & Gupta, Neurocomputing 678 (2026), article 133182, DOI 10.1016/j.neucom.2026.133182 | Publisher article page, abstract, introduction, problem formulation, proposed-algorithm and experimental/conclusion section summaries. | Conformal late fusion explicitly learns dependencies among per-sensor conformal p-values without independence assumptions; gives finite-sample marginal coverage guarantees and studies synthetic correlated views plus three real datasets. Also discusses shared environmental noise, missing views and view-drop augmentation. | Full methods, theorem assumptions, appendix and all experiment tables need deeper appraisal. Publisher page provides section snippets but not full unrestricted article text. |
| Xu et al., SAFE, IEEE/ACM CHASE 2026, DOI 10.1109/CHASE69719.2026.00018 | IEEE Xplore publisher abstract and conference metadata. | In-home environmental-sensor activity recognition; dynamic reliability reweighting and self-reconstruction health estimates; evaluates five fault types including single- and dual-sensor faults, with strong reported accuracy under dual faults. Direct overlap with in-home sensor-aware fault-resilient fusion. | Full paper not available in inspected publisher record; exact sensor/fault taxonomy, ground truth, split design and limits remain unverified. |
| Azizi, PMLR 329 (2026), pp. 343–377 | Full proceedings paper landing page and abstract. | Modality-aware conformal calibration for multimodal regression; disagreement-aware calibration, mask-matched recalibration and missing-modality stress tests; retains marginal/group guarantees under stated exchangeability conditions. | Full PDF theorem/experiment comparison still required; regression rather than home-hazard classification. |
| Mena et al., arXiv:2607.24683 (2026) | Full abstract and metadata. | Co-learning for arbitrary missing modalities; explicitly motivated by sensor failures and variable modality availability. | Full preprint and code not inspected; no claim of fault-cause modeling established from abstract. |
| Moayedikia, arXiv:2612.02928 (2026) | Full abstract and metadata. | Conditional conformal coverage across nested missing-modality masks, including label-dependent missingness analysis. | Full preprint and publication status/citation chain not inspected. |

## 3. Key methodological consequences

### 3.1 Synthetic ground truth is not automatically a novelty contribution

SAFIRE already uses FDS-derived fire time series and deterministic sensor/event rules. Therefore PUI89 cannot claim novelty merely by using synthetic scenes, deterministic simulator state, automatic labels, or fire/nuisance counterfactuals. A PUI89 study would need a materially different, validated question and evaluation—not just a different simulator or more generated episodes.

### 3.2 Correlated evidence fusion is already established

Siahkali & Gupta directly address dependence among sensor conformal p-values. A proposal that combines correlated sensor scores and returns confidence/prediction sets would collide methodologically. The H02 candidate must not rebrand dependence-aware conformal fusion as a new evidence-sufficiency layer.

### 3.3 Sensor-fault-aware in-home fusion is already established

SAFE directly studies reliability-aware fusion under single- and dual-sensor faults in an in-home setting. A home-specific sensor-health weighting model or dual-fault robustness benchmark alone is not enough.

### 3.4 Hazard and sensor-health separation remains unproven as a gap

The potentially distinguishable question is whether an evaluator-grounded hazard state and a separately generated sensor-fault state can support a decision-policy comparison that jointly controls missed-hazard risk, unsupported-alert risk and abstention coverage under explicit common-cause faults, while beating strong rule, reliability-weighting and conformal baselines on held-out combinations.

However, this remains a **candidate question**, not a novelty finding. The cited works and their references must be checked for equivalent joint evaluation, including reliability engineering and safety monitoring literature.

## 4. Current claim-by-claim collision assessment

| Proposed claim | Assessment | Reason |
|---|---|---|
| Multimodal smart-home fire/hazard evidence correlation | COLLISION | SAFIRE. |
| Multimodal hazard classification under degraded sensors | COLLISION | Heng et al. |
| Reliability-aware in-home fusion under multiple sensor faults | COLLISION | SAFE (activity-recognition task). |
| Dependency-aware conformal sensor fusion | COLLISION | Siahkali & Gupta. |
| Missing-modality calibration/conditional coverage | COLLISION | Azizi; Moayedikia; Mena et al. |
| Synthetic simulator-derived hazard labels | COLLISION / NOT NOVEL ALONE | SAFIRE already uses FDS-derived traces and deterministic event rules. |
| Joint hazard-state + sensor-fault-state decision evaluation under common-cause faults, with three-way operational decisions and joint risk/coverage endpoints | UNRESOLVED / HOLD | Not established or excluded by the inspected sources; citation chaining and remaining full texts are necessary. |

## 5. Required next G1 work

1. Obtain and read the complete SAFE conference paper and compare it line-by-line with the H02 charter.
2. Finish Siahkali & Gupta methods, theorem assumptions, appendices and experiment tables; compare its missing-view and dependence treatment against the exact H02 proposal.
3. Read the complete Azizi, Mena and Moayedikia papers; record formal assumptions and exact evaluation protocols.
4. Mine SAFIRE and Heng reference lists and citation records for prior work on sensor-loss handling, common-cause failures, multi-sensor diagnosis, evidence fusion and selective decisions.
5. Search reliability engineering and safety monitoring for joint hazard/fault-state decision policies; application-specific AI searches alone are insufficient.
6. Complete a reproducible search log with databases, exact queries, dates, filters, result counts, duplicates, inclusion/exclusion criteria and citation-chain records.
7. Reassess the candidate contribution before any code or model work. If an equivalent joint policy/evaluation is found, REFRAME only for a substantive gap or REJECT H02 as the first-paper direction.

## 6. Gate status

| Gate | Status | Evidence |
|---|---|---|
| G1 — Novelty | **HIGH COLLISION RISK / HOLD** | Primary full text inspected for SAFIRE and Heng; publisher sections/abstracts for Siahkali & Gupta and SAFE; proceedings/abstract for Azizi/Mena/Moayedikia. Full citation chain incomplete. |
| G2 — Rights | **HOLD** | No dataset/model/file approved. |
| G3 — Ground truth | **PROPOSED** | No simulator/GT implementation. |
| G4 — Protocol | **NOT FROZEN** | No primary endpoints or thresholds locked. |
| G5 — Experiments | **NOT RUN** | No code, training or experiments. |
| G6 — Independent validation | **NOT RUN** | No replay or independent validation. |
| G7 — Journal fit | **NOT ASSESSED** | No journal/APC verification. |

## 7. Sources

- SAFIRE publisher full text: https://link.springer.com/article/10.1007/s10694-026-02038-3
- Heng et al. full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13861377/
- Siahkali & Gupta publisher article: https://www.sciencedirect.com/science/article/pii/S0925231226005795
- SAFE IEEE Xplore record: https://ieeexplore.ieee.org/abstract/document/11668067
- Azizi PMLR paper: https://proceedings.mlr.press/v329/azizi26a.html
- Mena et al. preprint: https://arxiv.org/abs/2607.24683
- Moayedikia preprint: https://arxiv.org/abs/2612.02928

**Final decision for this addendum:** H02 remains an audit candidate only. No Novelty PASS. No implementation/training authorization.