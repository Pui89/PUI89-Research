# Luggage Handling-Event Reconstruction from Multimodal Sensor Data

**Manuscript ID:** PUI89-N01-MS-v0.1  
**Product:** AI NOMAD  
**Document status:** SUBSTANTIVE DRAFT — NOT SUBMISSION-READY  
**Evidence class:** Research design / synthetic-first preregistration; no empirical results are asserted.  
**Canonical authority:** `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`  
**Methods authority:** `docs/q1-publication/PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md`  
**Quality authority:** `docs/q1-publication/PUI89_Q1_RESEARCH_QUALITY_AND_EVIDENCE_STANDARD_20261221.md`

> **Integrity statement.** This manuscript is a developed research-paper draft. It does not claim that datasets have been downloaded, rights approved, experiments run, results obtained, novelty cleared, or a journal's current Q1 status and zero-cost route verified. All bracketed items and all result tables marked pending must be completed from auditable evidence before submission. No values may be invented to fill them.

## Abstract

Luggage handling events such as lifting, rolling, tilting, impact and stationary placement are temporally structured and may be confused by partial or asynchronous sensor observations. This study asks: **Can synchronized inertial and contact/position-derived features reconstruct handling-event sequences robustly under missing modalities and unseen handling trajectories?** The proposed study develops a synthetic-first, physics- and geometry-grounded evaluation framework. Deterministic simulator state, analytic geometry and versioned rules provide automatic ground truth; human annotation, manual correction, pseudo-labels and prediction-derived labels are excluded. The proposed method is compared with prespecified classical baselines under group-disjoint evaluation, controlled nuisance variation, sensor faults, out-of-distribution conditions and explicit uncertainty/abstention. The primary hypotheses are: Temporal multimodal reconstruction does not improve event segmentation or sequence accuracy over single-sensor and rule baselines. The alternative is: It improves event-boundary and sequence accuracy under held-out trajectories while abstaining when evidence is insufficient. The study will report task-specific performance, calibration, robustness, failure modes, UNKNOWN coverage, computational cost and reproducibility. **No empirical outcome is reported in this draft.** The paper is designed to make the distinction between synthetic evidence and physical validation explicit.

**Keywords:** N01; synthetic data; automatic ground truth; uncertainty estimation; robustness; reproducible AI; AI NOMAD

## 1. Introduction

Luggage handling events such as lifting, rolling, tilting, impact and stationary placement are temporally structured and may be confused by partial or asynchronous sensor observations. A central methodological difficulty is that high-performing models can exploit shortcuts in generated or collected data, while apparent accuracy can conceal poor calibration, domain sensitivity and unsupported predictions. The research problem is therefore not only to predict a target, but to establish when the target is identifiable, how its ground truth is obtained, whether evaluation is independent, and when the system should abstain.

The research question is: Can synchronized inertial and contact/position-derived features reconstruct handling-event sequences robustly under missing modalities and unseen handling trajectories?

The study is guided by two hypotheses. **H0:** Temporal multimodal reconstruction does not improve event segmentation or sequence accuracy over single-sensor and rule baselines. **H1:** It improves event-boundary and sequence accuracy under held-out trajectories while abstaining when evidence is insufficient. The primary comparison is paired on a sealed test set grouped by independent scene, object, episode, route or parameter family as appropriate. The practical-effect threshold, independent experimental unit and sample-size rationale must be frozen before test-set generation or unsealing; they are intentionally not fabricated in this draft.

The planned contributions are:
1. A task-specific mathematical and sensor observation model with explicit assumptions, units, validity envelope and identifiability limits.
2. A deterministic automatic-ground-truth pipeline whose labels are derived from simulator state, geometry, physics or independently specified measurements rather than AI predictions.
3. A controlled, group-disjoint evaluation protocol with baselines, ablations, negative controls, OOD shifts, fault injection and uncertainty-aware abstention.
4. An auditable reporting scheme separating synthetic results from any future physical measurements and recording failures and UNKNOWN predictions.

