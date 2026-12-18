# PUI89 AI NOMAD N01 — Novelty Gate and Q1 Fast-Track Research Charter

**Date:** 19 December 2026  
**Canonical topic:** N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data  
**Product:** PUI89 AI NOMAD  
**Status:** PRELIMINARY NOVELTY SCREEN / CONDITIONAL HOLD. This document is a research plan and collision assessment, not a novelty clearance, implemented system, completed experiment or Q1 publication claim.

## 1. Executive decision

N01 remains the sole active AI NOMAD research topic. Its canonical ID, title and scope are unchanged.

The broad proposition "use an IMU to detect luggage movement, impacts or handling events" is **not sufficiently novel**. Existing work and patents already cover luggage-mounted inertial sensing, impact/movement measurements, baggage event tracking, mishandling/anomaly detection and event-sequence analysis.

The strongest candidate worth testing within the existing N01 scope is:

> **Payload- and orientation-robust reconstruction of temporally ordered luggage handling events from asynchronous inertial and contact signals, using contact-derived physical ground truth, explicit timestamp uncertainty and calibrated abstention.**

This is a *candidate contribution*, not an approved novelty claim. It must survive claim-level prior-art review and controlled experiments before the manuscript is framed as novel.

## 2. Preliminary prior-art collision screen

Search date: 19 December 2026. This is a targeted web/index screen, not a systematic review, legal opinion, exhaustive patent search or freedom-to-operate analysis.

| Prior work / record | Relevant overlap | Preliminary implication |
|---|---|---|
| WO2026006501A1, "Electronic tags for weighing objects" (published 2 Jan 2026) | Luggage-mounted inertial sensing; movement and impact readings; force/acceleration; estimating luggage mass | Strong collision for generic IMU/impact/mass claims. Do not claim these as novel. |
| CN119444018A, "A baggage transportation risk tracing method..." | Luggage posture, collision and position data using inertial sensors and location | Strong collision for generic sensor-based baggage impact/trajectory monitoring. |
| "Tracer: Taming Anomalous Events with CRFID Tags for Trajectory Management" (2013) | Accelerometer-enabled item trajectory, mishandling and abnormal-state detection in logistics | Collision for generic anomaly/mishandling detection and trajectory tracking. |
| CN120338729B, AI-based airport baggage abnormality claims | Time-ordered baggage-operation event sequences, temporal encoder and anomaly analysis | Collision for generic temporal event-sequence/anomaly modelling in baggage workflows. |
| US10014076B1 / US10777306B1, baggage data capture and event prediction | RFID/event attributes, machine learning and event prediction for baggage systems | Collision for generic baggage event prediction and event data pipelines. |
| 2025 smart suitcase design and implementation (DOI: 10.14801/jkiit.2025.23.11.89) | IMU heading, BLE following, lift detection and anti-theft response | Collision for generic smart-luggage IMU sensing and lift detection; not necessarily the N01 reconstruction task. |
| Airport baggage handling event-log / process-mining literature | Time-stamped baggage events and sequence reconstruction from scanner/location logs | Collision for event-log reconstruction at airport-system level; distinguish from object-level physical handling reconstruction. |

### Sources to audit at full text / claims level

- WO2026006501A1: https://patents.google.com/patent/WO2026006501A1/en
- CN119444018A: https://patents.google.com/patent/CN119444018A/en
- Tracer (2013): https://ideas.repec.org/a/sae/intdis/v9y2013i11p148353.html
- CN120338729B: https://patents.google.com/patent/CN120338729B/en
- US10014076B1: https://patents.google.com/patent/US10014076B1/en
- US10777306B1: https://patents.google.com/patent/US10777306B1/en
- Smart suitcase study (2025): https://doi.org/10.14801/jkiit.2025.23.11.89
- Airport baggage handling event-log research: https://pure.tue.nl/ws/portalfiles/portal/139934081/Final_Report_Ozge.Koroglu.pdf

**Preliminary decision:** HIGH COLLISION RISK for broad N01 formulations. The narrower candidate above remains **HOLD** pending complete claim-level and citation-chain review. No "first", "unique", "unprecedented" or "novel" language is permitted yet.

## 3. Candidate research question

**RQ1:** Can a multimodal temporal model reconstruct the ordered handling-event sequence and event boundaries of luggage more robustly than deterministic and conventional temporal baselines when payload, centre of gravity, orientation, contact geometry and sensor timing vary?

**RQ2:** Does combining inertial and contact evidence improve event-boundary accuracy and impact-exposure estimation over inertial-only models under timestamp jitter, sensor dropout, bias/drift and orientation shift?

**RQ3:** Can calibrated UNKNOWN/abstention reduce false-confident event reconstruction when sensor evidence is incomplete, contradictory or outside the declared simulator envelope?

### Falsifiable hypotheses

