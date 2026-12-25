# S01 Full-Paper Manuscript Draft v0.1

**Canonical topic:** S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation  
**Product:** PUI89 Sentinel All-Terrain Inspection Robot Dog  
**Manuscript status:** WORKING DRAFT — NOT SUBMISSION READY  
**Evidence status:** Canonical scope and preliminary literature leads are DOCUMENTED. Robot model, terrain generator, simulator configuration, datasets, implementation, training, tests and physical validation are NOT YET VERIFIED.  
**Version date:** 26 December 2026  
**Author details:** [Author names, affiliations, corresponding-author details and contributions to be completed by the human author.]  
**Target journal:** NOT SELECTED. Current scope, category/quartile, licence and all mandatory charges must be verified before submission.

> **Research-integrity notice.** This document specifies a research study and its evidence requirements. It reports no completed experiments, numerical results, validated robot capability or field traversal. No universal terrain-safe label is claimed. All simulation outcomes are conditional on the declared robot geometry, gait/controller, payload, contact model, sensor configuration and operating envelope. Do not submit until the evidence gates are closed.

---

## Title

**Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation for a Quadruped Inspection Platform: A Synthetic-First Physics-Based Evaluation Protocol**

## Abstract

Terrain traversability for a quadruped robot is not an intrinsic property of terrain alone. The outcome depends on the robot's geometry, gait and controller, payload, clearance, contact mechanics, sensing and operating envelope. A terrain patch that is passable for one configuration may be unsafe or infeasible for another. This paper defines a synthetic-first evaluation framework for estimating terrain properties and robot-conditioned traversability while explicitly representing uncertainty and insufficient evidence. Procedural terrain meshes and height maps are to vary slope, roughness, steps, gaps, loose or deformable surfaces, wetness proxies and obstacles. A declared quadruped model and gait/controller are evaluated in a physics simulator. Automatic reference labels are derived from terrain geometry, robot configuration, contact/support state and predeclared simulator outcome rules—not from learned predictions, manual labels or image appearance alone. The study compares geometric threshold and clearance baselines, support-polygon checks, contact-aware features and classical prediction models. It evaluates traversability classification, false-safe decisions, simulated route/step outcomes, calibration and UNKNOWN coverage across held-out terrain and robot-configuration combinations. Stress tests include payload, gait, friction/contact parameters, sensor dropout and model mismatch. Prior work already addresses quadruped traversability maps on soft uneven terrain, policy-dependent traversability, multi-cost prediction and risk-aware terrain mapping. Therefore, this draft makes no novelty claim. Its testable question is whether an explicitly robot-conditioned, physics-referenced estimate with calibrated uncertainty and abstention offers a more reliable risk description than geometry-only baselines within a declared simulation envelope. No simulator, dataset, trained model, result or physical traversal test is currently verified. The manuscript is a working study design, not an empirical report.

**Keywords:** quadruped robot; terrain traversability; legged locomotion; robot-conditioned perception; contact mechanics; support polygon; uncertainty estimation; synthetic data; physics simulation; abstention

---

## 1. Introduction

### 1.1 Motivation

Quadruped robots can negotiate terrain that is difficult for wheeled platforms, but their mobility does not make every terrain patch traversable. Local slope and height variation matter, yet they are not sufficient to determine whether a particular robot can cross a region. The outcome also depends on foot size and placement, leg reach, body clearance, stance configuration, gait timing, payload, friction, compliance, contact dynamics and the controller's limits.

A geometric map can describe a surface, but a traversability estimate must relate that surface to a declared robot and locomotion policy. A steep but uniform ramp may be feasible for one robot configuration and infeasible for another. A visually smooth surface may conceal low support strength or deformability. Conversely, a rough surface may remain passable when footholds and support margins are adequate. Perception must therefore avoid treating terrain appearance or a single terrain class as a universal safety label.

### 1.2 Scope and task definition

This topic studies terrain-property estimation and traversability assessment conditional on:
- a declared quadruped geometry and mass/inertia configuration;
- a declared gait and locomotion controller;
- a declared payload and centre-of-mass envelope;
- a declared foot/contact model and terrain interaction parameters;
- a declared sensor suite, calibration and operating envelope.

The primary output is a spatial or candidate-patch estimate comprising terrain descriptors, a robot-conditioned traversability estimate, uncertainty and an explicit UNKNOWN/abstain state when evidence or model validity is insufficient.