The scope is deliberately bounded: No user identity, intent inference, theft attribution, guaranteed baggage tracking or physical luggage product validation.

## 2. Related work and research gap

The literature review must compare this work with at least four directly relevant strands: (i) task-specific perception or state estimation; (ii) geometry/physics-based or model-based methods; (iii) uncertainty, calibration and selective prediction; and (iv) synthetic-data validity, domain randomization and sim-to-real evaluation. For topics involving sensor faults or temporal data, the review must additionally cover time synchronization, fault diagnosis and causal temporal evaluation.

A defensible novelty claim cannot be inferred from a broad topic label. The final review must identify the closest prior methods and datasets, reproduce their problem definitions and evaluation conditions, and build a claim-level comparison table. Search dates, databases, exact queries, inclusion/exclusion criteria, screening decisions and source identifiers must be recorded. Patents and relevant product claims must be searched separately where indicated. Each claim in the final manuscript must be supported by a verified primary source.

**Novelty status:** NOT CLEARED. Potential contribution is event reconstruction with explicit asynchronous timing and physical event-state constraints. Existing N01 patent/claim overlap has been flagged HIGH_OVERLAP; novelty gate remains HOLD pending legal/claim-level differentiation.

**Required literature table (complete before submission):**

| Prior work / source | Task and assumptions | Data / ground truth | Method and baselines | Evaluation | Difference supported by evidence |
|---|---|---|---|---|---|
| [Verified primary source 1] | Pending | Pending | Pending | Pending | Pending |
| [Verified primary source 2] | Pending | Pending | Pending | Pending | Pending |
| [Verified primary source 3] | Pending | Pending | Pending | Pending | Pending |
| [Closest competing work] | Pending | Pending | Pending | Pending | Pending |

No reference has been fabricated to populate this table.

### 2.1 Topic-specific evidence review

Inertial event spotting, temporal segmentation and IMU-based handling-task classification are mature. A luggage-mounted rigid-body setting may differ from body-worn human activity recognition, but that alone is not novelty. Formalise rigid-body luggage states using motion, wheel and contact cues; test asynchronous streams and trajectory generalisation; do not infer user identity/intent. Existing patent/claim overlap remains a separate gate. **HOLD.**

## 3. Problem formulation and mathematical model

Let x_t=[p_t,v_t,q_t] be luggage motion state and u_t external interaction. Sensor i observes y_i,k=h_i(x(τ_i))+b_i+ε_i at τ_i=t_k+δ_i. A temporal state estimator maps asynchronous observations to event posterior p(e_t|y_1:t). The event vocabulary is restricted to observable handling states; it does not infer user identity or intent.

All variables must be defined in a notation table with SI units, coordinate frames, time convention, valid ranges and source classification (analytic, literature-derived, manufacturer-specified, measured or assumed). Parameters that are not yet sourced or measured remain **TBD**. The final implementation must publish the exact equations, parameter values and boundary conditions used by the generator. Any approximation must be stated and tested through sensitivity analysis.

### 3.1 Prediction and decision rule

The prediction system produces a task-specific estimate and uncertainty, not an unconditional action. Let \(\hat y=f_\theta(x)\) denote the estimate and \(u(x)\) its uncertainty or validity score. A predeclared rule maps the output to either a prediction or UNKNOWN:
\[
\tilde y(x)=\begin{cases}\hat y(x),&u(x)\leq\tau\;\land\;v(x)=1,\\
\text{UNKNOWN},&\text{otherwise.}\end{cases}
\]
Here \(v(x)\) represents task-specific observability and input-integrity checks. The threshold \(\tau\) must be selected using validation data only and frozen before test evaluation. It must not be tuned on test outcomes.

## 4. Sensor and observation model

