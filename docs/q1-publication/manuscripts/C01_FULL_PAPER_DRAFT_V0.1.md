# Automatic Coconut Appearance-Group Classification under Visual Variations

**Manuscript status:** FULL PAPER DRAFT v0.1 — EVIDENCE-GATED / NOT SUBMISSION-READY  
**Topic:** C01  
**Product:** Coconut Harvest AI  
**Evidence class:** Synthetic research design; no experimental results are claimed.  
**Author information:** To be completed by the Founder before submission.

> **Integrity notice.** This manuscript is a structured working draft based on the approved topic dossier and protocol. Dataset generation, audit, model fitting, evaluation, independent reproduction, physical validation, novelty clearance and journal eligibility are not represented as completed. Do not replace the marked Results fields with estimates or illustrative values.

## Abstract

**Background:** Can deterministic appearance features classify four operational external-appearance groups under controlled imaging variation and held-out object/appearance conditions?

**Objective:** To define and evaluate a reproducible, uncertainty-aware method for the stated task using synthetic scenarios with deterministic, traceable ground truth.

**Methods:** The study follows a synthetic-first design. Scenario state and labels are generated from declared geometry, simulator state, physical equations, sensor forward models and versioned deterministic rules. Evaluation is planned with group-disjoint train/validation/test partitions, prespecified baselines, ablations, negative controls, out-of-distribution conditions, uncertainty analysis and scenario-level statistics. Human annotation, manual label correction and AI pseudo-labels are excluded.

**Results:** NOT YET AVAILABLE. No dataset-generation, audit, baseline or evaluation result is claimed in this draft.

**Conclusions:** The work will support conclusions only after the preregistered experiments have been executed, audited and independently reproduced. Synthetic findings, if obtained, will be limited to the declared simulation envelope and will not be described as physical validation.

**Keywords:** synthetic data; deterministic ground truth; uncertainty estimation; reproducibility; sensor modelling; C01

## 1. Introduction

Can deterministic appearance features classify four operational external-appearance groups under controlled imaging variation and held-out object/appearance conditions?

The research is scoped to the following boundary: See dossier.

The motivation is to develop a testable and reproducible approach that makes the target state, sensor observations, assumptions and uncertainty explicit. A key methodological requirement is to distinguish simulator truth from sensor observations and model estimates. This prevents a model's own predictions from becoming its labels and makes failure or insufficient observability explicit.

The claimed research gap is **not yet established**. A claim-level literature and patent review must identify the closest prior methods, compare their assumptions, input modalities, targets, uncertainty treatment and evaluation protocols, and determine whether the proposed contribution is distinct. No novelty claim is made in this draft.

### 1.1 Research objectives

1. Formalize the task and its operating envelope.
2. Implement deterministic synthetic scenario generation and automatic ground truth.
3. Evaluate prespecified baselines on leakage-resistant splits.
4. Measure robustness, calibration, abstention and failure behaviour.
5. Publish reproducible artifacts and evidence limitations.

### 1.2 Research questions and hypotheses

**Research question:** Can deterministic appearance features classify four operational external-appearance groups under controlled imaging variation and held-out object/appearance conditions?

- **H0:** The proposed appearance representation does not improve held-out-group macro-F1 over the strongest prespecified classical baseline.
- **H1:** The proposed representation improves held-out-group macro-F1 over that baseline without unacceptable calibration or abstention degradation.
- **Primary endpoint:** Four-group macro-F1, per-group precision/recall, confusion matrix, view-consistency, calibration, UNKNOWN coverage and performance by lighting/occlusion stratum.
- **Estimand:** Paired difference between the proposed method and the strongest prespecified fair baseline on the sealed, group-disjoint test set.
- **Practical significance threshold:** NOT YET SPECIFIED. Set and justify before test-set generation/unsealing; do not choose after observing results.
- **Exploratory analyses:** Label separately and do not substitute for the primary endpoint.

## 2. Related Work