This is a perception and assessment study. It does not develop or certify a universal locomotion controller, autonomous recovery authority, certified safety function, military capability or field-ready robot. Simulation outcomes do not prove physical terrain safety.

### 1.3 Research questions

- **RQ1:** How accurately can terrain geometry and robot configuration predict simulated traversal outcomes for a fixed quadruped geometry, gait/controller and operating envelope?
- **RQ2:** How much does conditioning the estimate on robot geometry, gait, payload and clearance improve prediction over terrain-only or generic geometric baselines?
- **RQ3:** Does adding contact/support-state evidence improve assessment on soft, deformable, low-friction or discontinuous terrain compared with geometry-only features?
- **RQ4:** Are predicted uncertainty estimates calibrated across held-out terrain families and robot configurations?
- **RQ5:** Can an abstention rule reduce false-safe decisions under sensor dropout, contact ambiguity and out-of-envelope conditions, while making its coverage cost explicit?

### 1.4 Hypotheses

- **H1:** Robot-conditioned features will predict simulator traversal outcomes more accurately than terrain-only geometric thresholds when gait, payload or robot clearance varies.
- **H2:** Contact/support-state features will improve discrimination on terrain conditions where surface geometry alone is insufficient, subject to the validity of the simulator contact model.
- **H3:** Prediction uncertainty will increase under held-out terrain parameters, sensor degradation and robot configurations outside the calibration envelope.
- **H4:** An uncertainty- and validity-aware abstention rule will reduce the false-safe rate among accepted predictions compared with forced binary classification, at a measurable reduction in coverage.
- **H5:** Any advantage measured in simulation may not transfer to physical terrain without independent instrumented validation.

These hypotheses are proposed tests. Define thresholds, minimum effect sizes, confidence levels, statistical units and acceptance criteria before running the locked test.

### 1.5 Intended contributions

1. A reproducible synthetic terrain and quadruped evaluation protocol with explicit robot, gait, payload and contact assumptions.
2. Automatic simulator-derived reference outcomes that separate terrain properties, robot state and traversal result.
3. A comparison between terrain-only geometric baselines and robot-conditioned/contact-aware assessment.
4. An uncertainty and UNKNOWN protocol reporting false-safe risk and coverage jointly.
5. A grouped evaluation and stress-test design for unseen terrain and robot-configuration combinations.

These are intended contributions only. Their novelty and empirical value remain unestablished.

---

## 2. Related Work and Prior-Art Position

### 2.1 Quadruped traversability maps on soft uneven terrain

Kang et al. (2023) studied state estimation and traversability-map construction for a quadruped on soft uneven terrain. Their terrain representation includes inclination, roughness, height and stiffness; their state-estimation approach fuses IMU, laser, camera and leg odometry, and explicitly considers foot slippage. They report simulation and experimental verification. This is direct prior art for quadruped traversability mapping with terrain and contact-related factors. A broad claim that S01 is the first to combine terrain geometry and robot-aware traversability would be untenable.

### 2.2 Risk-aware and uncertainty-aware terrain estimation

TRIP (2024) presents terrain traversability mapping with risk-aware prediction for quadruped navigation, including terrain reconstruction under sparse observations and multi-modal traversability risks. EVORA (2023) studies uncertainty-aware traction estimation and risk-aware off-road planning, with aleatoric and epistemic uncertainty. These works make uncertainty and risk-aware traversability established research directions.

### 2.3 Multiple-cost and policy-dependent traversability

A 2024 IEEE Access paper proposes multiple-cost traversability prediction for quadruped robots in random terrains using simulator-derived samples and noisy exteroceptive observations. Recent work on policy-dependent traversability explicitly notes that different locomotion policies have different contact strategies and dynamic limits. These are close methodological overlaps with robot-conditioned terrain assessment. The precise distinction, if any, must be established through a claim-level comparison of robot parameterization, label semantics, uncertainty, test splits and out-of-envelope abstention.

### 2.4 Physical interaction and terrain properties

Work on digital-double terrain anomaly perception uses discrepancies between simulated and real robot measurements to infer terrain collapsibility, illustrating that visual geometry alone may not reveal soft or deformable ground. Other legged-robot studies use ground reaction forces or foothold interactions to avoid low-traversability regions. These findings support separating visible geometric descriptors from contact-derived physical evidence.

### 2.5 Preliminary gap statement

