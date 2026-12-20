# PUI89 — 11-Topic Novelty Execution Wave 1
**Date:** 19 December 2026  
**Portfolio authority:** `PUI89_CANONICAL_11_TOPIC_REGISTRY_20261218.md` (11 active topics; N02 retired)  
**Status:** EXECUTION PLAN IMPLEMENTED / LITERATURE AND CLAIM AUDITS NOT YET COMPLETED  
**Purpose:** Convert the canonical portfolio into falsifiable, topic-specific novelty investigations without inventing novelty conclusions.

## Executive decision
PUI89 must optimize for defensible contribution quality, not a target count of novelty passes. A topic advances only when the exact task, operating context, ground-truth source, method, and evaluation protocol are distinguished from the closest prior art. A new title, product-specific wording, use of AI, uncertainty score, sensor fusion, or synthetic data alone is not a novelty contribution.

This wave establishes a parallel audit and experiment-design queue for all **11** active topics. It does not restore retired N02, change any canonical scope, or assert that any topic is novel.

## Non-negotiable gates
1. **G1 prior art:** search scholarly literature, patents and citation chains; inspect full text where accessible; compare independent and dependent patent claims element-by-element. Record source, date, jurisdiction, family and legal status. Public search snippets are discovery evidence only.
2. **G2 rights and provenance:** no dataset/model enters research until file-level commercial-use and AI-training rights, provenance, privacy, integrity and SHA-256 are verified. No paid sources or Kaggle. Respect PUI89 technology-origin restrictions.
3. **G3 ground truth:** no human annotation, manual correction or pseudo-labels. Use only deterministic synthetic geometry, simulator states, physics, direct sensor measurements and traceable metadata. AI predictions are never ground truth. Unsupported states are UNKNOWN.
4. **G4 protocol:** preregister baselines, splits, metrics, ablations, uncertainty/abstention policy and stop criteria before experiments.
5. **G5 execution:** report exact code revision, environment, commands, seeds, artifacts and test outputs. Do not claim a test, training run or result unless executed.
6. **G6 independent validation:** evaluate on held-out conditions and independent references; synthetic-only results must be labelled synthetic and cannot be presented as physical validation.
7. **Legal boundary:** this is technical research triage, not legal advice, patentability opinion or freedom-to-operate opinion. Obtain qualified patent counsel before legal conclusions or commercialization.

## Portfolio execution matrix

