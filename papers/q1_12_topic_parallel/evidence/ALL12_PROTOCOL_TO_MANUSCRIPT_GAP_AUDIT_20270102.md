# PUI89 — Protocol-to-Manuscript Coverage and Gap Audit
**Audit snapshot:** 2027-01-02  
**Reviewed commit:** `f925f490475e8f2bdbc1968ae45c7686446f5856`  
**Compared sources:** Canonical 12-Topic Registry v1.3; Topic Naming and Scope Lock Policy; active Canonical 12-Topic Research Protocols; 12 current manuscript files; synthetic evidence audit and DOI/search ledgers.  
**Audit type:** Internal adversarial consistency/gap audit. This is not an independent external scientific review, not G6, and not a novelty clearance.

## 1. Executive finding

The current branch contains 12 separate manuscript files, each with a canonical title, abstract, keywords, substantive methods/results/discussion sections, a topic-specific claim-level prior-art matrix, provisional publication declarations and links to the dated literature-search log and DOI ledger. The latest editorial pass corrected several abstracts/results that previously contradicted existing ten-seed synthetic evidence.

**The manuscripts are not complete Q1 submission packages.** Their main-text lengths remain far below the 15,000–20,000-word depth target; the literature search is targeted discovery rather than a PRISMA-complete systematic review; independent external scientific audits, physical validation, journal quartile/year checks and journal-specific submission versions remain absent. N02 remains proposed-only.

## 2. Topic-by-topic protocol coverage

### C01 — Automatic Coconut Appearance-Group Classification under Visual Variations
**Existing evidence:** Separate synthetic 96×96 RGB image benchmark and structured-feature synthetic baseline. The image benchmark reports approximately 68.9% accuracy and 68.2% macro-F1; unseen-background accuracy is approximately 51.5% and occlusion accuracy approximately 55.4%.

**Protocol coverage:** Four operational external-appearance groups; synthetic appearance variation; deterministic labels; image and structured-feature baselines; nuisance-specific domain-shift and occlusion experiments.

**Unresolved:** No agronomist/expert validation of the label ontology; no rights-cleared real orchard image test; no proof that the four appearance groups are operationally useful; full object-identity and parameter-combination holdout audit; per-group uncertainty/UNKNOWN calibration and external-domain transfer. Must not be described as biological maturity or harvest readiness.

### C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction
**Existing evidence:** Ten-seed synthetic pinhole triangulation with known geometry/correspondences; mean 3D error approximately 7.08 cm and P95 approximately 22.02 cm. Group-bootstrap lower confidence bound meets nominal 95% coverage in only 3/10 seeds.

**Protocol coverage:** Known 3D geometry/transforms, camera calibration, multi-view triangulation, group uncertainty and coverage analysis, calibration selector audit, negative controls and stress tests. Direct prior art now includes Liu et al. (2025) dual-view orchard localization and Hu et al. (2026) calibrated multi-RGB-D localization under occlusion.

**Unresolved:** No automatic fruit detector or correspondence matcher; no real orchard images, calibrated physical camera/depth sensor, moving-camera test or physical orchard evaluation. C02-R geometric reachability and C02-S system-level safety/recovery remain separate subordinate work packages and have no evidence here. Localization metrics must not be used as reachability or safety evidence.

### H01 — Privacy-Preserving Identity-Free Occupancy Estimation
**Existing evidence:** Ten-seed synthetic baseline over 12,000 records; nearest-centroid mean accuracy 93.95%, macro-F1 93.80%, label coverage 100%.

**Protocol coverage:** Synthetic occupancy geometry, anonymous agent state, motion/thermal/door features, deterministic simulator occupancy truth and a baseline classifier.

**Unresolved:** No real-home occupancy data; no cross-session linkage or attribute-inference attack; no privacy–utility frontier; no adversary model or formal privacy guarantee; no transition-delay/count-MAE audit; no stationary-occupant, pet, thermal-reflection or room-layout transfer. “Identity-free inputs” must not be equated with demonstrated privacy preservation.

### H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment
**Existing evidence:** Dedicated ten-seed 3,600-record-per-seed priority run (36,000 records). Mean KNOWN coverage 27.41%, UNKNOWN 72.59%; conditional latent-outcome sensitivity 99.65%, specificity 98.46%; fault-diagnostic sensitivity/specificity 88.96%/89.12%. The current-head H02 pipeline and governance tests passed CI.

**Protocol coverage:** Deterministic hazard/fault simulation, evidence states, group-bootstrap, diagnostic metrics, negative control and coverage reporting.

**Unresolved:** Very high UNKNOWN burden; no complete end-to-end three-state predictor; per-sensor and naive/late-fusion baselines incomplete; no full risk–coverage comparison; Gaussian NB 100% suggests possible target/input coupling; no independent physical hazard ground truth or real sensor degradation trial. The 36,000-record priority run reuses deterministic seeds and is not an independent replication.

### N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data
**Existing evidence:** Five-seed synthetic event-conditioned feature experiment (6,000 records); separate All-12 portfolio records have one observation per sequence identifier.

**Protocol coverage:** Rigid-body/contact event labels, inertial/contact features, payload/orientation context, event-conditioned classification and impact-exposure formulation.

**Unresolved:** One record per sequence is not temporal reconstruction. No continuous synchronized episodes, event onset/offset/boundary metrics, clock drift/jitter/dropout, overlapping-event tests, independent physical contact ground truth or airport baggage trial. Impact exposure is not physical damage diagnosis.

### N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage
**Existing evidence:** Proposed thermal-network and residual/control formulation plus expanded battery/HVAC thermal-fault prior art.

**Protocol coverage:** Problem definition, candidate RC model, proposed observables, fault families, baseline/metric specification and evidence admissibility boundary.