The initial discovery set already contains:
- quadruped traversability maps on soft uneven terrain;
- robot-state estimation incorporating foot slip;
- risk-aware traversability mapping;
- uncertainty-aware traction estimation;
- multi-cost prediction from simulator data;
- policy-dependent traversability;
- physical interaction/digital-double approaches to terrain collapsibility.

Accordingly, S01 cannot claim novelty based merely on robot-conditioned traversability, simulator-derived labels, uncertainty, contact sensing or soft-terrain assessment in isolation. A possible research distinction to investigate is a tightly bounded evaluation protocol that jointly (i) freezes robot/gait/payload/contact envelopes, (ii) separates terrain-property truth from robot-specific traversal outcomes, (iii) tests cross-configuration generalization, and (iv) measures calibrated false-safe risk with abstention. This is a candidate comparison, not an established gap or novelty claim.

---

## 3. Materials and Methods

### 3.1 Study design and evidence stages

The proposed sequence is:
1. Freeze the robot model, geometry, mass/inertia, payload range, gait/controller and contact assumptions.
2. Freeze the terrain descriptor schema and operational definition of a traversal episode's success/failure.
3. Select and version a local physics simulator and validate basic contact and locomotion behavior.
4. Generate procedural terrain scenes with known geometry and parameter provenance.
5. Run declared robot/controller episodes and record simulator state, contacts, support and failure events.
6. Validate deterministic label rules and simulator numerical stability.
7. Create grouped training, validation, locked-test and stress-test partitions.
8. Implement geometric baselines before learned models.
9. Calibrate uncertainty and abstention thresholds on validation data only.
10. Evaluate once on the locked test set and report false-safe events, failures and resource use.
11. Treat physical traversal as a separate future evidence stage requiring instrumented tests and safety review.

### 3.2 Robot and operating-envelope definition

**Status: DESIGN DECISION REQUIRED — no robot configuration is yet verified in this manuscript.**

A robot configuration must be recorded as a versioned parameter vector:

[
	heta_R = {G, m, I, q_{min},q_{max}, l, f, c, P}
]

where:
- (G): collision/visual geometry and foot geometry;
- (m): total mass and component mass distribution;
- (I): inertia tensor and centre of mass;
- (q_{min},q_{max}): joint limits;
- (l): link dimensions;
- (f): declared foot/contact properties;
- (c): clearance and body envelope;
- (P): payload and payload centre-of-mass range.

The gait/controller must be specified independently by version, control frequency, nominal speed, step/stride parameters, stance/swing schedule, body-height and attitude limits, joint/torque/velocity limits and termination conditions. If multiple gaits are included, they are separate policy conditions, not interchangeable labels.

The operating envelope must specify allowable terrain parameter ranges, initial state, commanded speed, payload, sensor availability and simulator assumptions. Any test outside this envelope is out-of-distribution and must not be assigned an ordinary in-envelope traversability label without an explicit OOD policy.

### 3.3 Terrain parameterization

Procedural terrain should include controlled combinations of:
- slope and cross-slope;
- surface roughness and height variation at multiple spatial scales;
- isolated steps, ledges, gaps and discontinuities;
- obstacle height, spacing and density;
- loose granular surfaces represented by a declared contact model;
- compliant/deformable patches with specified stiffness/damping assumptions;
- low-friction or wetness-proxy surfaces represented by friction parameters;
- mixed terrain transitions and partial foothold support.

The terrain generator must save mesh/height-map data, spatial resolution, material/contact parameters, random seed, terrain-family ID, geometry version, simulator version and configuration hash. Do not label a terrain “wet”, “muddy” or “loose” from visual texture alone; use the actual declared physical parameterization. A visual material is not a substitute for contact physics.

Terrain families and parameter ranges must be fixed before generation. No generated sample count or parameter range is claimed here because the generator has not been executed or verified.

### 3.4 Physics simulation and automatic ground truth

The selected simulator must expose:
- terrain geometry and material/contact parameters;
- robot rigid-body state and joint state;
- foot contact locations, contact forces/impulses and slip;
- body pose, velocity and acceleration;
- commanded and actual motion;
- controller state and constraint violations;
- collision, fall, stuck and termination events.

The automatic reference outcome must be defined by deterministic rules using simulator state and declared thresholds. Candidate outcome variables include:
- completion of a predeclared terrain segment or step sequence;
- fall/body-ground collision event;
- sustained loss of required support;
- joint/torque/velocity limit violation;
- excessive body attitude or clearance violation;
- excessive slip or failure to make progress within a declared time/distance budget.