The causal chain is latent scene/state → physical or rendered process → sensor response → sampling and quantisation → noise, bias, latency, drift or dropout → observed input. For every channel, the implementation record must include modality, units, coordinate frame, calibration, sampling rate, timestamp source, latency/jitter, quantisation, noise model, clipping, dropout and drift. If the channel is simulated, the generator and transfer-function version must be recorded. If a physical sensor is used later, its exact make/model and provenance must be verified before use; no hardware specification is assumed in this draft.

## 5. Synthetic data and automatic ground truth

**Permitted evidence:** deterministic synthetic scene/state construction, analytic geometry, physics, simulator states, independently specified sensor measurements and traceable metadata. AI predictions are not ground truth.

**Topic-specific generation and GT:** Synthetic rigid-body trajectories, known transforms, contact forces, wheel rotation, orientation and deterministic event-state transitions. No human labels or pseudo-labels.

Each generated record must contain at minimum: canonical topic ID; generator revision; simulator/scene version; random seed; scenario and group identifiers; timestamps; units; coordinate frames; sensor configuration; parameter manifest; GT rule version; label provenance; validity/UNKNOWN reason; and SHA-256 hashes for the data and manifest. Preserve original generated values. Never manually repair labels. If a rule's preconditions fail, emit UNKNOWN and preserve the reason code.

### 5.1 Synthetic validity checks

Before model fitting, execute and archive:
- parameter-range and geometry/physics plausibility checks;
- deterministic label-invariant tests;
- independent recomputation of labels from source state;
- renderer/sensor perturbation checks;
- duplicate and near-duplicate detection;
- group split and leakage audit;
- class/condition coverage and UNKNOWN accounting;
- integrity verification of all files and manifests.

Synthetic data establish controlled method behaviour only. They do not establish real-world performance or physical validity.

## 6. Methods

### 6.1 Proposed method

The proposed method follows the mathematical and observation model in Section 3. It must be implemented as a reproducible pipeline with explicit preprocessing, feature definitions, model architecture or estimator, hyperparameters, training objective, calibration method and inference-time validity checks. All fitting and preprocessing statistics are learned from training data only. Model selection is performed on validation data. The test set remains sealed until the configuration, code revision and analysis plan are frozen.

### 6.2 Baselines

The prespecified baseline family is: IMU threshold rules, finite-state machine, single-stream temporal classifier and late-fusion temporal baseline.

All baselines must use the same eligible records, group splits, target definitions, input availability and comparable tuning budget. Report both strong classical baselines and any learned method admitted after rights and provenance screening. If a baseline cannot be implemented fairly, document the reason and do not silently omit it.

### 6.3 Ablation studies

The following controlled ablations are required: IMU vs IMU+wheel/contact; synchronous vs asynchronous; event duration; impact/noise; missing sensor; temporal model vs rule state machine.

Ablations must isolate one factor at a time where possible. Interactions should be evaluated using a prespecified factorial design rather than post-hoc selection. Report all planned ablations, including null or adverse outcomes.

### 6.4 Negative controls

Negative controls must test whether the model responds to nuisance signals, impossible or non-identifiable conditions, absent target events and deliberately corrupted sensor inputs. The topic-specific controls include: [freeze exact cases and expected UNKNOWN/negative outputs before evaluation]. A deliberately future-leaking or target-derived feature may be used only as a pipeline diagnostic and must never enter the valid model.

## 7. Experimental design

### 7.1 Data partitions and leakage prevention

Group key: Hold out trajectory templates, surface conditions, luggage mass/geometry parameters and random seeds; all windows from one trajectory remain together.

All correlated frames, views, crops, temporal windows and derived representations from one independent group must remain in a single partition. Freeze and hash the split manifest before fitting. Audit duplicate assets, shared latent state, simulator seed shortcuts, filenames, timestamps, target-derived metadata, future information, preprocessing leakage and temporal-window crossings. Report the number of independent groups, not only the number of frames or rows.

