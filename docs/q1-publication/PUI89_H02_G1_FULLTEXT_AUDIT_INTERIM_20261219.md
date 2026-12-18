# H02 G1 Literature Audit — Interim Full-Text and Closest-Work Review

**Audit date:** 19 December 2026  
**Topic:** H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment  
**Product:** AI HOME  
**Canonical authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`  
**Status:** IN PROGRESS — HIGH COLLISION RISK / HOLD  
**Purpose:** Record traceable discovery and appraisal evidence. This is not a systematic review, novelty clearance, legal opinion, or publication-readiness decision.

## 1. Decision snapshot

H02 remains an audit workstream only. The broad contribution claims are already occupied:

- multimodal smart-home fire/hazard detection and temporal sensor corroboration;
- reliability-aware in-home multimodal fusion under single and dual sensor faults;
- sensor fault detection in smart-building environmental monitoring;
- dependency-aware conformal fusion of multiple sensors;
- uncertainty sets, rejection, and open-set fault diagnosis.

The only still-testable distinction is narrower: a formally specified **joint decision policy** that separately reasons about hazard-source evidence and sensor-health evidence, and evaluates hazard-supported / no-hazard-supported / insufficient-evidence decisions under explicit shared-cause faults against strong reliability-aware and set-valued baselines. This is a hypothesis, not a novelty finding.

**Current G1 decision: HOLD. Do not implement a bespoke model, train, or claim novelty.**

## 2. Search log (discovery stage)

Search date: 19 December 2026. Searches used web-indexed publisher records and full-text publisher pages. This log records the exact query families actually used in this audit cycle; it does not claim exhaustive coverage of Scopus, Web of Science, IEEE Xplore, Engineering Village, Google Scholar, Crossref or OpenAlex.

| Search ID | Exact query | Purpose | Result / limitation |
|---|---|---|---|
| Q01 | `"Sensor-Aware Fusion Engine" "CHASE" 2026 full text correlated sensor faults` | In-home sensor fusion under dual faults | IEEE Xplore record found; abstract/record only, full paper not retrieved. |
| Q02 | `"Conformal prediction-based multi-sensor classification" 2026` | Correlated sensor evidence and uncertainty | Publisher article page and abstract/problem/contribution description inspected; full methods/results appraisal remains incomplete. |
| Q03 | `"SAFIRE" "smart homes" fire detection 2026 Fire Technology` | Direct smart-home hazard correlation | Open-access full article opened; abstract, introduction, architecture, evaluation and limitations inspected. |
| Q04 | `"multi-sensor fault detection and correction" IAQ smart buildings 2024 110573` | Building sensor fault detection | Publisher abstract/highlights inspected; full text not retrieved. |
| Q05 | `"correlated sensor failures" multimodal hazard detection home monitoring fault-aware evidence fusion paper` | Correlated failures + hazard task | Discovery returned methodological and application-adjacent work; requires citation chaining. |
| Q06 | `"conformal prediction" sensor fusion correlated sensors selective classification fault diagnosis building monitoring` | Abstention / conformal / correlated fusion | Discovery returned correlated conformal fusion and uncertainty-aware fault diagnosis; not exhaustive. |

**Next required search sources:** Crossref and OpenAlex bibliographic exports; IEEE Xplore; Scopus or Web of Science if legitimately accessible; publisher full text; backward/forward citation chaining from the closest papers; patent databases (Google Patents, WIPO PATENTSCOPE, Espacenet). Record date, query, filters, result count, duplicate handling and inclusion/exclusion reasons for each database. No subscription or paid access is authorized.

## 3. Closest-work comparison

| Work | Evidence actually inspected | Task / method / overlap | Implication for H02 | Remaining gap |
|---|---|---|---|---|
| Boubeta-Puig et al., **SAFIRE: An Advanced Platform for Early Fire Detection and Automated Response in Smart Homes**, Fire Technology, online 15 Dec 2026. DOI: [10.1007/s10694-026-02038-3](https://doi.org/10.1007/s10694-026-02038-3) | Open-access full article opened; abstract, introduction, system architecture, evaluation and limitations inspected. | Smart-home smoke, temperature and humidity correlation; explicit static/temporal CEP rules; simulated fire and nuisance scenarios; edge deployment. | Directly occupies smart-home multimodal hazard correlation, nuisance-vs-fire corroboration, temporal rules and simulation evaluation. H02 cannot claim these generally. | SAFIRE is rule/CEP oriented; inspected sections do not establish a joint hazard-source/sensor-health decision under mathematically specified common-cause sensor faults with tri-state evidence outputs. Full claim-by-claim comparison and cited-work extraction still required. |
| SAFE, **Sensor-Aware Fusion Engine for Fault-resilient In-home Health Activity Monitoring**, IEEE/ACM CHASE 2026. DOI: [10.1109/CHASE69719.2026.00018](https://doi.org/10.1109/CHASE69719.2026.00018) | IEEE Xplore abstract/record only; publisher full text inaccessible in this audit. | In-home environmental-sensor activity recognition; self-reconstruction reliability signals; five fault types including single- and dual-sensor faults; data-sufficient and data-insufficient settings. | Very strong method/context collision for reliability-aware in-home multimodal fusion under multiple sensor faults. | Different target task (activity recognition, not hazard evidence assessment). Must obtain and appraise full text, exact fault dependency model, labels, baselines, calibration and outputs before asserting a gap. |
| **Conformal prediction-based multi-sensor classification**, Neurocomputing 678 (2026), 133182. DOI: [10.1016/j.neucom.2026.133182](https://doi.org/10.1016/j.neucom.2026.133182) | Publisher article page; abstract, problem formulation and contribution description inspected. | Multi-view sensor classification; conformal late fusion explicitly accounts for dependencies among sensor p-values; finite-sample marginal coverage; synthetic and three real datasets. | Direct collision with generic claims about correlated sensor fusion, uncertainty-aware multi-sensor decisions or conformal evidence aggregation. | Need full methods, assumptions, guarantees, baselines and experiments. H02 would need a genuinely different decision problem, not a new home application of correlated conformal fusion. |
| Tariq et al., **Multi-sensor fault detection and correction for automated IAQ monitoring in smart buildings through attention-aware autoencoders with spatial prediction module**, Journal of Building Engineering (2024). DOI: [10.1016/j.jobe.2024.110573](https://doi.org/10.1016/j.jobe.2024.110573) | Publisher abstract and highlights inspected; full text not retrieved. | Attention-based denoising model for multi-sensor IAQ fault detection/correction; highlights report multi-sensor faults and reduced false alarms. | Sensor-fault detection in smart-building environmental telemetry is established. | Need full text to determine multi-fault dependency, task boundary and whether hazard-source reasoning is addressed. |
| Feng et al., **Optimal sensor placement based on multiattribute decision-making considering the common cause failure**, Proc IMechE Part O (2019). DOI: [10.1177/0954406219864982](https://doi.org/10.1177/0954406219864982) | Publisher abstract inspected. | Sensor placement and fault diagnosis reliability with a beta-factor common-cause-failure model and dynamic fault trees. | Common-cause sensor failure modelling is established; H02 cannot present shared-cause modelling itself as novel. | Adjacent reliability/sensor-placement task; detailed methods and application scope need review. |
| **Uncertainty-Aware Fault Diagnosis with Conformal Prediction**, IFAC-PapersOnLine (2025). DOI: [10.1016/j.ifacol.2025.09.092](https://doi.org/10.1016/j.ifacol.2025.09.092) | Publisher abstract inspected. | Conformal uncertainty sets for fault diagnosis; compares classical and conformal classifiers on TEP and CSTR. | Generic uncertainty-aware fault diagnosis and conformal coverage are established. | Industrial process task; full text and exact rejection semantics need appraisal. |

## 4. Claim-level collision map

| Proposed H02 claim | Preliminary decision | Reason |
|---|---|---|
| Multimodal home hazard detection | REJECT as novelty claim | SAFIRE and broader smart-home hazard literature directly cover it. |
| Temporal smoke/temperature/humidity corroboration | REJECT as novelty claim | SAFIRE explicitly implements it. |
| Sensor-fault-aware multimodal fusion in general | REJECT as novelty claim | SAFE and building IAQ fault literature cover adjacent/general mechanisms. |
| Dual-/multi-sensor fault handling in general | REJECT as novelty claim | SAFE evaluates dual-sensor faults; building fault diagnosis also covers multiple faults. |
| Correlated sensor evidence fusion in general | REJECT as novelty claim | 2026 conformal multi-sensor fusion explicitly models dependent sensor p-values. |
| UNKNOWN / abstention / conformal rejection in general | REJECT as novelty claim | Established in conformal and open-set fault-diagnosis literature; more sources must be added. |
| Common-cause failure modelling in general | REJECT as novelty claim | Established reliability literature includes beta-factor and dynamic fault-tree approaches. |
| Joint hazard-source vs sensor-health evidence decision under explicit common-cause faults, evaluated jointly on missed hazards, unsupported alerts and abstention coverage | UNRESOLVED — HOLD | Potentially narrower task distinction, but no claim-level full-text/citation-chain clearance yet. |

## 5. Required next actions before G1 can pass

1. Retrieve and fully appraise SAFE (CHASE 2026), including its supplementary material if any.
2. Fully appraise the 2026 conformal multi-sensor classification paper, especially dependence assumptions, calibration, prediction-set semantics and limitations.
3. Extract SAFIRE's complete related-work references and run backward/forward citation chaining for smart-home hazard fusion and sensor degradation.
4. Retrieve full text for Tariq et al. (2024) and the other multi-sensor building fault papers already listed in the H02 charter.
5. Search primary studies on selective classification, conformal prediction, evidence theory, common-cause failures, multi-sensor reliability and safety monitoring; include patents.
6. Build a claim-to-source matrix with exact page/section evidence for task, modalities, fault model, outputs, GT, baselines, evaluation and limitations.
7. Define a precise shared-cause mechanism and prove that the proposed experiment differs from independent dual faults and ordinary reliability-weighted fusion.
8. Have a reviewer independently challenge the remaining distinction before G1 is considered for PASS.

## 6. Gate and portfolio status

| Gate | Status | Evidence |
|---|---|---|
| G1 novelty | **HIGH RISK / HOLD — IN PROGRESS** | This interim audit; full-text/citation-chain work incomplete. |
| G2 rights | HOLD | No dataset/model rights review or approval recorded. |
| G3 automatic GT | PROPOSED | No simulator implementation or GT validation. |
| G4 protocol | NOT FROZEN | Thresholds and statistical acceptance bounds not set. |
| G5 experiments | NOT RUN | No model or controlled experiment results. |
| G6 independent validation | NOT RUN | No independent replay/review. |
| Q1 journal fit | NOT ASSESSED | No target journal/category/year/APC check. |

**Portfolio controls:** H02 retains its canonical ID, title and scope. N01 remains an active topic in the candidate pool, not the current first-paper workstream. N02 remains retired with no approved replacement. This audit does not authorize training, dataset downloads, paid services, GitHub Actions, merging or deployment.

## 7. Source links

- SAFIRE full text: https://link.springer.com/article/10.1007/s10694-026-02038-3
- SAFE publisher record: https://ieeexplore.ieee.org/document/11668067
- Correlated conformal multi-sensor fusion: https://www.sciencedirect.com/science/article/pii/S0925231226005795
- Building IAQ multi-sensor fault detection: https://www.sciencedirect.com/science/article/pii/S2352710224021417
- Common-cause sensor placement/fault reliability: https://journals.sagepub.com/doi/10.1177/0954406219864982
- Conformal uncertainty-aware fault diagnosis: https://www.sciencedirect.com/science/article/pii/S2405896325008535


## 8. Follow-up source-access and reproducibility check (19 Dec 2026)

### SAFE (CHASE 2026): access boundary confirmed

A second publisher-indexed search reconfirmed the IEEE Xplore record and its abstract. The accessible record explicitly describes:
- dynamic reliability-driven modality reweighting using per-modality health estimates and softmax-normalized weights;
- modality-specific self-reconstruction signals trained on normal data to infer degradation without fault annotations;
- five fault types, including single- and dual-sensor faults, in data-sufficient and data-insufficient settings;
- reported controlled validation accuracy under both single- and dual-sensor faults.

The full IEEE paper and any supplementary material were **not available for inspection in this audit session**. A third-party bibliographic mirror exposes a reference list but is not a substitute for the publisher full text. Therefore SAFE is a confirmed high-overlap abstract-level source, not a completed full-text appraisal. Do not state that its exact fault-generation process, calibration, temporal assumptions, common-cause model or output semantics have been fully reviewed.

### Conformal Late Fusion (CLF): public implementation located

A public author repository was located:
https://github.com/Farbod-Siahkali/Conformal-prediction-based-multi-sensor-classification

Its README describes the paper's Conformal Late Fusion implementation and experiment groups:
- synthetic multi-view experiments with controllable cross-view correlation;
- CIFAR-10 and CIFAR-100 patch-based multi-view experiments;
- MELD text/audio/visual experiments.

The publisher article page exposes the problem formulation and method description: learned fusion of per-sensor conformal p-values, followed by recalibration; stated finite-sample marginal coverage under exchangeability; experiments on synthetic and three real datasets. The repository is a useful reproducibility baseline candidate, but its license, dependency provenance, exact commit, scripts, compute requirements and suitability for zero-cost reuse have **not** yet been audited. Do not download, execute, train or reuse code until those checks are complete.

### Updated claim implications

1. H02 cannot claim novelty for correlated multi-sensor fusion, late fusion of uncertainty values, synthetic cross-view correlation experiments, or marginal conformal coverage in general.
2. H02 cannot claim novelty for sensor reliability weighting, sensor self-reconstruction for fault inference, or dual-sensor fault tolerance in general based on the SAFE abstract.
3. The possible remaining distinction (joint hazard-source evidence vs sensor-health evidence under structured common-cause failures, with explicit supported / unsupported / UNKNOWN outcomes) remains **UNRESOLVED**. No inspected source yet proves that this exact task is new; absence from this limited search is not evidence of novelty.
4. The next audit must compare H02 against SAFE's full method and CLF's exact algorithm/code, and then examine whether combining known mechanisms for a new home-hazard application is merely an application paper rather than a methodological contribution.

### G1 action status

- SAFE full text: **NOT ACCESSIBLE / NOT YET REVIEWED**.
- CLF publisher text: **METHOD DESCRIPTION REVIEWED; full article details still require section-by-section verification**.
- CLF public code: **DISCOVERED; NOT LICENSE-SCREENED, NOT DOWNLOADED, NOT EXECUTED**.
- G1 overall: **HIGH RISK / HOLD**.
- Model implementation and training: **BLOCKED pending G1/G2 approval**.

## 9. Additional source links

- SAFE IEEE Xplore record: https://ieeexplore.ieee.org/abstract/document/11668067
- SAFE bibliographic record (secondary; not a replacement for publisher full text): https://eurekamag.com/research/110/873/110873776.php
- CLF author code repository: https://github.com/Farbod-Siahkali/Conformal-prediction-based-multi-sensor-classification
- CLF publisher article: https://www.sciencedirect.com/science/article/abs/pii/S0925231226005795


## 10. Follow-up license and source-access audit (19 Dec 2026)

### CLF repository license check

The author repository README was fetched directly from GitHub. It identifies the project and paper, describes the experiment folders (synthetic correlated views, CIFAR-10, CIFAR-100 and MELD), and lists Python/PyTorch plus NumPy, SciPy, pandas, scikit-learn and matplotlib as typical requirements.

A direct GitHub contents lookup returned **404 / not found** for each conventional root license filename checked: `LICENSE`, `LICENSE.md`, `LICENSE.txt` and `COPYING`. This establishes only that no license file was found at those root paths; it does not prove that no license exists elsewhere or that the repository is legally unusable. However, no explicit open-source license or permission for commercial use, modification, redistribution or AI-training reuse has been established.

**Reuse decision: HOLD / DO NOT COPY OR ADAPT CODE.** Public visibility is not a reuse license. No code was downloaded, executed, trained, or incorporated into PUI89. No exact source commit, dependency lockfile, transitive dependency provenance, runtime or compute budget has been verified. README requirements indicate a PyTorch-based experiment stack, but do not establish that the experiments can run within PUI89's zero-cost constraints.

### SAFE full-text access check

Additional searches using the exact DOI/title, conference program and author publication listings found the official IEEE Xplore abstract record and conference-program confirmation of the paper and author list, but no openly accessible author manuscript or supplementary PDF. SAFE therefore remains **ABSTRACT-LEVEL ONLY** in this audit. No full-text methodological claims are added.

### Updated reproducibility and rights status

| Item | Result | Evidence boundary |
|---|---|---|
| CLF README | FETCHED | Repository description and declared typical dependencies reviewed. |
| CLF license | NOT ESTABLISHED | Four conventional root license paths returned 404; no reuse permission inferred. |
| CLF code | NOT REVIEWED / NOT DOWNLOADED / NOT EXECUTED | No source files or commit-level review. |
| CLF zero-cost feasibility | NOT VERIFIED | Requirements list is not a runtime or resource measurement. |
| SAFE full text | NOT ACCESSIBLE | IEEE record and conference program found; no full paper inspected. |

### Gate decision

- G1 novelty: **HIGH COLLISION RISK / HOLD — IN PROGRESS**.
- G2 rights: **HOLD** for any CLF code reuse; no dataset/model rights review has been approved.
- Model implementation/training: **BLOCKED**.
- Q1 readiness: **NOT APPROVED**.

The narrow joint hazard-source / sensor-health decision hypothesis remains unproven. The next defensible step is to complete a claim-level comparison from accessible primary sources and patent records, and seek a lawful copy of SAFE through an openly posted author manuscript or institutional repository. Do not treat a repository's public visibility, or an unavailable paper, as permission or as evidence of novelty.


## 11. Additional direct hazard-fusion and patent claim-collision review (19 Dec 2026)

### Directly overlapping 2026 hazard-detection paper — full text inspected

Heng, Teo and Kok, **“IoT-Based Hazard Detection Utilizing Degradation-Aware Learned Multimodal Fusion,” Sensors 2026, 26(23), 7472**, published 26 November 2026. DOI: https://doi.org/10.3390/s26237472

The full open-access publisher article was inspected, including abstract, introduction, contribution statement, limitations and conclusions.

**Direct overlap with H02:**
- Multimodal hazard detection using camera and microphone for hazard signs, alarms, fire and breaking-glass sounds.
- Learned fusion adapts to degraded modalities; the paper evaluates real physical degradation (noise, low light and occlusion), not only synthetic corruptions.
- It includes embedded deployment, real adverse-condition testing and quantization effects.

**What it does not establish from the inspected text:**
- The article does not describe a separate, explicit sensor-health evidence state coupled to a distinct hazard-source evidence state.
- It does not describe a tri-state hazard decision of hazard-supported / no-hazard-supported / insufficient-evidence as the core output.
- The article explicitly reports that the system has no rejection of unknown inputs and always outputs one of five categories; an out-of-distribution or confidence threshold is identified as needed.
- The inspected paper focuses on audio-visual hazard recognition and physical degradation; it does not establish a structured common-cause failure model across a heterogeneous home sensor network.

**Important limitations reported by the authors:** stimuli were reproduced (screen-displayed signs and loudspeaker sounds), tests were in one controlled room, the 640 trials represent repeated observations of 80 underlying pairs, some train/test source overlap existed, unknown inputs were not rejected, and the prototype was not safety validated. The authors report substantial missed hazards under occlusion. These limitations are not a novelty opportunity by themselves; they define evaluation gaps only.

**Claim impact:** Reject as novel any broad H02 claim covering degradation-aware multimodal hazard detection, learned modality adaptation, real physical sensor degradation evaluation, or embedded hazard fusion. A narrower sensor-health/hazard-source evidence separation remains unresolved and must be compared against this paper's exact algorithm and task before any novelty claim.

### Patent records — claim-level preliminary screen

1. **US 11,682,244 B1 — Smart home sensor malfunction detection** (issued 20 June 2023; application filed 23 September 2020). Public patent record and claims inspected at https://patents.google.com/patent/US11682244B1/en . Claim 1 covers receiving signals from multiple smart-home sensors, deriving a proper-operation range from historical baseline signals, identifying malfunction when signals fall outside the range, and generating/presenting an alert. Other claims describe event-triggered sensor selection, timestamped signals, malfunction probability, and cross-sensor prediction/inconsistency. This is a close patent collision for generic smart-home sensor-health detection and alerting. The independent claim also includes insurance-related alert content; the entire family, prosecution history, jurisdictional status and claim construction have not been legally assessed.

2. **CN 114970090 B — Intelligent home sensing system reliability analysis method based on competitive faults** (priority 15 April 2022; grant publication 10 May 2024). Google Patents record and description inspected at https://patents.google.com/patent/CN114970090B/en . It models smart-home gateway/sensor dependencies, local faults, propagation faults and competing fault timing using fault trees and binary decision diagrams. This is relevant prior art for smart-home sensor/gateway dependency and fault propagation, but it is a reliability-analysis method, not evidence that H02's proposed hazard-source evidence decision is claimed. Its Chinese patent origin is noted solely as prior-art evidence; no Chinese hardware, component, platform or implementation is being selected or adopted.

These are preliminary patent-record screens, not freedom-to-operate, infringement, validity or patentability opinions. Patent family/continuation searches, prosecution records, legal status verification and claim charts remain outstanding.

### Updated H02 claim matrix

| Proposed contribution | Updated assessment |
|---|---|
| Multimodal hazard detection | REJECT as novelty claim — SAFIRE and Heng et al. (2026). |
| Degradation-aware learned multimodal hazard fusion | REJECT as novelty claim — Heng et al. (2026). |
| Physical degradation testing for audio-visual hazard fusion | REJECT as novelty claim — Heng et al. (2026) reports this directly. |
| Generic sensor-health detection in smart homes | REJECT as novelty claim — US 11,682,244 B1. |
| Smart-home gateway/sensor fault dependency and propagation modelling | REJECT as novelty claim — CN 114970090 B and reliability literature. |
| Reliability-weighted fusion and dual-sensor fault tolerance | REJECT as novelty claim — SAFE abstract-level evidence; full-text limitation remains. |
| Correlated conformal sensor fusion | REJECT as novelty claim — CLF paper. |
| Separate hazard-source evidence and sensor-health evidence, with explicit three-way decision semantics and structured common-cause fault evaluation | UNRESOLVED — HOLD. No inspected source establishes this exact combination as novel, but the search is not exhaustive and the patent review is preliminary. |

### Revised decision

The newly inspected 2026 full-text hazard-fusion paper materially increases H02's collision risk. H02 should **not** proceed to bespoke model implementation or training. The remaining distinction is currently too narrow and insufficiently cleared to justify an implementation commitment.

- G1 novelty: **HIGH COLLISION RISK / HOLD**.
- G2 rights: **HOLD**.
- Model implementation/training: **BLOCKED**.
- Q1 approval: **NOT APPROVED**.

Next work, if H02 remains under consideration, is a complete family/claim search for US 11,682,244 B1 and related filings, full SAFE access if lawfully available, and a precise claim chart comparing the proposed evidence-state semantics against the 2026 Sensors article, SAFE, CLF and relevant reliability methods. Do not infer novelty from the absence of an identical phrase or from limitations acknowledged by prior authors.


## 12. Proposed AI model and technology architecture (19 Dec 2026)

**Change type:** DOCUMENTED — PROPOSED DESIGN ONLY. This section records a candidate technology stack for later screening. It does not authorize model implementation, training, data acquisition, code reuse, or deployment.

### 12.1 Design objective

Keep two evidence streams distinct throughout the pipeline:

1. **Hazard-source evidence:** what the environment may contain (for example, visible smoke/flame cues, alarm sounds, water presence, abnormal temperature or motion context).
2. **Sensor-health evidence:** whether each input is available, timely, plausible, calibrated and sufficiently reliable for the current decision.

A model's confidence is not a sensor-health measurement, and a healthy sensor does not prove that a hazard is absent. The final decision layer must preserve an explicit INSUFFICIENT-EVIDENCE / UNKNOWN outcome.

### 12.2 Candidate model families — not selected or rights-cleared

| Pipeline function | Candidate family / example | Intended role | Screening conditions |
|---|---|---|---|
| Visual representation | DINOv2 | Image feature extraction / visual representation baseline | Verify exact checkpoint, code and weight license; commercial use, modification and AI-training/reuse rights; architecture and runtime suitability. |
| Visual grounding / description | Florence-2 | Candidate visual grounding or image-task baseline | Verify exact model variant, weights, code license, permitted use, provenance and runtime footprint. Text output must not be treated as ground truth. |
| Audio events | Compact audio event classifier (model TBD) | Candidate alarm, impact, glass-break or other sound-event representation | Select only after class coverage, false-alarm profile, exact weight/code license and commercial-use rights are verified. No model is approved yet. |
| Temporal sensor signals | TCN baseline; small Transformer as a comparison | Model temporal patterns across sensor measurements | Compare against simple deterministic/statistical baselines; evaluate missingness, drift, latency and resource use. |
| Sensor anomaly / health | Autoencoder candidate plus deterministic range, rate-of-change and missing-data checks | Estimate sensor degradation and flag implausible or unavailable readings | Do not equate reconstruction error with a proven fault; calibrate per sensor and test common-cause failures. |
| Evidence decision | Explicit rule-based state machine and calibrated probabilistic baseline | Combine hazard evidence with separately estimated sensor-health evidence | Do not claim generic fusion or uncertainty handling as novel; compare against reliability-weighted, conformal and set-valued baselines. |

**Model status:** all candidates are PROPOSED / NOT SCREENED. No model checkpoint, version, repository commit, license, commercial-use permission, training permission, dependency provenance, benchmark score or zero-cost runtime has been verified in this section. Model choice must be made by exact artifact, not by model-family name.

### 12.3 Supporting technologies

- **Sensor diagnostics:** availability heartbeat, timestamp freshness, range checks, stuck-value detection, rate-of-change checks, drift monitoring and cross-sensor consistency.
- **Time alignment:** timestamp normalization, bounded synchronization error and explicit stale/out-of-order sample handling.
- **Common-cause fault scenarios:** simulator-controlled shared power loss, shared network interruption, environmental interference, shared gateway failure and correlated degradation. These are proposed test scenarios, not verified physical failure models.
- **Evidence provenance:** every input and derived feature retains source ID, timestamp, quality/health state and transformation version.
- **Decision calibration:** predeclared calibration and threshold protocol; report coverage, false alerts, missed hazards and UNKNOWN/abstention rate together.
- **Edge deployment:** local-first inference and degraded/offline operation as design goals; hardware, memory, latency and energy feasibility remain untested.
- **Privacy controls:** camera/microphone minimization, local retention limits, access controls and explicit recording/processing states to be specified before any real-home data collection.

### 12.4 Proposed reference flow

`Sensor inputs → time alignment and quality checks → modality-specific perception → independent sensor-health estimation → separated hazard/health evidence states → calibrated decision policy → auditable output`

Required output states:

- **HAZARD_SUPPORTED:** available evidence meets the predeclared hazard-support rule.
- **NO_HAZARD_SUPPORTED:** evidence is sufficient for the defined observation window and does not meet the hazard-support rule. This is not a guarantee of safety.
- **UNKNOWN / INSUFFICIENT_EVIDENCE:** sensor health, coverage, freshness or evidence strength is inadequate; do not silently convert this state to “no hazard”.

A separate sensor-health report should identify HEALTHY / DEGRADED / UNAVAILABLE / UNKNOWN per modality. The final decision must retain the reason for abstention or degradation.

### 12.5 Evaluation design required before implementation

Use simulator/physics/deterministic metadata for automatic ground truth only; no human annotation, manual label correction or AI pseudo-labels. Keep synthetic and any future physical ground truth separate.

Minimum planned comparisons:
1. Deterministic sensor checks only.
2. Individual modality models without fusion.
3. Conventional late fusion / reliability-weighted fusion.
4. Temporal model baseline (TCN; compact Transformer only if justified).
5. Proposed separated hazard-evidence and sensor-health decision policy.
6. Relevant conformal / selective prediction baseline where rights and implementation are independently cleared.

Predeclare scenario groups: clean inputs, single-sensor failure, multiple independent failures, shared-cause failures, drift, stuck values, stale timestamps, missing modalities, conflicting evidence and out-of-distribution inputs.

Report at minimum: hazard recall / missed-hazard rate, false-alert rate, precision, UNKNOWN coverage and risk among non-abstained decisions, calibration, per-fault-group performance, worst-case subgroup results, latency, memory and energy. Do not optimize a single aggregate accuracy score at the expense of missed hazards or unsafe overconfidence.

### 12.6 Implementation gates and restrictions

| Item | Status |
|---|---|
| Architecture and candidate stack documented | DOCUMENTED — this section |
| Exact model/version and license screening | NOT YET VERIFIED |
| Commercial-use and AI-training rights approval | NOT YET VERIFIED |
| Dataset rights / provenance / privacy approval (G2) | HOLD |
| Simulator and deterministic ground-truth implementation | NOT IMPLEMENTED |
| Evaluation protocol and thresholds | NOT FROZEN |
| Model code / weights downloaded | NOT DONE |
| Training / testing / validation | NOT RUN |
| Edge deployment / physical safety validation | NOT RUN |

**Gate control:** G1 remains HIGH COLLISION RISK / HOLD and G2 remains HOLD. This technology proposal does not change either gate and does not resolve the outstanding novelty question. No bespoke H02 model implementation, training, paid service, dataset download, GitHub Actions run, merge or deployment is authorized by this documentation change. Reconsider implementation only after the required novelty and rights gates have passed.


## 13. Action models, robotics models and TinyML / compact edge models (19 Dec 2026)

**Change type:** DOCUMENTED — PROPOSED EXTENSION ONLY. These categories expand the technology map; they do not change H02's research scope or authorize physical actuation.

### 13.1 Distinguish three different meanings of “action model”

| Category | What it predicts or does | H02 relevance | Status |
|---|---|---|---|
| Human / environmental action recognition | Recognizes activities or event sequences from video, audio or sensors (e.g., fall-like motion, door movement, alarm event). | Potential input to hazard-context assessment; recognition is not proof of intent or danger. | PROPOSED |
| Action / response policy | Selects a permitted response from a finite set (e.g., notify resident, turn on a light, close a water valve where explicitly authorized). | Relevant to a future AI HOME response layer, after evidence and authorization gates. | PROPOSED — deterministic policy preferred initially |
| Robot action / embodied policy | Maps perception and task context to robot motion or manipulation commands. | Not part of H02's current home-hazard detection contribution. Could be a separate future robotics integration only. | OUT OF CURRENT H02 SCOPE |

Do not conflate action recognition with action generation. A model that recognizes a fall or an alarm must not directly issue actuator commands.

### 13.2 Candidate action-recognition models

- **Temporal Convolutional Network (TCN):** compact baseline for ordered sensor/event sequences.
- **ST-GCN-family models:** candidate for skeleton / pose-sequence action recognition if suitable pose inputs and rights-cleared data exist.
- **MobileNet-family video/image encoders plus a temporal head:** candidate compact visual baseline.
- **Audio event classifier:** candidate for alarm and abnormal-sound events.
- **Deterministic event logic:** required baseline for simple events and safety-critical thresholds.

Exact architecture, checkpoint, input modality, dataset compatibility, license and commercial-use rights must be screened before selection. Do not assume a model's published research code or pretrained weights permit commercial reuse.

### 13.3 Candidate robot / embodied-AI model families — future integration research only

Examples to investigate if a separately approved PUI89 robotics workstream requires learned robot policies:

- **OpenVLA:** vision-language-action research model family.
- **Octo:** generalist robot-policy research model.
- **π0 / pi-zero family:** vision-language-action / flow-based robot policy research.

These are discovery candidates, not recommendations for immediate deployment. Their exact model versions, weight and code licenses, training-data provenance, commercial-use permissions, hardware compatibility, control interfaces, compute requirements and safety evidence have not been screened here. No robot policy should be connected directly to a real actuator on the basis of model output alone.

For any later robot integration, require a deterministic safety supervisor between the learned policy and actuators: command limits, speed/force/position bounds, collision and workspace constraints, emergency stop, watchdog, communication-loss behavior, manual override and a verified safe state. Test in simulation and hardware-in-the-loop before controlled physical trials. This is a proposed safety architecture, not a certification claim.

### 13.4 Tiny models / TinyML / edge deployment candidates

| Candidate | Possible role | Important limitation |
|---|---|---|
| MobileNetV3-Small | Compact image classification / visual feature baseline | Not a complete hazard reasoning system; verify exact weights and license. |
| EfficientNet-Lite family | Compact image classification | Verify target-runtime support, exact variant and license. |
| YAMNet | Compact audio event classification baseline | Class taxonomy may not match required home hazards; validate false negatives and exact artifact rights. |
| TCN with a small channel width | Compact multivariate sensor time-series model | Must compare with deterministic and statistical baselines. |
| Quantized / pruned versions of an approved model | Reduce memory, latency and energy | Quantization can change calibration and hazard recall; re-evaluate after conversion. |
| TensorFlow Lite / LiteRT or ONNX Runtime | Candidate inference runtimes | Runtime choice depends on target device, dependency license, operator support and measured performance. |

“Tiny” must be defined by measured limits, not by model name. Record parameter count, model file size, peak RAM, CPU/NPU/GPU use, average and worst-case latency, energy per inference, thermal behavior and performance under missing/degraded inputs. Do not assume quantization or pruning preserves safety performance.

### 13.5 Proposed layered AI HOME response architecture

Sensors → compact perception models → temporal/action recognition → sensor-health estimation → hazard/health evidence assessment → deterministic authorization and safety supervisor → notification or explicitly permitted actuator

Control rules:
1. The perception/action model may propose an event or response; it cannot authorize a safety-critical action.
2. UNKNOWN / INSUFFICIENT EVIDENCE, stale data, sensor faults or model/runtime faults must block automatic hazardous actuation and trigger the predeclared safe fallback.
3. Low-risk actions (such as a local notification) may be considered separately from high-impact actions (such as unlocking a door, disabling an alarm, energizing equipment or operating a valve).
4. Require explicit user authorization, audit logs, manual override and a tested emergency-stop path for any actuator integration.
5. Keep hazard detection and response-policy evaluation separate; a correct event classification does not prove that the chosen action is safe.

### 13.6 Updated implementation status

| Work item | Status |
|---|---|
| Action-recognition category documented | DOCUMENTED — PROPOSED |
| Response-policy category documented | DOCUMENTED — PROPOSED |
| Robot / embodied model category documented | DOCUMENTED — FUTURE / OUT OF H02 SCOPE |
| TinyML / compact model category documented | DOCUMENTED — PROPOSED |
| Exact model artifacts and versions selected | NOT YET VERIFIED |
| Code / weight licenses and commercial rights | NOT YET VERIFIED |
| Runtime and target hardware benchmarks | NOT RUN |
| Actuator safety supervisor implemented and tested | NOT IMPLEMENTED |
| Physical robot / home-actuator validation | NOT RUN |

**Gate control unchanged:** H02 G1 remains HIGH COLLISION RISK / HOLD; G2 remains HOLD. This section is a technology taxonomy and architecture proposal only. It does not approve a new research claim, a new H02 topic, model implementation, model/weight downloads, training, robot control, actuator integration, paid compute, GitHub Actions, merge or deployment.