Thresholds must be robot- and controller-specific and justified before test evaluation. The study must not silently collapse different failure mechanisms into a single label without retaining event-level outcomes.

**Separate reference layers:**
1. **Terrain-property truth:** slope, roughness, step height, gap width, obstacle geometry, friction/contact parameters and deformability assumptions.
2. **Robot state truth:** body/joint state, foot positions, contact/support state and constraint margins.
3. **Episode outcome truth:** deterministic success/failure/indeterminate event rules for a specific robot/controller/configuration.
4. **Sensor observation:** noisy, partial exteroceptive/proprioceptive inputs available to the estimator.
5. **Prediction:** estimated terrain properties, traversal probability/risk and uncertainty.

The model must not receive simulator oracle states or future contact outcomes as input. Oracle variables are reserved for automatic labels, diagnostics and evaluation. Current and past measured contact signals may be model inputs only when the deployed sensor design explicitly includes them.

### 3.5 Traversability semantics

Traversability is conditional, not universal. For a terrain patch (T_j), robot configuration (	heta_R), gait/controller (pi) and operating envelope (E), the target is:

[
P(Y_j = 	ext{traversable}mid T_j,	heta_R,pi,E,mathcal{O}_j)
]

where (mathcal{O}_j) denotes available observations. The label refers only to the predeclared simulated episode protocol. It does not mean that the terrain is safe for every robot, every gait, a human, or real-world deployment.

Use at least three output states:
- **SUPPORTED-TRAVERSABLE:** sufficient evidence supports the declared simulated traversal criterion;
- **SUPPORTED-NONTRAVERSABLE:** sufficient evidence supports a declared failure criterion;
- **UNKNOWN:** evidence is insufficient, sensor validity fails, simulator/model validity is outside its envelope, or the result is ambiguous.

An episode terminated by a simulator crash, numerical instability or unrelated software error must be marked invalid/indeterminate, not automatically nontraversable. The reason for every UNKNOWN or invalid sample must be recorded.

### 3.6 Robot-conditioned feature design

Candidate input features:
- local slope, cross-slope, roughness and multi-scale height variation;
- step height and gap width relative to leg length and foot dimensions;
- obstacle height and spacing relative to body/leg envelope;
- local support-area geometry and candidate foothold area;
- estimated friction/compliance indicators only where sensor evidence supports them;
- robot geometry ratios, body clearance and payload;
- gait/controller identifier and declared operating parameters;
- current/past contact state, support margin and slip indicators when available;
- sensor quality, map coverage and uncertainty.

Normalize geometric quantities by declared robot dimensions where appropriate, but preserve physical units in the data and reporting. Do not feed future foot contacts or future episode outcome into the estimator.

### 3.7 Baselines

Implement, in order:

1. **Geometric threshold baseline:** fixed slope, step-height, gap-width and obstacle-clearance thresholds relative to the declared robot dimensions.
2. **Support-polygon/foothold baseline:** geometric support and stability checks using current/candidate support contacts and a declared quasi-static assumption. State clearly when dynamic gait invalidates this approximation.
3. **Terrain-only classical model:** logistic regression, decision tree or Random Forest using terrain descriptors but excluding robot/gait conditioning.
4. **Robot-conditioned classical model:** the same model family with robot, gait, payload and clearance parameters included.
5. **Contact-aware model:** add current/past contact, slip and support-state features where the intended sensor configuration provides them.
6. **Optional compact learned estimator:** only if baselines justify it and the code, weights, dependencies and licences pass the rights gate. No pretrained model is mandatory.

Use identical train/test groups and disclose feature availability for every baseline. A baseline with privileged simulator state must be identified as an oracle upper bound and never compared as if it were deployable.

### 3.8 Uncertainty estimation and abstention

The estimator should output a calibrated probability or risk score and an uncertainty measure. Candidate methods include calibrated logistic/Random Forest probabilities, bootstrap ensembles or a compact probabilistic model. Select and freeze one approach on validation data; do not select based on locked-test performance.

Uncertainty must reflect at least:
- observation quality and missing data;
- epistemic uncertainty under held-out terrain/robot configurations;
- ambiguity between terrain-property evidence and robot-specific outcome;
- simulator validity limitations where detectable.

Calibration can be assessed with Brier score, log loss, reliability diagrams and expected calibration error, with known limitations of each metric. Report confidence intervals and class/condition stratification. A single confidence score is not sufficient evidence of calibrated uncertainty.