- **H1:** On held-out payload/orientation combinations, a multimodal temporal model will improve event macro-F1 and boundary error over rule-based and feature-based baselines.
- **H2:** Contact channels will improve impact-event localization and impulse estimation over inertial-only inputs, especially under orientation and payload shifts.
- **H3:** An explicit evidence-quality/abstention head will reduce selective risk at a predeclared coverage level compared with uncalibrated confidence thresholding.
- **H0:** If gains disappear under grouped holdouts, realistic noise, timestamp perturbation or independent simulator configurations, the proposed contribution is not supported.

Thresholds, sample sizes and statistical analysis must be preregistered before the locked test run. Do not invent numerical targets after seeing test results.

## 4. Proposed contribution boundaries

Potential contributions to evaluate (not yet proven):

1. **Object-level event reconstruction:** reconstruct ordered physical handling events and onset/offset boundaries from luggage-mounted, time-aligned inertial and contact signals, rather than only detecting baggage location or airport process events.
2. **Payload/orientation generalization:** test explicit generalization to held-out mass, centre-of-gravity, internal payload configuration and luggage orientation combinations.
3. **Contact-grounded temporal supervision:** derive event boundaries and impulse targets from simulator contact state/impulses and deterministic transition rules; commanded handling actions must not be reused as inferred labels.
4. **Timing-aware sensor fusion:** quantify robustness to inter-channel timestamp offset/jitter and missing/late channels; preserve timestamp uncertainty in the output.
5. **Evidence-aware abstention:** output UNKNOWN when the evidence cannot support a reconstruction, rather than forcing a confident class.

Ablation must establish which elements actually contribute. If prior art already discloses an element or combination, narrow or remove that claim.

## 5. AI-first implementation architecture

### Inputs available to a real luggage-mounted system

- 3-axis accelerometer and 3-axis gyroscope.
- Contact/impact/force channel only if a practical sensor and mounting arrangement is defined; otherwise label it simulator-only and test an inertial-only deployment path separately.
- Sensor timestamps, sampling rate, calibration, coordinate transforms and sensor-health metadata.
- Payload-condition metadata only as a controlled experimental factor unless it is genuinely available at inference time. Never leak simulator latent state into model inputs.

### Outputs

- Event sequence with classes: IDLE, LIFT, TILT, PULL_OR_ROLL, SET_DOWN, IMPACT, UNKNOWN.
- Event onset/offset estimates and confidence/uncertainty.
- Impact impulse/exposure estimate in declared SI units, only where the simulator provides valid impulse ground truth.
- Explicit UNKNOWN / abstention with reason codes for missing, contradictory, out-of-envelope or low-quality evidence.

Impact exposure is not proof of physical damage. Do not infer damage, breakage, theft or baggage liability.

### Model ladder

1. Deterministic physical/rule baseline.
2. Window-feature Random Forest or SVM.
3. Compact 1D CNN.
4. Temporal Convolutional Network (TCN), primary candidate.
5. GRU comparator.
6. Transformer/PatchTST only if measured results show a temporal-context limitation that simpler models cannot address.

Compare identical splits and inputs. Begin CPU-first with standard-library data generation and freely available, license-verified tooling. No paid API/cloud/GPU, Kaggle, or unapproved model weights.

## 6. Ground-truth and simulator requirements

Permitted automatic ground truth only:
- rigid-body simulator state and known transforms;
- contact state, contact onset/offset and computed normal/tangential impulses;
- simulator time and deterministic event rules;
- known injected sensor faults and sampling/timestamp transformations.

Not permitted:
- human annotation or manual label correction;
- pseudo-labels;
- AI predictions as ground truth;
- commanded action names treated as inferred event labels;
- scripted impact proxies described as measured physical impulse.

The current main-branch N01 prototype is a useful starting point but **not yet a validated physical simulator**. The current contact prototype is planar (2-D) and omits full 3-D orientation, contact torque/manifolds, compliant luggage, wheel/handle dynamics and internal payload motion. Its kinematic generator uses scripted signals and impact proxies. These limitations prevent claims of physically validated N01 ground truth.

### Required implementation upgrades

- Extend to a documented 3-D rigid-body model with quaternion orientation and explicit luggage dimensions, mass, centre of gravity and payload configurations.
- Add floor/wall/edge contact with a documented contact solver, friction and restitution assumptions; record contact impulses separately from commanded inputs.
- Model wheel/handle contact only if the research question requires them; justify the fidelity level.
- Generate accelerometer and gyroscope outputs from rigid-body motion in the sensor frame, including gravity projection, transforms, bias, noise, drift, saturation, dropout, timestamp offset/jitter and sample-rate mismatch.
- Keep each episode's simulator state, raw signals, event table and manifest linked by stable episode ID and SHA-256.
- Verify units, frame transforms, energy/contact invariants, time-step convergence and reproducibility. Compare selected cases against an independently trusted simulator or analytical solution before calling the labels physically credible.

If a validated 3-D simulator cannot be completed within the available zero-cost environment, report the work as a controlled synthetic benchmark with explicit simulator limitations; do not overstate physical fidelity.