**Draft status: literature synthesis pending.** This section must be completed using verified primary sources and current literature. It must cover (i) established task formulations, (ii) strongest classical and learned baselines, (iii) synthetic-data and simulator validation methods, (iv) uncertainty/abstention methods, (v) dataset leakage and statistical evaluation, and (vi) closest competing novelty claims.

No citations are fabricated in this draft. Insert only sources that have been read and whose bibliographic metadata, DOI/URL, publication venue and relevance have been checked. A claim-to-source matrix is required before submission.

## 3. Problem Formulation and Method

### 3.1 Formal task and hypotheses

**State and target:** appearance/material parameters a; rendered image I; group g=f_v(a)

**Model:** g = f_v(a), where a is the generator's declared appearance-parameter vector and f_v is a versioned deterministic rule mapping only to the four observable external-appearance groups. The image model estimates p(g|I); no biological state is inferred.

**Assumption register:** Parameter values, operating ranges, boundary conditions, units and identifiability must be recorded in the topic configuration before generation. Distinguish analytically fixed, literature-derived, manufacturer-specified, measured and assumed values. No unverified parameter is to be described as measured.

**Causal path:** appearance parameters → material/light/view interaction → rendered radiance → image sampling/noise → RGB input.

**Observation model:** I(u,v,c)=Q{R(a,L,V,B)(u,v,c)+ε_rgb}; R is the declared renderer, L illumination, V viewpoint, B background, Q sampling/quantisation and ε_rgb the declared image-noise process. Parameter distributions and renderer version remain to be specified and validated.

For every channel, the implementation record must state units, coordinate frame, timestamps, sample rate, transfer/response function, quantisation, noise distribution/parameters, calibration, latency, clipping, dropout and drift as applicable. Unknown hardware specifications remain TBD; do not invent sensor specifications or physical validation results.

### 3.2 Synthetic data and automatic ground truth

**Permitted modalities:** RGB images; optional rendered multi-view sequences where supported by the protocol.

**Automatic ground truth:** Generator material/appearance parameters mapped by versioned deterministic rules; persist the rule version and source parameters. Never use model predictions. UNKNOWN if rule preconditions or observability fail.

- Store simulator state, label derivation version, source parameters, units, coordinate frames, generator revision, seed and per-record provenance.
- No human annotation, manual correction, clustering-derived labels, pseudo-labels or AI-prediction-derived ground truth.
- Use `UNKNOWN` when observability or rule preconditions fail.
- Synthetic GT and any future physical measured GT must use distinct namespaces and evidence classes.
- Validate label invariants and physically/geometrically plausible parameter ranges before model fitting.

**Current generator boundary:** `src/pui89_core/topic_generators.py` currently emits structured procedural JSON records with inputs and deterministic ground truth. The current pipeline does not emit rendered RGB/video, CAD/mesh files or physical sensor captures. Therefore these artifacts support structured synthetic-protocol and baseline checks only; they do not establish image-based perception performance, sensor fidelity or real-world accuracy. Any modality-specific claim beyond the emitted fields requires a separate modality-faithful generator or rights-approved measured data, plus its own audit. Synthetic nearest-centroid scores, when run, measure agreement with generator labels only.

The generator must persist scenario state, parameter provenance, units, coordinate frames, timestamps, random seed, generator version, label-rule version and per-record evidence class. Unsupported targets are assigned `UNKNOWN`. Synthetic ground truth and any future physical measured ground truth must remain in separate namespaces.

### 3.3 Baselines and fair comparison

**Prespecified baselines:** Colour/texture rules; HSV/GLCM features with SVM or Random Forest; eligible compact visual model only after weight/licence review.

All methods must use identical eligible records, group splits and target definitions. Tune only on training/validation data. Record hyperparameter search budget, compute, model/checkpoint provenance and runtime. A candidate learned model is not approved until its weights pass licence, provenance, origin/control and security review.

### 3.4 Ablations and negative controls