An abstention policy should return UNKNOWN when:
- sensor coverage/calibration is below a predeclared validity threshold;
- input configuration lies outside the declared robot/gait/payload envelope;
- terrain descriptors are outside training/calibration support;
- modalities conflict or support/contact evidence is contradictory;
- uncertainty exceeds a validation-selected threshold.

Thresholds must be selected only on validation data. Report risk–coverage curves and false-safe rate among accepted predictions. Abstention is not a safety certification and must never be described as proof that an accepted path is safe.

### 3.9 Dataset splits and leakage controls

Split by independent terrain seed/family, geometry layout, episode and robot-configuration group. All time windows, sensor streams, frames and patches from one episode must remain in one partition.

- **Training:** declared terrain and robot configuration groups for model fitting.
- **Validation:** separate seeds/configurations for model selection and calibration.
- **Locked test:** unseen terrain layouts and predeclared parameter combinations.
- **Stress test:** out-of-envelope payload, gait, friction, sensor dropout, calibration error and terrain transitions.

Where the purpose is cross-robot generalization, reserve complete robot configurations from training and validation. Where the purpose is within-robot evaluation, keep the robot fixed and state that limitation. Never claim generalization across robots from a single robot model.

Hash the split manifest and source configurations before training. Prevent leakage from terrain seed, simulator metadata, episode index, future contact state, controller termination flags or file ordering.

### 3.10 Metrics

**Terrain-property estimation**
- slope and cross-slope MAE/RMSE;
- roughness and height-map reconstruction error;
- step/gap/obstacle geometry error;
- friction/compliance parameter error only if these are observable and separately defined.

**Traversability assessment**
- macro-F1, balanced accuracy and per-class precision/recall;
- confusion matrix for traversable, nontraversable and UNKNOWN;
- false-safe rate: fraction of accepted traversable predictions that correspond to the declared simulated failure outcome;
- false-reject rate;
- episode/segment success prediction accuracy;
- calibration: Brier score, log loss, reliability and calibration error.

**Risk and abstention**
- risk–coverage curve and area under risk–coverage curve with formula declared;
- coverage and UNKNOWN rate by condition;
- false-safe rate among accepted predictions;
- error and calibration by terrain family, gait, payload and sensor quality.

**Simulation and resource reporting**
- route/step completion, falls, stuck events, contact/slip statistics and constraint violations;
- simulation wall-clock time, real-time factor, CPU/GPU, RAM and simulator version;
- failures and invalid runs.

Use independent episode or terrain-seed groups as the statistical unit. Do not treat highly correlated time steps as independent samples. Use a predeclared grouped bootstrap or other justified clustered confidence interval. Report all seeds, exclusions and failed simulation episodes.

### 3.11 Ablations

- terrain geometry only vs geometry plus robot configuration;
- generic terrain classifier vs gait/policy-conditioned estimator;
- support-polygon/foothold features on/off;
- contact/slip features on/off;
- payload and centre-of-mass features on/off;
- friction/compliance variation on/off;
- single-scale vs multi-scale terrain descriptors;
- sensor dropout/noise and map sparsity;
- fixed thresholds vs calibrated uncertainty and abstention;
- in-envelope vs held-out robot/gait/payload conditions;
- simulator contact parameter perturbation and model mismatch.

### 3.12 Negative controls

- shuffle robot-configuration labels to test whether the model actually uses conditioning;
- shuffle terrain-to-episode association;
- expose future contact/outcome fields in a controlled leakage test to confirm that the audit detects privileged information;
- evaluate on flat uniform terrain where simple geometric baselines should be strong;
- provide missing/invalid terrain maps and verify UNKNOWN behavior;
- test simulator numerical failures separately from physical traversal failures;
- randomize file ordering and metadata fields to detect shortcut learning.

Any unexpectedly strong negative-control performance triggers a leakage audit.

### 3.13 Simulation validity and physical validation boundary

Simulation is a controlled experimental environment, not a substitute for real terrain. Contact models for granular, wet, muddy or deformable surfaces may be approximate and sensitive to solver settings. The paper must report simulator model, integration step, solver/contact parameters and sensitivity analyses.

Physical validation, if pursued later, requires:
- a fully specified and inspected robot configuration;
- controlled, low-risk test surfaces and an approved test plan;
- independent measurement of terrain geometry and material/contact properties where feasible;
- calibrated IMU, joint/foot/contact and external measurement instrumentation;
- emergency stop, tether/containment or other risk controls appropriate to the robot;
- repeatable episodes and independently logged failure events;
- separate reporting from simulation results.