| ID | Canonical topic | Closest-prior-art search lanes (execute, do not treat as completed search) | Candidate question to falsify | Automatic GT / controlled variables | Essential baselines and decisive tests | Initial priority |
|---|---|---|---|---|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations | Fruit appearance grading; coconut image classification; colour constancy; domain generalization; synthetic-to-real appearance transfer; operational grading standards | Does calibrated appearance representation remain stable across illumination, viewpoint and surface variation without claiming biological maturity? | Procedural material/illumination parameters and deterministic four-group rules; vary light spectrum/intensity, view, texture, occlusion and sensor response | RGB thresholds/colour spaces; calibrated colour baseline; conventional classifier if rights-compliant; cross-condition and leave-one-domain-out tests; confusion by appearance group | P1 — existing baseline work |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | RGB-D spherical/non-spherical fruit localization; orchard multi-view reconstruction; occlusion completion; point-cloud registration; geometric observability | Under which visible-surface and camera-baseline conditions is coconut target centre identifiable, and when must the system abstain? | Known non-spherical mesh, camera intrinsics/extrinsics, exact depth and occluder geometry; vary visible fraction, baseline, pose, depth/calibration noise | Visible-point centroid; sphere/ellipsoid fit; multi-view triangulation/registration; geometric fusion; coverage/calibration and false-confident rate; UNKNOWN when unobservable | P1 — close collision already identified |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | Quadruped traversability; terrain affordance learning; robot-conditioned locomotion maps; slope/roughness/support estimation; uncertainty calibration | Does conditioning traversability on explicit robot geometry, gait and operating envelope improve transfer across terrain configurations over terrain-only scores? | Terrain mesh, contact/support simulation and declared robot/gait envelope; vary slope, step height, friction, compliance, payload and gait | Geometric slope/roughness rules; robot-agnostic terrain classifier; robot-conditioned baseline; cross-terrain and cross-robot-envelope tests; calibration and abstention | P2 |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | Terrain/structural vibration separation; condition monitoring; inertial fault diagnosis; operational transfer path; time-frequency methods | Can a physics-constrained causal decomposition separate terrain excitation from injected robot faults under changing contact conditions better than signal-only classification? | Multibody/contact simulation, force and IMU traces, known excitation and injected fault states; vary terrain, speed, mass, mounting and sensor faults | Band/time-frequency features; supervised signal classifier on synthetic GT; physics residual baseline; unseen terrain/fault combinations; source-separation error and false alarm | P2 |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation | Device-free occupancy sensing; radar/Wi-Fi/thermal occupancy; anonymous tracking; privacy-preserving sensing; multi-room occupancy | Can occupancy and environmental state be estimated without identity recognition or persistent cross-session identifiers while preserving calibrated UNKNOWN under sensor loss? | Simulated room/agent geometry, sensor fields of view and sensor states; vary occupancy, occlusion, room layout and modality dropout | Threshold occupancy; single-modality model; multimodal fusion; cross-layout and no-persistent-ID audit; occupancy error and privacy leakage checks | P2 |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | Smart-home hazard/event detection; multimodal sensor fusion; correlated sensor faults; missing modalities; open-set/fault-aware abstention; conformal risk control | Does joint estimation of hazard state and sensor-evidence integrity reduce confidently wrong decisions under correlated faults versus hazard-only fusion? | Simulator hazard/event state, physical-source parameters, sensor response and injected independent/correlated faults; vary fault correlation, latency, missingness and contradictory evidence | Single-sensor; ordinary late fusion; fault-blind fusion; modality masking; joint-state model; false-safe rate, risk-coverage, calibration and UNKNOWN utility | P1 — collision audit required |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | Baggage mishandling detection; luggage IMU impact classification; contact/event segmentation; inertial sequence reconstruction; payload/orientation robustness | Can event sequence and impact exposure be reconstructed robustly across payload and orientation changes using time-aligned inertial/contact evidence, with explicit timing uncertainty? | Rigid-body/contact simulation, impulses, sensor transforms and exact event times; vary payload, orientation, contact material, clock offset/drift and dropout | Threshold peak/jerk; window classifier; sequence model; inertial-only vs inertial+contact; event-time error, event F1, exposure error and abstention | P1 — focused claim audit |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | Road scene geometry; water/flood perception; adverse-weather depth estimation; vehicle-centric traversability; water surface/road plane estimation | Can road-relative water geometry be estimated with calibrated uncertainty under adverse visibility and vehicle motion, rather than merely segmenting water pixels? | Road elevation and water-surface geometry, camera calibration and simulator vehicle pose; vary rain, glare, turbidity, night, pitch/roll and occlusion | Semantic segmentation; monocular depth; road-plane geometry; geometric fusion; range/depth error, uncertainty coverage and adverse-condition slices | P2 |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | Asynchronous sensor fusion; timestamp uncertainty; automotive fault diagnosis; multimodal risk estimation; missing/corrupted modality robustness | Does explicit propagation of timestamp uncertainty and sensor-health evidence improve risk calibration and safe abstention over timestamp-naive fusion? | Simulator vehicle/world state, exact event times, calibration state and injected sensor faults; vary clock skew, latency, dropout, disagreement and correlation | Nearest-timestamp fusion; interpolation; timestamp-naive fusion; health-aware fusion; event alignment error, risk calibration, false-confident rate and abstention | P2 |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | Monocular water-depth estimation; road-water geometry; motorcycle/scooter stability; two-wheel flood mobility; rider-view camera geometry | Does rider-view road-relative geometry plus two-wheel-specific operating envelope provide better hazard discrimination than generic water segmentation/depth estimation? | Road profile/elevation, water surface, calibrated rider-view camera and two-wheel geometry; vary road camber, pitch, water level, visibility and viewpoint | Water segmentation; monocular depth; road-plane/water-plane geometry; generic vehicle envelope; two-wheel envelope; depth error and hazard-boundary calibration | P2 |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | Motorcycle stability estimation; two-wheel dynamics; IMU fault detection; road-disturbance rejection; model-based anomaly detection | Can physics residuals distinguish incipient instability from road disturbance and sensor faults across a declared two-wheel dynamics envelope? | Two-wheel dynamics simulation, rider/vehicle state, contact state, control inputs and deterministic instability rules; vary speed, friction, lean, road input and sensor fault | Threshold IMU; dynamics residual; signal classifier; fault-blind vs fault-aware model; detection delay, false alarms, OOD and UNKNOWN behavior | P2 |

**Priority meaning:** P1 = start evidence audit/implementation planning first; P2 = parallel literature discovery and claim definition. Priority is execution order only, not a novelty score or probability.

## Required claim-card format (one per topic)
For each topic, create and maintain:
- **Claim under test:** one sentence with task + context + mechanism + measurable outcome.
- **Closest 5–10 prior works:** full citation, DOI/URL, publication type/date, exact inspected sections and access limitations.
- **Patent landscape:** relevant families, jurisdictions, priority/publication dates, independent claims and dependent claim elements, current official register status, family/prosecution caveats.
- **Element matrix:** PUI89 element | closest paper disclosure | patent claim disclosure | distinction | evidence | unresolved overlap.
- **Novelty threat:** anticipation, obviousness/combination, broad-claim collision, implementation-only difference, or insufficient disclosure.
- **Falsifiable hypothesis:** measurable expected difference and explicit null/rejection condition.
- **Protocol:** automatic GT, baselines, splits, metrics, ablations, robustness and calibration.
- **Decision:** PASS / CONDITIONAL-HOLD / REJECT with reviewer and date. PASS is not a legal opinion.