**Unresolved:** PROPOSED / DOCUMENTED ONLY. No accepted implementation, parameter identification, experiment, training, dataset, numerical results or physical validation. Do not use N02-labelled outputs in the All-12 artifact as N02 evidence. Novelty remains HOLD because battery thermal residual diagnosis and fan/airflow fault detection are established prior art.

### M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment
**Existing evidence:** Ten-seed synthetic scenario-state baseline over 12,000 records; mean accuracy 82.02%, macro-F1 64.43%, coverage 71.99%; majority reference 93.99%, better in all ten seeds.

**Protocol coverage:** Synthetic road/water scenario formulation, deterministic labels, baseline and negative-result reporting; direct prior art includes vehicle-image metric flood-depth estimation.

**Unresolved:** No rider-view images, camera calibration, road-plane/waterline geometry or independent metric-depth ground truth. No two-wheel dynamics or physical scooter/flood validation. Current classifier is below majority; do not present it as successful depth perception or a safe-riding method.

### M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults
**Existing evidence:** Ten-seed simplified yaw/fault synthetic baseline; mean accuracy 66.27%, macro-F1 65.92%, coverage 73.73%; below the majority reference in 2/10 seeds.

**Protocol coverage:** Simplified yaw residual, sensor-fault feature injection, ten-seed baseline and explicit limits; direct roll/lean-estimation prior art added.

**Unresolved:** No independently validated two-wheel dynamics, tire lateral forces, steering/roll–yaw coupling, rider dynamics, road camber/friction, counterfactual separation of physical disturbance and sensor fault, physical fault injection or instrumented motorcycle test. Generic roll/lean estimation is already prior art.

### S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation
**Existing evidence:** Ten-seed synthetic rule-derived terrain baseline over 12,000 records; mean accuracy 81.88%, macro-F1 61.77%, coverage 96.25%; majority reference 95.02%, better in all ten seeds.

**Protocol coverage:** Robot-conditioned terrain features, deterministic traversability labels, classifier and majority comparison, negative-result discussion.

**Unresolved:** No validated contact/dynamics model or physical quadruped; no independently measured traversability truth; false-traversable rate not established as primary safety metric; no held-out terrain/gait/payload physical test. The current classifier does not beat a trivial reference.

### S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies
**Existing evidence:** Synthetic signal-component generator and ten-seed classification baseline; approximately 63.6% accuracy and 62.2% macro-F1; below majority in 7/10 seeds.

**Protocol coverage:** Terrain/gait/fault component generation, source-attribution and reconstruction analysis, zero-component/noise stress, negative findings and prior-art comparison.

**Unresolved:** Inverse-crime risk because the estimator may exploit generator-specific spectral signatures; no independently generated source mixtures, physical synchronized IMU/joint/force signals, held-out gait/terrain physical tests or causal counterfactual validation. Current classification does not establish successful source separation.

### V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions
**Existing evidence:** Ten-seed synthetic scenario-state baseline over 12,000 records; mean accuracy 84.00%, macro-F1 72.46%, coverage 68.60%; majority reference 89.51%, better in all ten seeds.

**Protocol coverage:** Road/water hazard state generation, structured feature baseline and negative result; prior art includes vehicle-as-flood-gauge and vehicle-image flood-depth methods.

**Unresolved:** No raw road imagery, calibrated road/water geometry, continuous synchronized trajectories, event onset/offset, time-to-collision or warning lead-time measurement, physical road/weather trial. Current scenario-state classifier is below majority.

### V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention
**Existing evidence:** Ten-seed synthetic baseline over 12,000 records; mean accuracy 96.83%, macro-F1 96.80%, but mean KNOWN coverage only 28.06%.

**Protocol coverage:** Timestamp/quality/fault/contradiction eligibility rules, UNKNOWN label and synthetic baseline; direct prior art includes adaptive Bayesian asynchronous fusion and fault-resilient vehicle state estimation.

**Unresolved:** UNKNOWN is a fixed simulator eligibility rule, not learned calibrated abstention; no continuous temporal episodes, risk–coverage curve, false-safe risk, class-conditional coverage, timestamp jitter/clock drift, missing-not-at-random tests, matched-coverage fusion baselines or real vehicle sensor streams.

## 3. Cross-topic completeness gates

| Requirement | Current portfolio status |
|---|---|
| Exactly 12 canonical IDs and product ownership | Preserved in the reviewed registry |
| Topic-specific prior-art matrices | Present in 12/12 manuscripts |
| Targeted literature search log and DOI ledger | Present; not PRISMA-complete |
| Full 15,000–20,000-word scientific master papers | Not achieved; current main text averages approximately 3.4k words |
| Full journal-specific submission versions | Not prepared |
| Supplementary packages with complete raw evidence | Not prepared as 12 final packages |
| Full reference authenticity and claim-level source audit | Partial; some records still require full-text verification |
| Complete patent-family search | Not performed |
| Q1 quartile/category/year verification | Not performed |
| Current author-guideline compliance | Not performed |
| Final CRediT authorship and author approval | Pending confirmation |
| Funding and conflict declarations | Pending author confirmation |
| Independent external scientific audits | Not performed |
| Level 2 Evidence-Complete | 0/12 |
| Level 3 G6 | 0/12 |
| Level 4 Professor/Peer-Review Ready | 0/12 |
| Submission-ready | 0/12 |

## 4. Release decision

**No manuscript is currently Professor/Peer-Review Ready or Submission-Ready.** Eleven are substantive Level 1 working drafts; N02 remains below Level 1 as a scope-locked proposed-only paper. This audit is an internal gap-control instrument, not an independent audit pass. Each unresolved item above must remain in the blocker register until supported by traceable evidence and independently reviewed.