- Colour vs texture
- RGB vs HSV
- single-view vs multi-view/temporal aggregation
- lighting and occlusion factors
- abstention on/off.

Freeze the ablation matrix before the final test run. Report each component's incremental effect and interactions where designed; do not select only favourable ablations.

No-target/background-only frames; neutral material with no group-defining cues; shuffled appearance-independent features. Expected output is UNKNOWN or prior-level uncertainty, not confident group assignment.

For each control, store the expected behaviour before execution. Report false confident predictions as failures. Do not redefine negative controls after viewing their outcomes.

## 4. Experimental Design

### 4.1 Data partitioning and leakage prevention

**Group key:** procedural object identity × base appearance parameter family × scene seed; all views/frames of a group remain in one partition.

- Keep all frames, windows, crops, derived views and augmented versions from one group in a single partition.
- Split train/validation/test by the group key; do not use random frame-level splitting as the sole evaluation.
- Fit normalisation, imputation, feature selection, calibration and thresholds on training/validation only.
- Audit simulator latent-state leakage, target-derived metadata, future information, filenames, timestamps, seeds, duplicates and rendering shortcuts.
- Freeze and hash the split manifest before final evaluation. Test set remains sealed until configuration freeze.

### 4.2 Distribution shift and robustness

Held-out object identities and appearance parameter combinations; illumination, viewpoint, distance, blur, specular response, occlusion and background shifts.

Vary relevant factors independently and, where justified, jointly. Report metric-versus-severity curves, failure cases and the supported operating domain. Include missing-modality, sensor-fault and calibration perturbations where applicable; do not claim robustness outside tested shifts.

### 4.3 Uncertainty and abstention

- Define valid-prediction preconditions and `UNKNOWN`/abstention triggers before evaluation.
- Evaluate calibration with an appropriate metric (e.g. Brier score, negative log-likelihood or ECE with binning details) when probabilistic outputs are used.
- Evaluate selective performance using risk–coverage or a task-appropriate equivalent.
- Report coverage alongside task accuracy/error; confidence alone is not correctness.
- Distinguish aleatoric and epistemic uncertainty where the method supports that distinction.

### 4.4 Statistical analysis

Independent unit is the generated object/scenario group, not individual rendered frames. Report group-bootstrap confidence intervals and paired scenario-level differences; choose sample count and meaningful effect threshold before test generation.

Report confidence intervals, effect sizes, paired comparisons where appropriate, test assumptions and multiple-comparison handling. Frames/time samples nested within one scenario are not independent replicates. State the independent unit and denominator for every reported metric.

The final protocol must freeze the primary endpoint, independent statistical unit, practical significance threshold, sample-size rationale, confidence-interval procedure and multiple-comparison policy before the test set is unsealed.

## 5. Results

**No results are available at draft time.** Populate this section only from immutable execution reports and independently verified artifacts.

| Required result | Status | Evidence artifact |
|---|---|---|
| Dataset generation and per-topic record count | NOT YET VERIFIED | Pending |
| Deterministic-GT and schema audit | NOT YET VERIFIED | Pending |
| Group split / leakage audit | NOT YET VERIFIED | Pending |
| Prespecified baseline comparison | NOT YET VERIFIED | Pending |
| Primary endpoint with confidence interval | NOT YET VERIFIED | Pending |
| Ablation and negative-control results | NOT YET VERIFIED | Pending |
| OOD / robustness results | NOT YET VERIFIED | Pending |
| Calibration / risk–coverage / UNKNOWN analysis | NOT YET VERIFIED | Pending |
| Runtime and resource consumption | NOT YET VERIFIED | Pending |
| Independent reproduction | NOT YET VERIFIED | Pending |

### 5.1 Primary outcome

[Insert the frozen primary metric, denominator, independent unit, estimate, confidence interval and paired comparison. Do not report until test execution is complete.]

### 5.2 Secondary outcomes and subgroup analysis

[Insert all prespecified secondary metrics and condition-stratified results, including failures and UNKNOWN coverage.]