No dangerous terrain, flood, collapse, steep-slope or unbounded field test should be undertaken based on this manuscript. No physical traversal is claimed.

### 3.14 Software, assets and compute constraints

The intended pipeline is zero-cost, open-source and local-first. Candidate simulator and dependency choices must be screened for current maintenance, platform compatibility, licence and offline use before selection. Use CPU-compatible geometric baselines first; learned models are optional and must fit the available local hardware. Do not rely on paid APIs, paid cloud/GPU, paid datasets, hosted compute or mandatory online services. Record exact software versions and transitive dependency licences. No simulator runtime, performance or compatibility is claimed at this stage.

---

## 4. Results

**No S01 simulation, dataset generation, model training or evaluation has been run or verified for this manuscript. No numerical results are available.**

### 4.1 Robot and simulator configuration audit

| Item | Result | Evidence status |
|---|---|---|
| Robot geometry and mass/inertia | NOT RUN | NOT YET VERIFIED |
| Gait/controller configuration | NOT RUN | NOT YET VERIFIED |
| Payload and operating envelope | NOT RUN | NOT YET VERIFIED |
| Contact model and solver settings | NOT RUN | NOT YET VERIFIED |
| Terrain generator | NOT RUN | NOT YET VERIFIED |
| Simulator stability/unit tests | NOT RUN | NOT YET VERIFIED |
| Automatic label-rule audit | NOT RUN | NOT YET VERIFIED |

### 4.2 Terrain-property estimation

| Terrain variable | Metric | Result | Status |
|---|---|---:|---|
| Slope/cross-slope | MAE/RMSE | NOT RUN | NOT YET VERIFIED |
| Roughness | MAE/RMSE | NOT RUN | NOT YET VERIFIED |
| Step/gap geometry | MAE/RMSE | NOT RUN | NOT YET VERIFIED |
| Obstacle clearance | MAE/RMSE | NOT RUN | NOT YET VERIFIED |
| Friction/compliance proxy | Parameter error | NOT RUN | NOT YET VERIFIED |

### 4.3 Traversability assessment

| Method | Macro-F1 | False-safe rate | Calibration | Coverage | Status |
|---|---:|---:|---:|---:|---|
| Geometric thresholds | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT YET VERIFIED |
| Support-polygon/foothold checks | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT YET VERIFIED |
| Terrain-only classical model | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT YET VERIFIED |
| Robot-conditioned classical model | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT YET VERIFIED |
| Contact-aware model | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT YET VERIFIED |
| Optional learned estimator | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT YET VERIFIED |

### 4.4 Stress and uncertainty evaluation

| Condition | Required reporting | Status |
|---|---|---|
| Payload/centre-of-mass shift | Error, false-safe rate, calibration | NOT RUN |
| Gait/controller change | Cross-policy performance | NOT RUN |
| Friction/contact shift | Error and UNKNOWN coverage | NOT RUN |
| Soft/deformable terrain | Contact-model sensitivity | NOT RUN |
| Sensor dropout/noise | Performance and abstention | NOT RUN |
| Held-out terrain family | OOD risk and calibration | NOT RUN |
| Held-out robot configuration | Cross-configuration generalization | NOT RUN |
| Simulator numerical instability | Invalid-run accounting | NOT RUN |

No values may be filled from expected performance, literature-reported numbers, illustrative examples or AI-generated estimates.

---

## 5. Discussion Framework

### 5.1 Why robot conditioning matters

If robot-conditioned estimates outperform terrain-only baselines, the discussion must identify which robot parameters account for the improvement and under what operating conditions. If no improvement is found, that negative result must be reported. A robot-specific model may improve within-configuration performance while generalizing poorly to another gait or payload; the scope of any conclusion must match the split design.

### 5.2 Geometry versus contact evidence

Geometry is often observable before contact, whereas compliance, friction and collapsibility may require physical interaction or independent material measurements. The discussion must distinguish a terrain-property estimate from an outcome prediction. Contact signals can provide valuable evidence but are only available after or during interaction; they cannot be presented as pre-contact perception if they were measured after the robot stepped on the patch.

### 5.3 False-safe risk and abstention