### 7.2 OOD and robustness evaluation

Evaluate held-out scene/parameter families and controlled shifts that were not used for training or threshold selection. Include relevant sensor noise, bias, drift, calibration perturbation, timestamp error, dropout and missing-modality conditions. Report results by shift type and severity, including worst-condition performance. Do not claim generalisation beyond tested conditions.

### 7.3 Uncertainty and abstention

Report calibration (e.g., Brier score and expected calibration error where appropriate), risk–coverage curves, coverage at prespecified risk, UNKNOWN frequency and error conditional on acceptance. Define the cost of false-safe or false-confident outputs before evaluation. A system that abstains more often must report both its coverage and its selective performance.

### 7.4 Statistical analysis

The independent unit is the held-out group, not an individual correlated frame. Use paired comparisons on the same groups. Report point estimates, confidence intervals, effect sizes and all seed-level outcomes. Choose statistical tests based on the endpoint distribution and independent-unit structure; check assumptions and correct for multiple comparisons where applicable. Sample size and power rationale remain **TBD** until variance assumptions and a practical-effect threshold are justified. Do not select the test or threshold after inspecting test results.

## 8. Results

**No empirical results are available in this manuscript version.** The tables below are preregistered reporting templates and must be populated only by completed, reproducible runs.

### 8.1 Primary comparison

| Method | Primary endpoint | Secondary endpoint | Calibration | UNKNOWN / coverage | 95% CI |
|---|---:|---:|---:|---:|---:|
| Strongest classical baseline | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| Proposed method | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |

### 8.2 Robustness, ablation and failure analysis

| Condition / ablation | Independent groups | Metric | Estimate and CI | Failure/UNKNOWN analysis |
|---|---:|---|---|---|
| Nominal held-out | NOT RUN | Pending | NOT RUN | Pending |
| OOD condition 1 | NOT RUN | Pending | NOT RUN | Pending |
| Sensor fault / nuisance | NOT RUN | Pending | NOT RUN | Pending |
| Key component removed | NOT RUN | Pending | NOT RUN | Pending |
| Negative control | NOT RUN | Pending | NOT RUN | Pending |

No performance numbers, confidence intervals or significance claims may be inserted until logs and artifacts exist.

## 9. Discussion framework

The final discussion must answer the primary RQ using the prespecified endpoint and confidence interval; distinguish statistical from practical significance; compare the proposed method with the closest verified prior work; explain calibration, failure and UNKNOWN behaviour; and interpret negative controls and OOD results. It must explicitly state which hypotheses were supported, unsupported or inconclusive. If synthetic results are the only evidence, the discussion must say so and avoid sim-to-real or product-performance claims.

The contribution is only established if the final results demonstrate a reproducible improvement over fair baselines, survive leakage and negative-control audits, and support the claim-level distinction from prior work. A working generator or passing software tests alone is not a scientific contribution.

## 10. Limitations and validity threats

1. **Synthetic-to-physical gap:** a simulator may omit material, environmental, hardware and human factors. Results must be restricted to the simulated envelope.
2. **Parameter uncertainty:** assumed parameters may bias generated distributions and conclusions. Sensitivity analysis and provenance are mandatory.
3. **Ground-truth dependence:** deterministic labels are valid only when their rules and observability assumptions hold. Invalid states must be UNKNOWN.
4. **Distribution and leakage:** generator shortcuts can inflate results. Group splits, negative controls and latent-state audits are required.
5. **Baseline fairness:** differences in inputs, tuning budget or model rights can invalidate comparisons.
6. **External validity:** no claims beyond tested environments, devices, parameter ranges or operating conditions.
7. **Novelty uncertainty:** novelty remains uncleared until a systematic literature and, where relevant, patent review is complete.

## 11. Reproducibility, ethics and data governance

