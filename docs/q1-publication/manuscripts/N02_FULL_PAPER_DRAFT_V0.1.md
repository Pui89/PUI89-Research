# Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage

**Manuscript status:** FULL PAPER DRAFT v0.1 — EVIDENCE-GATED / NOT SUBMISSION-READY  
**Topic:** N02 | **Product:** PUI89 AI NOMAD    
**Evidence class:** Synthetic research design; no empirical results are claimed.  
**Author information:** To be completed by the Founder.

> **Integrity notice:** This draft is based on the approved research dossier. Dataset generation, audits, model fitting, evaluation, independent reproduction, physical validation, novelty clearance and journal eligibility are not represented as completed. No illustrative or fabricated result values may be inserted.

## Abstract
**Background:** Can thermal-model residuals identify cooling degradation and support energy-aware fan/load control within a declared portable-luggage thermal envelope?  
**Objective:** Define and evaluate a reproducible method for the stated task using synthetic scenarios and deterministic, traceable ground truth.  
**Methods:** Synthetic-first scenario generation, versioned physical/geometry/rule-based labels, group-disjoint partitions, prespecified baselines, ablations, negative controls, OOD conditions, uncertainty/abstention analysis and scenario-level statistical evaluation. Human annotation, manual label correction and AI pseudo-labels are excluded.  
**Results:** NOT YET AVAILABLE.  
**Conclusions:** Conclusions will be written only after experiments are executed, audited and independently reproduced. Simulation-only evidence will not be presented as physical validation.  
**Keywords:** N02; synthetic data; deterministic ground truth; reproducibility; uncertainty; sensor modelling.

## 1. Introduction
Can thermal-model residuals identify cooling degradation and support energy-aware fan/load control within a declared portable-luggage thermal envelope?

**Scope boundary:** PROPOSED/DOCUMENTED only; novelty HOLD. Simulation is not hardware validation. No safe thermal-control claim before instrumented testing and hazard review.

The study separates simulator state, sensor observations and model estimates. This is essential to prevent prediction-derived labels, leakage and unsupported claims. The research gap and novelty remain unestablished until a claim-level literature and patent review compares the closest prior methods and their assumptions, targets, input modalities, uncertainty treatment and evaluation protocols.

### 1.1 Objectives
1. Formalize the task and operating envelope.
2. Implement deterministic synthetic generation and automatic ground truth.
3. Compare prespecified baselines on group-disjoint data.
4. Evaluate robustness, uncertainty, abstention and failure behaviour.
5. Release reproducibility artifacts and explicit limitations.

### 1.2 Research question and hypotheses
Can thermal-model residuals identify cooling degradation and support energy-aware fan/load control within a declared portable-luggage thermal envelope?

See linked dossier.

## 2. Related Work
**Literature synthesis pending.** Complete using verified primary sources on task formulations, strongest baselines, synthetic-data/simulator validation, uncertainty and abstention, dataset leakage/statistics, and closest competing novelty claims. Do not invent citations. Add a claim-to-source matrix with checked DOI/URL and bibliographic metadata before submission.

## 3. Problem Formulation and Method
### 3.1 Mathematical formulation
See linked dossier.

### 3.2 Sensor forward model
See linked dossier.

### 3.3 Synthetic data and automatic ground truth
See linked dossier.

**Current generator boundary:** `src/pui89_core/topic_generators.py` currently emits structured procedural JSON records with inputs and deterministic ground truth. The current pipeline does not emit rendered RGB/video, CAD/mesh files or physical sensor captures. Therefore these artifacts support structured synthetic-protocol and baseline checks only; they do not establish image-based perception performance, sensor fidelity or real-world accuracy. Any modality-specific claim beyond the emitted fields requires a separate modality-faithful generator or rights-approved measured data, plus its own audit. Synthetic nearest-centroid scores, when run, measure agreement with generator labels only.

Persist simulator state, parameters, units, frames, timestamps, seed, generator version, rule version and per-record provenance. Unsupported targets are `UNKNOWN`. Synthetic GT and future physical measured GT must remain separate.

### 3.4 Baselines
See linked dossier.