Average classification accuracy is insufficient for a risk-sensitive assessment. False-safe predictions, tail failures, UNKNOWN coverage and calibration under distribution shift must be reported. An abstaining estimator may be more honest than a forced binary classifier, but it may also provide too little coverage. Both sides of this trade-off must be quantified.

### 5.4 Simulation-to-reality limitations

A successful simulated episode is conditional on the chosen physics model and controller. It does not prove real-world passability. Material contact, foot-ground interaction, sensor noise, actuator limits, structural compliance and controller implementation can differ from simulation. Claims must remain within the verified envelope.

### 5.5 Product and safety boundary

S01 is a research component for the PUI89 Sentinel All-Terrain Inspection Robot Dog. It does not establish that the robot has been built, that it can traverse any specified terrain, or that it is certified. It must not be used as sole authority for autonomous motion. Downstream motion planning, collision checking, independent sensing, hardware protection, emergency stop and system-level safety validation remain separate requirements.

---

## 6. Threats to Validity

1. **Robot-model validity:** geometry, mass, inertia, actuator limits and foot properties may not represent a physical platform.
2. **Controller dependence:** traversability labels change with gait, controller version and commanded speed.
3. **Contact-model validity:** friction, granular and deformable terrain simulation may be inaccurate.
4. **Label-definition bias:** deterministic success/failure thresholds may not represent all operational hazards.
5. **Observability limits:** friction or compliance may not be inferable from exteroceptive geometry alone.
6. **Leakage:** future contact states, termination flags or simulator metadata may leak episode outcomes.
7. **Split dependence:** random frame splits can inflate results; independent terrain and configuration groups are required.
8. **Uncertainty shift:** calibration on known terrain may fail on unseen materials, gaits or robot configurations.
9. **Compute constraints:** local hardware may limit simulator fidelity or learned-model size.
10. **Prior-art incompleteness:** the initial literature sample is not a systematic review or patent clearance.
11. **Simulation-to-reality gap:** simulation-only outcomes do not establish physical traversability or safety.

---

## 7. Conclusion

This manuscript defines a synthetic-first protocol for robot-conditioned quadruped terrain traversability assessment with uncertainty estimation. The protocol separates terrain properties, robot configuration, simulator contact/support state, sensor observations and episode outcomes. It compares geometric thresholds and support checks with terrain-only, robot-conditioned and contact-aware models, and evaluates false-safe risk, uncertainty calibration and UNKNOWN coverage under held-out terrain and configuration conditions. Prior art already covers quadruped traversability maps, soft-terrain estimation, risk-aware mapping, uncertainty-aware traction and policy-dependent prediction. Therefore, S01 remains a research candidate with novelty HOLD pending full-text and patent claim comparison. No simulator, generator, dataset, trained model, experiment or physical traversal is verified. The next gate is to freeze the Sentinel robot/gait/contact configuration and outcome definition, then complete claim-level prior-art screening before implementation.

---

## 8. Data, Code, Ethics and Declarations

### Data availability
No S01 dataset has been generated or released. Future synthetic data release is conditional on generator and simulator validation, asset/dependency licence review, reproducibility checks and provenance/hash records.

### Code availability
No S01 implementation is verified. The intended implementation is zero-cost and local-first. Add source revision, dependency manifest, simulator version, configuration hashes and reproducible commands after implementation.

### Funding
[To be completed by the human author. Do not imply funding that has not been received.]

### Conflicts of interest
[To be completed by the human author.]