## Fast execution waves
### Wave A — claim audit first
Run detailed claim audits for C02, H02 and N01 because close collision signals are already recorded. In parallel, do targeted first-pass searches for C01, S01, S02, H01, V01, V02, M01 and M02. Do not write a novelty-positive abstract before these audits.

### Wave B — choose only evidence-surviving candidates
Rank candidates using hard gates, not a weighted average:
- G1 distinctness: no unresolved close claim that reads on the proposed contribution.
- G2 rights: approved data/model assets or a fully synthetic research plan with clean asset provenance.
- G3 independent GT: deterministic and independent of model predictions.
- G4 falsifiability: at least one result could clearly disprove the hypothesis.
- G5 feasible baseline: strongest relevant baseline can be implemented and run at zero cost.
Any failed hard gate means HOLD/REJECT regardless of other scores.

### Wave C — smallest decisive experiments
Build one deterministic, dependency-free benchmark per selected candidate before large models. Include exact seed/config manifests, data splits by scene/condition rather than random frame leakage, source hashes, automatic GT, metrics, baselines, ablations and a reproducible runner. Do not use synthetic data as a substitute for real-world generalization claims.

### Wave D — paper readiness
A Q1 submission package requires a completed literature/patent review, approved rights, reproducible experiments, strong baselines, ablations, uncertainty analysis, limitations, independent validation and a journal-fit assessment. Q1 quartile and acceptance are not guaranteed.

## Machine-readable status ledger
| ID | G1 literature | Patent claims/status | G2 rights | G3 GT | G4 protocol | G5 experiments | G6 independent validation | Current decision |
|---|---|---|---|---|---|---|---|---|
| C01 | Existing partial work; refresh required | NOT VERIFIED | NOT APPROVED | Proposed deterministic | NOT FROZEN | Partial baseline history; full evidence audit needed | NOT RUN | HOLD |
| C02 | Partial; closest works identified | Partial claim triage; official status/family incomplete | NOT APPROVED | Proposed synthetic geometry | Proposed | NOT RUN | NOT RUN | HIGH COLLISION / HOLD |
| S01 | NOT COMPLETED IN THIS WAVE | NOT VERIFIED | NOT APPROVED | Proposed simulator GT | NOT FROZEN | NOT RUN | NOT RUN | HOLD |
| S02 | NOT COMPLETED IN THIS WAVE | NOT VERIFIED | NOT APPROVED | Proposed physics GT | NOT FROZEN | NOT RUN | NOT RUN | HOLD |
| H01 | Existing scope changed; audit required | NOT VERIFIED | NOT APPROVED | Proposed simulator GT | NOT FROZEN | NOT RUN | NOT RUN | HOLD |
| H02 | Partial discovery; high collision signals | NOT VERIFIED | NOT APPROVED | Proposed simulator GT | NOT FROZEN | NOT RUN | NOT RUN | HIGH COLLISION / HOLD |
| N01 | Partial discovery; focused audit needed | NOT VERIFIED | NOT APPROVED | Proposed rigid-body/contact GT | NOT FROZEN | Prototype evidence requires audit | NOT RUN | HOLD |
| V01 | NOT COMPLETED IN THIS WAVE | NOT VERIFIED | NOT APPROVED | Proposed road/water geometry | NOT FROZEN | NOT RUN | NOT RUN | HOLD |
| V02 | NOT COMPLETED IN THIS WAVE | NOT VERIFIED | NOT APPROVED | Proposed asynchronous simulator GT | NOT FROZEN | NOT RUN | NOT RUN | HOLD |
| M01 | NOT COMPLETED IN THIS WAVE | NOT VERIFIED | NOT APPROVED | Proposed road/water geometry | NOT FROZEN | NOT RUN | NOT RUN | HOLD |
| M02 | NOT COMPLETED IN THIS WAVE | NOT VERIFIED | NOT APPROVED | Proposed dynamics GT | NOT FROZEN | NOT RUN | NOT RUN | HOLD |

## Immediate next deliverables
1. C02/H02/N01 full claim-element audit dossiers with official patent-register checks and full-text paper appraisal.
2. Eight remaining topic-specific first-pass bibliographies and claim search logs.
3. A reproducible novelty evidence ledger (CSV/JSON) with no invented scores.
4. Only after G1/G2/G3: topic-specific synthetic benchmark implementations and tests.

## Explicit non-claims
- No topic is Novelty PASS as a result of this plan.
- No systematic review is complete.
- No patentability, freedom-to-operate or legal opinion is provided.
- No datasets or model weights are rights-approved by this document.
- No training, experiments or tests are claimed.
- No physical product, safety performance or Q1 acceptance is validated.
- N02 remains retired; canonical titles and boundaries remain unchanged.