### 3.5 Ablations
See linked dossier.

### 3.6 Negative controls
See linked dossier.

## 4. Experimental Design
### 4.1 Leakage-resistant data split
See linked dossier.

### 4.2 OOD and robustness
See linked dossier.

### 4.3 Uncertainty and abstention
See linked dossier.

### 4.4 Statistical analysis
See linked dossier.

Freeze primary endpoints, independent unit, practical effect threshold, sample-size rationale, confidence-interval method and multiple-comparison policy before unsealing the test set.

## 5. Results
**No results are available at draft time.** Populate only from immutable execution reports and independently verified artifacts.

| Outcome | Status | Evidence |
|---|---|---|
| Synthetic dataset generated; record counts | NOT YET VERIFIED | Pending |
| Automatic-GT / schema audit | NOT YET VERIFIED | Pending |
| SHA-256 / group-split leakage audit | NOT YET VERIFIED | Pending |
| Prespecified baseline results | NOT YET VERIFIED | Pending |
| Primary metric and confidence interval | NOT YET VERIFIED | Pending |
| Ablations / negative controls | NOT YET VERIFIED | Pending |
| OOD / robustness | NOT YET VERIFIED | Pending |
| Calibration / abstention / UNKNOWN | NOT YET VERIFIED | Pending |
| Runtime / resource use | NOT YET VERIFIED | Pending |
| Independent reproduction | NOT YET VERIFIED | Pending |

### 5.1 Primary outcome
[Insert frozen primary endpoint, denominator, independent unit, estimate, confidence interval and paired comparison only after test execution.]

### 5.2 Secondary outcomes and subgroup analysis
[Report all prespecified secondary metrics and strata, including failures and UNKNOWN coverage.]

### 5.3 Ablation, controls and failure analysis
[Report every prespecified ablation and negative control, including false confident outputs and scenario-level failure examples.]

## 6. Discussion
**Pending empirical results.** Interpret results only against the prespecified hypothesis and practical threshold. Compare with verified prior work; explain failure modes, uncertainty, distribution shifts, sensor assumptions and simulator limitations. Do not infer field performance from simulation alone.

### 6.1 Scientific contribution
[State only contributions directly supported by implementation and evaluation.]

### 6.2 Practical implications
[Restrict implications to the tested operating envelope. Do not infer product readiness or safety certification.]

### 6.3 Limitations
Discuss simulator fidelity, assumed parameter ranges, sensor/renderer mismatch, synthetic-to-real shift, observability, GT rule validity, sample-size adequacy and lack of physical validation where applicable.

## 7. Conclusion
This manuscript specifies a reproducible research design for N02. Whether the method improves on existing baselines, generalizes to held-out conditions or offers a defensible novel contribution remains to be determined. No performance, safety, physical validation or Q1-readiness claim is made.

## 8. Reproducibility, Data and Code Availability
The final paper must link the exact repository commit, generator/config versions, seeds, dataset and split manifests, SHA-256 hashes, audit reports, execution logs, model/checkpoint hashes where applicable, statistical scripts and independent reproduction record. External assets require file-level rights and provenance review. No dataset is described as available before its files and permissions are verified.

## 9. Ethics and Responsible Research
No human annotation, manual label correction or AI pseudo-labels. Future real-world data collection requires separate privacy, consent, safety and rights review. Synthetic data must be clearly identified and never represented as observed real-world evidence.

## 10. Declarations
- Funding: confirm before submission; no external funding assumed.
- Conflicts of interest: author to complete.
- Author contributions: author to complete.
- Data availability: pending generation and audit.
- Code availability: source repository exists; execution/reproduction status must be confirmed.
- Ethics approval: current synthetic-only design; reassess if human or personal data are introduced.

## References
To be completed after verified literature review. Do not submit with an empty or unverified reference list.

## Appendix A. Protocol-to-Evidence Traceability
See linked dossier.

See linked dossier.

See linked dossier.

See linked dossier.

---
**Authoring note:** Working draft only. Resolve all placeholders and NOT YET VERIFIED states with evidence before submission.