The release package must include source code, immutable configuration, environment specification, exact commands, logs, seeds, split manifest, data/model identifiers, SHA-256 checksums, label-rule version, evaluation scripts and a machine-readable results summary. Only assets with file-level rights for the intended use may be admitted. Commercial-use and AI-training rights, privacy, provenance, origin/control restrictions and redistribution obligations must be checked separately. Do not use a dataset merely because it is publicly downloadable. No personal identity or sensitive inference is part of the approved scope.

## 12. Conclusion

This manuscript specifies a bounded, testable, synthetic-first study of Luggage Handling-Event Reconstruction from Multimodal Sensor Data. It defines a topic-specific research question, mathematical and observation model, deterministic ground-truth strategy, fair baselines, group-disjoint experiments, robustness checks and uncertainty-aware reporting. It does **not** yet establish empirical superiority, physical validity or Q1 novelty. Those conclusions depend on the completed experiments and verified literature review described above.

## Declarations

- **Funding:** No external funding is asserted. Confirm the final funding statement before submission.
- **Conflicts of interest:** To be completed by all authors.
- **Author contributions:** To be completed and approved by all authors.
- **Data availability:** Synthetic data and code availability statement pending actual generation, rights review and release decision.
- **Code availability:** Repository and immutable release identifier to be inserted after versioning.
- **Ethics:** No human-subject data are included in this proposed synthetic-only design. Reassess if physical or human-associated data are introduced.
- **Use of AI tools:** Disclose AI-assisted drafting and any AI-assisted research or coding in accordance with the target journal's current policy; authors remain responsible for all claims and references.

## References

Verified literature seeds checked during the initial search; not an exhaustive bibliography. Verify complete metadata and claim support before submission.

- Junker et al. (2008). *Pattern Recognition*, 41(6), 2010–2024. https://doi.org/10.1016/j.patcog.2007.11.016
- *Classifying diverse manual material handling tasks using a single wearable sensor* (2021). *Applied Ergonomics*, 93, 103386. https://doi.org/10.1016/j.apergo.2021.103386
- Niemann et al. (2022). *Sensors*, 22(1), 134. https://doi.org/10.3390/s22010134

## Submission checklist

- [ ] Canonical title, product, ID and scope checked against registry.
- [ ] Systematic literature review completed; closest-work table and novelty claim supported.
- [ ] Patent/claim review completed where required; N01 and N02 gates resolved.
- [ ] Mathematical parameters and operating envelope sourced and frozen.
- [ ] Synthetic generator executed; data and manifests hashed.
- [ ] Ground-truth invariants and independent recomputation passed.
- [ ] Dataset rights, privacy and provenance approved at file level.
- [ ] Baselines, ablations, negative controls and OOD runs completed.
- [ ] Statistical analysis plan frozen; independent rerun completed.
- [ ] Results, figures, error analysis and limitations populated from logs.
- [ ] All citations and DOI metadata verified.
- [ ] Target journal scope, current Q1 category/quartile and indexing verified.
- [ ] $0 APC, $0 submission fee and no mandatory page/publication charges verified for the exact route.
- [ ] Journal formatting, declarations, authorship approvals and cover letter completed.

**Current decision:** HOLD — substantive manuscript draft, not ready to submit.


## 13. Executable experimental specification (v0.2)

**Status:** PROTOCOL SPECIFICATION — NOT EXECUTED. The following matrix makes the planned study operational; it is not a report of generated data or completed experiments.

### 13.1 Experimental unit and controlled factors
- **Experimental unit:** luggage handling episode / rigid-body motion segment.
- **Factors to parameterize and record:** carry/roll/lift/tilt/place/drop/impact states as explicitly defined; wheel and handle configuration; surface roughness; speed; orientation; sensor mounting; sampling rate; bias/noise; vibration.
- Freeze parameter ranges only after sourcing the operating envelope or documenting a justified simulator envelope. Store units, distribution, seed, simulator version and parameter provenance. Do not silently choose convenient ranges after inspecting test outcomes.

