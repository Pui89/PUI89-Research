# PUI89 — H02 G1 Literature Collision Checkpoint

**Date:** 18 December 2026  
**Status:** DOCUMENTED DISCOVERY UPDATE — HIGH COLLISION RISK / G1 HOLD  
**Canonical topic:** H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment  
**Working direction under audit:** Evidence Sufficiency under Correlated Sensor Failures for Multimodal Home Hazard Detection  
**Authority:** Canonical registry and H02 First-Paper Execution Charter remain unchanged.

> This is a targeted literature-discovery checkpoint, not a completed systematic review or a novelty pass. Search results and accessible article text were inspected, but citation chaining and full-text appraisal of every closest work remain incomplete.

## 1. Decision

**Do not implement a bespoke H02 model or begin training yet.**

Keep H02 as an audit candidate only. Its broad formulation has substantial prior-art overlap in:
- smart-home fire/hazard detection using correlated environmental sensor events;
- multimodal hazard detection under degraded sensors;
- multi-sensor fusion with statistically dependent sensor evidence;
- conformal prediction and uncertainty sets for correlated sensor outputs;
- missing-modality calibration and selective/abstaining prediction.

The phrase “evidence sufficiency under correlated sensor failures” is not, by itself, a defensible novelty claim. H02 may proceed only if a full-text comparison establishes a specific task/method/evaluation contribution beyond the closest works listed below.

## 2. Targeted search record

**Search date:** 18 December 2026  
**Search themes:** smart-home hazard detection; correlated/common-cause sensor failures; multimodal sensor fusion; sensor degradation; conformal prediction with dependent sensor evidence; missing-modality calibration; selective prediction and abstention.

The discovery search surfaced the following directly relevant works. Search coverage is not exhaustive; database-by-database query logs, citation-chain traversal and duplicate/exclusion logs are still required for G1 PASS.

## 3. Closest-work collision matrix

| Work | Evidence inspected in this checkpoint | Collision with H02 | Required follow-up |
|---|---|---|---|
| Heng et al. (2026), “IoT-Based Hazard Detection Utilizing Degradation-Aware Learned Multimodal Fusion,” Sensors 26(23), 7472. DOI: https://doi.org/10.3390/s26237472 | Publisher article page and article text/abstract. Physical audio-visual hazard benchmark: 640 trials across noise, low-light and occlusion conditions; compares learned fusion with fixed-weight late fusion; describes the system as a laboratory proof of concept, not safety validation. | Direct collision with generic multimodal hazard detection and robustness to sensor degradation. Different sensor modalities/task setup do not alone establish novelty. | Extract complete method, fault/degradation taxonomy, labels, splits, baselines, metrics and limitations. |
| SAFIRE (2026), “An Advanced Platform for Early Fire Detection and Automated Response in Smart Homes,” Fire Technology. DOI: https://doi.org/10.1007/s10694-026-02038-3 | Publisher full-text page; abstract, platform description and event-processing method sections. Correlates smoke detector, temperature, humidity and temporal patterns; evaluates simulated fire/nuisance scenarios. | Very direct application collision with smart-home fire detection using multi-sensor temporal evidence. Uses configurable complex-event rules rather than the proposed learned fault-aware decision approach. | Inspect complete experiment tables, simulator assumptions, sensor-failure handling and cited prior systems. |
| Siahkali & Gupta (2026), “Conformal prediction-based multi-sensor classification,” Neurocomputing 678, 133182. DOI: https://doi.org/10.1016/j.neucom.2026.133182 | Publisher full-text sections surfaced: problem formulation, proposed algorithm, theoretical analysis, experiments and conclusion. Proposes conformal late fusion that learns dependencies among sensor p-values without assuming independence; includes synthetic and real datasets. | Direct methodological collision with generic claims of confidence-aware fusion under correlated sensor evidence. | Compare guarantees, assumptions, dependence model, calibration protocol, missing/faulty sensors and decision ontology in detail. |
| Azizi (2026), “Conformal Calibration for Multi-Modal Regression with Missing Modalities,” PMLR 329. | Full proceedings paper landing page and abstract. Modality-aware conformal calibration; disagreement and missing-modality stress tests; mask-matched recalibration. | Strong collision with generic modality-aware uncertainty calibration and evidence under missing sensors. | Inspect full paper and identify whether its guarantees/task extend to sensor faults and hazard decisions. |
| Moayedikia (2026), “Conformal Prediction with Nested Modality Masks,” arXiv:2612.02928. | arXiv abstract. Studies conditional coverage across nested missing-modality patterns and calibration pooling. | Recent preprint collision with missing-modality conditional coverage; publication status and full technical comparison need checking. | Read full preprint, verify date/version/status, assumptions and benchmark overlap. |
| Mena et al. (2026), “Co-Learning for Missing Arbitrary Modalities in Multi-modal Classification,” arXiv:2607.24683. | arXiv abstract and project/code pointer. Handles arbitrary missing modalities and robustness across missing-modality conditions. | Collision with broad robustness to sensor/modality loss. | Inspect full preprint, code, fault assumptions and evaluation design. |
| Li et al. (2025), “Sensor fault diagnosis and calibration based on voting mechanism for online application using virtual in-situ calibration and time series prediction,” Building and Environment. DOI: https://doi.org/10.1016/j.buildenv.2025.113040 | Publisher abstract/metadata. Online sensor fault diagnosis and calibration in operational building systems. | Collision with generic building sensor-fault diagnosis. | Obtain full text and extract fault types, number of sensors, ground truth and multi-fault coverage. |
| Pană et al. (2026), “From Signals to Remaining Useful Life: Multimodal Sensor Fusion for Fault Diagnosis and Prognostics—Methods, Pitfalls, and Reporting Standards,” Sensors 26(12), 3661. DOI: https://doi.org/10.3390/s26123661 | Open review article page, abstract and core taxonomy. Reviews multimodal fault-aware fusion, synchronization, uncertainty and reporting. | Broad methodological prior art and reporting expectations; cannot claim multimodal fault-aware fusion generally as new. | Mine primary studies and citation chains for common-cause faults, correlated failures and abstention. |