## 7. Experimental design

### Factors

- Payload mass and centre-of-gravity location.
- Internal payload configuration / movable versus fixed payload.
- Initial orientation and orientation transitions.
- Contact geometry and surface friction/restitution.
- Handling trajectory and event overlap/transitions.
- Sensor noise, bias, drift, saturation and dropout.
- Timestamp offset/jitter, asynchronous sampling and packet loss.
- Sensor mounting/axis-transform perturbations.

### Splits and leakage prevention

- Split by complete episode and by held-out payload/orientation/configuration groups.
- Keep all windows from an episode in one split.
- Include at least one out-of-distribution test split with unseen combinations.
- Fit normalization and feature transforms on training only.
- Tune thresholds on validation only; lock test data before final experiments.
- Run multiple fixed seeds and report dispersion and confidence intervals where justified.

### Metrics

- Event detection: per-class precision, recall, F1 and macro-F1.
- Sequence reconstruction: edit distance / sequence similarity and event-order accuracy.
- Segmentation: onset/offset error, event IoU, missed and duplicate events.
- Impact: impulse MAE/RMSE and error stratified by impact magnitude.
- Reliability: calibration, coverage-risk curves, selective risk and false-confident rate.
- Robustness: per-condition performance under payload/orientation shifts and each sensor/timing fault.
- Efficiency: parameter count, CPU latency, peak memory and reproducible runtime environment.

### Mandatory ablations

- Accelerometer vs gyroscope vs inertial fusion.
- Inertial-only vs inertial + contact.
- Synchronous vs asynchronous / timestamp-jittered inputs.
- Nominal vs payload/orientation holdout.
- No faults vs individual and combined sensor faults.
- No abstention vs calibrated abstention.
- Rule baseline vs Random Forest/SVM vs CNN/TCN vs GRU.
- 2-D prototype vs verified 3-D simulation, if the 3-D engine is completed.

## 8. Q1 publication feasibility

**Answer: potentially yes, but not yet.** The topic has a plausible Q1-shaped research problem only if the narrow contribution is confirmed by prior-art review and supported by strong experiments. A simulator-only paper can be considered by suitable Q1 venues, but it must provide a scientifically defensible simulator, transparent limitations, reproducible benchmark, strong baselines, meaningful generalization tests and clear contribution beyond an application demo. A Q1 label cannot be guaranteed; quartiles depend on the journal, subject category and ranking year.

### Minimum evidence before journal submission

| Gate | Required evidence | Current status |
|---|---|---|
| G1 — Novelty | Claim-level literature + patent search, citation chaining, comparison table and explicit differentiation | HIGH COLLISION / HOLD |
| G2 — Rights | File-level dataset/model/code licenses, commercial and AI-training rights, provenance | NOT APPROVED |
| G3 — Ground truth | Verified simulator, deterministic labels, units/frames and independent checks | PARTIAL PROTOTYPES ONLY |
| G4 — Protocol | Frozen hypotheses, splits, baselines, metrics and statistical plan | PROPOSED |
| G5 — Experiments | Reproducible training and locked-test results, ablations and robustness | NOT RUN |
| G6 — Independent validation | Independent simulator/measurement reference or external replication | NOT RUN |
| G7 — Journal fit | Current Scopus/JCR quartile and scope checked for target year/category | NOT ASSESSED |

No paper should be described as Q1-ready until these gates have evidence. Acceptance is solely a journal decision.

## 9. Immediate fast-track execution order

1. Complete claim-level audit of the collision records above and expand search to IEEE, Scopus/Web of Science-indexed literature, Google Scholar, Espacenet, WIPO PATENTSCOPE and relevant national patent databases.
2. Freeze the candidate novelty statement only if the comparison shows a defensible gap; otherwise narrow or stop the claim.
3. Upgrade and verify the simulator/automatic GT pipeline; do not reuse the 2-D prototype as physical truth.
4. Implement rule, feature, CNN/TCN and GRU baselines using identical episode splits.
5. Run synthetic experiments, ablations, shift/fault robustness and independent validation.
6. Write the manuscript from measured results; choose a Q1 target only after the evidence and scope are known.

## 10. Evidence status and change control

- Canonical N01 identity: DOCUMENTED.
- Prior-art discovery: DISCOVERED / PRELIMINARY SCREEN.
- Broad IMU-impact novelty claim: REJECTED as insufficiently differentiated.
- Narrow payload/orientation/timing/contact-grounded candidate: PROPOSED / HOLD.
- Simulator: IMPLEMENTED PROTOTYPES EXIST; NOT VALIDATED.
- Model implementation/training: NOT YET VERIFIED / NOT RUN.
- Experiments and independent validation: NOT RUN.
- Q1 readiness: NOT ESTABLISHED.

This charter does not change the canonical N01 title or product mapping. It does not revive N02, create a replacement topic, claim novelty PASS, or claim a completed Q1 paper.