### 13.2 Deterministic ground-truth contract
rigid-body pose, velocity, angular rate, contact and event state from simulator kinematics/physics and deterministic event rules. No human activity labels or model-generated pseudo-labels. Every sample must carry a stable scenario ID, group ID, seed, simulator/configuration version, native-unit state variables, validity flags and a label-rule version. Recompute labels independently from saved state; assert physical/geometric invariants and reject inconsistent samples. Keep synthetic truth distinct from any later physical reference measurements.

### 13.3 Baseline and comparison matrix
threshold state machine; time/frequency features plus SVM; change-point/event segmentation; IMU-only temporal model; proposed physics-constrained event sequence model. Tune every learned baseline on the same development partition and budget; report preprocessing, feature extraction, parameter count where applicable and runtime environment. No test-set tuning or future information is permitted.

### 13.4 Endpoints and reporting
- **Primary endpoints:** event macro-F1; segment boundary tolerance metrics; event-time error; sequence edit distance; false events per hour; calibration/UNKNOWN.
- Report denominators, missing/invalid cases, per-condition strata and uncertainty intervals. Define all units and thresholds before the confirmatory run. Report both aggregate and worst-group results; do not hide failures in a single mean.
- **Ablations:** remove gravity compensation; remove angular-rate channel; remove contact/wheel state; remove temporal constraints; vary window length.
- **Out-of-distribution and fault tests:** unseen luggage geometry, payload, wheel/handle setup, floor material, sensor mounting and combined event sequences; HOLD novelty pending claim/patent review. Keep OOD conditions out of model selection; document severity levels and whether adaptation is allowed.

### 13.5 Split, leakage and statistical controls
Partition by complete independent groups (scene/object/trajectory/room/run as appropriate), not random frames or windows. No shared base geometry, seed-derived scene, trajectory, physical object, room, or overlapping temporal segment may cross train/development/test. Publish split manifests and hashes. Use development data only for model selection and calibration; freeze the model, thresholds and analysis before the final test. Use paired comparisons on matched groups, report effect sizes and confidence intervals, correct for multiple primary comparisons, and include all preregistered runs. Determine sample size by simulation-based power/precision analysis using a stated smallest effect of practical interest; do not invent a convenient sample count.

### 13.6 Required negative controls and integrity checks
1. Label-permutation control must collapse performance toward chance or the appropriate null baseline.
2. Metadata-only and nuisance-only controls must expose shortcut leakage.
3. Group-ID/seed prediction audit must not reveal split leakage.
4. Ground-truth recomputation must match stored labels exactly within declared numerical tolerances.
5. Missing, corrupted, clipped and out-of-envelope inputs must trigger the defined invalid/UNKNOWN pathway rather than confident unsupported outputs.
6. Re-run from a clean environment using immutable manifests; record software versions, commands, seeds, hashes, hardware and failures.

### 13.7 Results and claim gate
All result cells remain **NOT RUN** until raw outputs, manifests and analysis scripts exist. Synthetic performance supports only claims within the declared simulator envelope. Any claim about physical-world effectiveness requires separately approved real data or physical experiments and an explicit transfer evaluation. A topic remains HOLD if closest-work differentiation, rights, patent review (where relevant), or independent reproduction is unresolved.


## 13. Topic-specific executable protocol (v0.2)

**Status: SPECIFIED — NOT EXECUTED.** The shared protocol, statistical controls and integrity gates are in [EXECUTABLE_EXPERIMENTAL_SPECIFICATION_v0.2.md](./EXECUTABLE_EXPERIMENTAL_SPECIFICATION_v0.2.md).