### 5.3 Ablations, negative controls and failure analysis

[Report every prespecified ablation and negative control, not only favourable outcomes. Include representative failure cases and their scenario IDs.]

## 6. Discussion

This section is provisional until measured results exist. Once available, interpret the primary estimate relative to the prespecified hypothesis and practical threshold; compare against verified prior work; explain where the method succeeds and fails; and discuss uncertainty, distribution shift, sensor assumptions and the limits of synthetic evidence. Do not infer field performance from simulator-only results.

### 6.1 Scientific contribution

[State only contributions directly supported by implementation and evaluation evidence. Separate methodological contribution from application-specific adaptation.]

### 6.2 Practical implications

[Discuss implications only within the measured operating envelope. Do not infer product readiness or safety certification.]

### 6.3 Limitations

At minimum, address simulator fidelity, assumed parameter ranges, renderer/sensor mismatch, synthetic-to-real domain shift, observability limits, ground-truth rule validity, sample-size adequacy and absence of physical validation where applicable.

## 7. Conclusion

**Provisional conclusion:** This manuscript specifies a reproducible research design for C01. Whether the proposed method improves on existing baselines, generalizes to held-out conditions or offers a defensible novel contribution remains to be determined experimentally and through external literature review. No performance, safety, physical validation or Q1-readiness claim is made.

## 8. Reproducibility, Data and Code Availability

The final paper must link the exact repository commit, generator and configuration versions, seeds, dataset and split manifests, SHA-256 hashes, audit reports, execution logs, model/checkpoint hashes where applicable, statistical analysis scripts and independent reproduction record. Rights and privacy restrictions must be stated for every external asset. No dataset is described as available until its files and permissions are verified.

## 9. Ethics and Responsible Research

No human annotation, manual label correction or AI pseudo-labels are used. Any future real-world data collection must undergo separate privacy, consent, safety and rights review. Synthetic data must be clearly identified and must not be presented as observed real-world evidence.

## 10. Declarations

- **Funding:** No external funding is assumed; confirm before submission.
- **Conflicts of interest:** To be completed by the author.
- **Author contributions:** To be completed by the author.
- **Data availability:** Pending generation and audit; do not claim availability.
- **Code availability:** Source repository exists; exact execution/reproduction status must be confirmed.
- **Ethics approval:** Not applicable to the current synthetic-only design; reassess if human or personal data are introduced.

## References

**To be completed after verified literature review.** Do not submit with an empty or unverified reference list.

## Appendix A. Protocol-to-evidence traceability

Required per-run records:
- Canonical topic ID, protocol/dossier revision, repository commit and clean/dirty state.
- Generator/simulator version, configuration, seeds and parameter manifest.
- Dataset manifest, split manifest, rights decision and SHA-256 hashes.
- Label schema and deterministic GT rule revision.
- Model architecture, checkpoint hash, provenance/licence decision and preprocessing.
- Hardware/software environment, exact commands, logs, runtime and resource use.
- Metrics, confidence intervals, ablations, negative controls, OOD results and failure outputs.
- Immutable experiment record and independent-review disposition.

**Current status:** NOT YET VERIFIED. This dossier defines synthetic research only. Any future physical evaluation requires a separately approved protocol, exact sensor/hardware configuration, calibration traceability, safe test procedure, independent reference measurements and a separate physical evidence record. Synthetic results must never be presented as physical validation.

**Current status:** NOT YET VERIFIED unless explicitly stated otherwise in the canonical registry. Conduct documented literature and patent searches; compare closest claims element by element. Distinguish application novelty from methodological novelty. Use HOLD if overlap or evidence gaps remain. Verify journal scope, current category-specific quartile/indexing and all charges; $0 APC, $0 submission fee and no mandatory publication/page fees are hard requirements.

See the linked topic dossier; content not extracted.

---
**Authoring note:** This file is a working draft, not a completed empirical paper. All bracketed instructions and NOT YET VERIFIED states must be resolved with evidence before submission.