### Author contributions
[To be completed by the human author according to the target journal's taxonomy.]

### Safety and ethics
The proposed computational study uses simulated robot and terrain states. Any later physical tests require an independent risk assessment, controlled low-risk conditions, emergency-stop provisions and documented approval appropriate to the test site. This manuscript does not authorize physical testing.

### Use of AI tools
[Disclose AI-assisted drafting, coding or analysis in accordance with the target journal's current policy. Human authors remain responsible for all claims, citations, code and results.]

---

## 9. References — Preliminary Screening Set

These are discovery leads, not a completed bibliography. Verify exact metadata, full text, peer-review status, corrections/retractions, version, licence and claim-level relevance before submission. Public availability does not imply permission to reuse text, figures, code or datasets.

1. Kang, P., Mu, X., Xu, W., and Xu, Y. (2023). “State estimation and traversability map construction method of a quadruped robot on soft uneven terrain.” *Journal of Field Robotics*, 40, 1130–1150. https://doi.org/10.1002/rob.22175
2. Oh, M., Yu, B., Nahrendra, I. M. A., Jang, S., Lee, H., Lee, D., Lee, S., Kim, Y., Christiansen, M. K., Lim, H., and Myung, H. (2024). “TRIP: Terrain Traversability Mapping With Risk-Aware Prediction for Enhanced Online Quadrupedal Robot Navigation.” arXiv:2411.17134. https://arxiv.org/abs/2411.17134
3. Cai, X., Ancha, S., Sharma, L., Osteen, P. R., Bucher, B., Phillips, S., Wang, J., Everett, M., Roy, N., and How, J. P. (2023). “EVORA: Deep Evidential Traversability Learning for Risk-Aware Off-Road Autonomy.” arXiv:2311.06234. https://arxiv.org/abs/2311.06234
4. Muhamad, F., Kim, J.-S., and Park, J.-H. (2024). “Robust Traversability Prediction Using Multiple Costs for Quadruped Robot in Random Terrains.” *IEEE Access*, 12, 32507–32517. https://doi.org/10.1109/ACCESS.2024.3371579
5. Vecchio, G., Palazzo, S., Guastella, D. C., Giordano, D., Muscato, G., et al. (2024). “Terrain traversability prediction through self-supervised learning and unsupervised domain adaptation on synthetic data.” *Autonomous Robots*, 48, article 4. https://doi.org/10.1007/s10514-024-10158-4
6. Haddeler, G., Palanivelu, H. P., Colonnier, F., Ng, Y. C., Adiwahono, A. H., Li, Z., Chew, C.-M., and Chuah, M. Y. M. (2023). “Real-time terrain anomaly perception for safe robot locomotion using a digital double framework.” *Robotics and Autonomous Systems*, 169, 104512. https://doi.org/10.1016/j.robot.2023.104512
7. Morlando, V., Cacace, J., and Ruggiero, F. (2023). “Online Feet Potential Fields for Quadruped Robots Navigation in Harsh Terrains.” *Robotics*, 12(3), 86. https://doi.org/10.3390/robotics12030086
8. “Learning Policy-Dependent Traversability for Terrain-Aware Quadruped Navigation.” IEEE publication record; full bibliographic metadata, publication date and DOI require verification before citation.
9. “Terrain-aware quadruped navigation using traversability-aware RGB-D and proprioceptive learning.” 2025 conference/journal manuscript lead; exact title, venue and metadata must be verified before citation.

---

## 10. Pre-Submission Evidence Gate

| Gate | Required evidence | Current status |
|---|---|---|
| Canonical scope | Exact S01 title, product and boundary match registry | DOCUMENTED |
| Robot configuration | Versioned geometry, mass/inertia, foot and payload envelope | NOT YET VERIFIED |
| Gait/controller | Frozen policy, limits, control settings and version | NOT YET VERIFIED |
| Terrain schema | Frozen terrain families, parameter ranges and units | NOT YET VERIFIED |
| Simulator | Selected version, licence, contact model and stability tests | NOT YET VERIFIED |
| Outcome definition | Deterministic success/failure/UNKNOWN rules | NOT YET VERIFIED |
| G1 literature review | Full-text screening and closest-work claim chart | HOLD |
| Patent review | Relevant families and claim-level comparison | NOT YET VERIFIED |
| Generator | Versioned procedural terrain code/config and reproducible run | NOT YET VERIFIED |
| Automatic GT | Geometry/contact/outcome label audit and leakage checks | NOT YET VERIFIED |
| Dataset | Provenance, grouped splits, hashes and leakage audit | NOT YET VERIFIED |
| Rights review | Per-file assets/dependencies and licence/commercial-use review | NOT YET VERIFIED |
| Baselines | Geometric, support, terrain-only and robot-conditioned methods | NOT YET VERIFIED |
| Uncertainty | Calibration, false-safe and risk–coverage evaluation | NOT YET VERIFIED |
| Experiments | Locked test, ablations, negative controls and statistics | NOT YET VERIFIED |
| Physical validation | Independent, controlled, instrumented tests | NOT YET VERIFIED |
| Journal selection | Current scope, quartile, licence and zero mandatory fees | NOT YET VERIFIED |
| Manuscript audit | Claim-to-evidence mapping, citation verification and author approval | NOT YET VERIFIED |

**Current decision:** S01 remains a research candidate with novelty HOLD. The manuscript is a working draft only. The next permissible step is to freeze the Sentinel robot/gait/contact configuration and traversal outcome contract, then complete claim-level prior-art screening before implementation.