- **Experimental unit:** Rigid-body luggage handling episode.
- **Controlled factors:** Carry/roll/lift/tilt/place/impact states, wheel/handle configuration, surface, speed, orientation, sensor mounting, sampling rate, bias/noise and vibration.
- **Deterministic ground truth:** Rigid-body pose/velocity/angular rate/contact and event state from simulator kinematics/physics; no human activity labels or pseudo-labels.
- **Prespecified primary endpoints:** Event macro-F1, segment-boundary tolerance, event-time error, sequence edit distance, false events/hour and calibration/UNKNOWN.
- **Baseline set:** Threshold state machine; IMU features+SVM; change-point segmentation; IMU temporal model; proposed physics-constrained sequence model.
- **Ablations and OOD:** Remove gravity compensation/angular rate/contact/temporal constraints; hold out luggage geometry, payload, wheel/handle setup, floor and mounting. Novelty/patent gate remains HOLD.

Freeze parameter ranges from sourced operating envelopes before confirmatory runs. Split by independent groups, never random adjacent frames. Report per-condition and worst-group results, uncertainty intervals, calibration, abstention/UNKNOWN and all invalid cases. Sample size must follow simulation-based power/precision analysis; no arbitrary sample count. All results remain NOT RUN until raw outputs, manifests, code and independent rerun exist. Synthetic conclusions are limited to the declared simulator envelope.

## PUI89 360° Engineering integration — supplementary experiment overlay (PROPOSED; NOT RUN)

This section applies the existing PUI89 360° Engineering lifecycle and hard gates to this canonical manuscript. It is an overlay on the existing research question—not a new topic, a scope expansion, or permission to weaken the primary scientific objective. The governing standard is [PUI89 360° Engineering Standard](https://github.com/Pui89/PUI89-MOS/pull/535) (draft); research implementation is tracked in [Research PR #403](https://github.com/Pui89/PUI89-Research/pull/403) (draft).

### Zero-regression and non-compensable gates
- Preserve every prespecified primary task-quality endpoint. Candidate changes must demonstrate **zero regression** against the strongest fair, prespecified reference under matched conditions; use paired independent-group comparisons and a prespecified one-sided confidence interval that rules out degradation. No positive regression margin is allowed. If evidence cannot rule out degradation, status is **HOLD**.
- Safety, cybersecurity, privacy and reliability are hard gates; gains in accuracy, speed, cost or energy cannot compensate for a failed hard gate.
- Freeze the independent experimental unit, group-disjoint split, baseline/tuning budget, sample-size rationale, statistical analysis and acceptance thresholds before opening the sealed test set. Report effect sizes, confidence intervals, worst-stratum performance and all failures; no selective reporting.
- Keep synthetic, simulated, bench and physical evidence separate. Synthetic or simulated success is not physical validation, certification, product readiness or permission for real-world operation.
- Continue to exclude human annotation, manual label correction, pseudo-labels and AI-prediction-derived ground truth. Use only approved deterministic/physical/sensor/metadata authorities; emit UNKNOWN when evidence is insufficient.

### Topic-specific robustness and fault overlay
- Vary drop/impact severity, orientation, payload, case wear and mounting; inject IMU bias/drift/dropout and timestamp errors. Evaluate event confusion, event-time error, false events, UNKNOWN coverage and generalization to held-out objects/scenarios. Test whether motion traces leak travel/occupancy patterns and whether modular sensor replacement changes calibration.

### Resource and energy efficiency endpoints
Energy per monitored hour, p95/p99 event latency, memory/storage growth and calibration/recommissioning time.

Measure resource efficiency only at matched task quality, hardware, runtime, workload and environmental conditions. Any efficiency optimization that fails the zero-regression or a hard safety/security/privacy/reliability gate is rejected or held.

### Evidence status
- Overlay status: PROPOSED / NOT RUN.
- No new data acquisition, training, experiment, statistical result, physical test, certification, novelty clearance or publication claim is made by this section.
- Execution remains blocked until applicable data/model rights, provenance, SHA-256, privacy/origin controls, protocol freeze and independent verification gates pass.