## 4. What H02 cannot claim as novel

Unless a much narrower claim is proven by full-text comparison, do not claim novelty for:
1. Multimodal home or smart-building hazard detection.
2. Correlating smoke, temperature, humidity or other environmental events.
3. Sensor-degradation-aware multimodal fusion in general.
4. Multi-sensor fault diagnosis or dual-sensor fault handling in general.
5. Correlated sensor evidence or dependence-aware conformal fusion in general.
6. Missing-modality robustness or modality-aware calibration in general.
7. Confidence thresholds, prediction sets, uncertainty estimation, UNKNOWN/ABSTAIN or open-set rejection in general.
8. Synthetic fault injection as a standalone contribution.

A new home-specific dataset, a new combination of known sensors, or applying an existing fusion method to a different room layout is not sufficient by itself.

## 5. Remaining candidate distinction — hypothesis only

A possible distinction to investigate is a **joint hazard-state and sensor-fault-state evidence decision benchmark/policy** in which:

- hazard source state and each injected sensor fault are separately recorded by a deterministic simulator/evaluator;
- the model is not given evaluator-only state or fault labels at inference;
- the decision policy distinguishes (a) hazard supported, (b) no hazard supported, and (c) insufficient evidence;
- the evaluation jointly measures missed-hazard risk, unsupported-alert risk, abstention coverage and fault-conditioned performance;
- correlated/common-cause faults are compared with independent faults and with strong rule-based, reliability-weighted and conformal baselines;
- held-out combinations of hazard, fault mechanism, sensor placement and scene are tested;
- synthetic sensor-response limitations are explicitly quantified and no physical-safety claim is made.

This remains a hypothesis, not a confirmed research gap. The existing conformal late-fusion work is especially important: H02 must demonstrate what is different from dependency-aware sensor prediction-set fusion, not merely restate it in a smart-home setting.

## 6. Mandatory next G1 work

Before any H02-specific model implementation:

1. Retrieve and appraise the complete texts of the closest works, especially SAFIRE, Heng et al., Siahkali & Gupta, Azizi, and the missing-modality preprints.
2. Follow references and citing papers from the smart-home, building fault-diagnosis, conformal sensor fusion and selective prediction works.
3. Record exact databases, queries, dates, filters, result counts, duplicates, exclusions and inaccessible full texts.
4. Complete a claim-by-claim matrix for task, modalities, fault model, correlation mechanism, output ontology, GT, method, baselines, metrics, data splits, limitations and claims.
5. Decide whether the proposed H02 distinction is already established. If yes, REFRAME only for a substantive gap or REJECT the current first-paper direction.
6. Keep G2 rights, G3 ground-truth implementation, G4 protocol freeze, training, experiments and validation as separate gates.

## 7. PUI89 evidence and resource constraints

- No human annotation and no pseudo-labels.
- Ground truth may come only from simulator state, geometry, physics, deterministic rules, traceable sensor measurements and metadata.
- AI predictions are never ground truth; unsupported cases remain UNKNOWN/INSUFFICIENT.
- Zero-cost execution only: no paid API, cloud GPU, paid services, purchases or Kaggle.
- No dataset/model download until file-level commercial-use and AI-training rights, provenance, privacy and SHA-256 requirements pass.
- Respect PUI89 technology-origin restrictions for hardware, models/weights, compute, infrastructure and platform dependencies.
- No GitHub Actions, deployment, training or physical validation is authorized by this checkpoint.

## 8. Status

| Gate | Status | Evidence |
|---|---|---|
| G1 — Novelty | **HIGH COLLISION RISK / HOLD** | Targeted discovery matrix above; full citation-chain audit incomplete. |
| G2 — Rights | **HOLD** | No dataset/model approved by this checkpoint. |
| G3 — Ground truth | **PROPOSED** | Simulator/evaluator separation not implemented. |
| G4 — Protocol | **NOT FROZEN** | Primary endpoints and thresholds not locked. |
| G5 — Experiments | **NOT RUN** | No training or benchmark run. |
| G6 — Independent validation | **NOT RUN** | No independent replay. |
| G7 — Journal fit | **NOT ASSESSED** | No journal selection or APC verification. |

**Decision:** H02 remains an audit candidate only. The next deliverable is the completed full-text/citation-chain comparison matrix. No Novelty PASS is granted.
