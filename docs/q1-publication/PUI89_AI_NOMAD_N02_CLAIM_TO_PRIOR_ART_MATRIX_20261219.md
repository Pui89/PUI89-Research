# AI NOMAD N02 — Claim-to-Prior-Art Matrix (Round 1)

**Date:** 2026-12-19  
**Canonical candidate title:** Motion-Compensated Environmental Hazard Attribution for Energy-Constrained Smart Luggage  
**Parent work:** `PUI89_AI_NOMAD_N02_ACTIVE_SCOPE_REINSTATEMENT_20261219.md`  
**Prior-art screen:** `PUI89_AI_NOMAD_N02_PRELIMINARY_PRIOR_ART_SCREEN_20261219.md`  
**Decision:** G1 NOVELTY = **HOLD / NOT CLEARED**. This is a technical research screen, not legal advice, a patentability opinion, or a freedom-to-operate analysis.

## 1. Claim surfaces being tested

The following are candidate claim surfaces for research screening, not approved novelty claims:

- **C1 — Luggage-body-relative motion compensation:** estimate / compensate the luggage pose and motion so environmental observations are attributed to sectors in a consistent luggage coordinate frame.
- **C2 — Timing uncertainty propagation:** represent timestamp offset, drift and uncertainty, and propagate them into the confidence / observability of spatial attribution.
- **C3 — Evidence-state semantics:** distinguish OBSERVED, DEGRADED and UNKNOWN so missing, occluded or failed sensing is not treated as evidence of absence or safety.
- **C4 — Energy-constrained sensing policy:** choose sensing / compute activity under a declared energy budget while reporting the resulting coverage, latency, attribution quality and abstention.
- **C5 — Joint reproducible benchmark:** use deterministic ground truth to jointly vary trajectory, dynamic objects, clock error, occlusion, sensor dropout, correlated faults and energy budgets.

No claim is made that these features, alone or in combination, are new.

## 2. Claim-to-reference matrix

| Candidate surface | Closest reference and pinpoint | What is already disclosed / established | N02 boundary and current assessment |
|---|---|---|---|
| Luggage-mounted environmental sensing and alerts | CN110367665B, claims 1–7 | Multiple luggage-mounted environmental sensors, CPU, battery, display, Bluetooth/client notifications and threshold alerts; claim 5 includes power management. | Generic sensorized luggage, battery-powered sensing, threshold alerts and generic power management are excluded as novelty claims. |
| Luggage-relative target / obstacle position, camera + proximity + UWB | WO2020147110A1, claims 1–2, 5–8, 12 and 22–32 | UWB target tracking relative to luggage; camera / laser / proximity obstacle sensing; direction and side determined using AoA and TDoA; coordinated luggage motion. | Generic luggage-relative positioning, camera/proximity/UWB obstacle sensing, directional attribution and follow/avoid control are already close prior art. N02 must not claim these broadly. |
| Luggage proximity direction and follow modes | US10423159B1, claims 1–2 and dependent claims | Proximity sensors detect object direction; CPU transitions between side-follow and rear-follow modes. | Generic direction-aware proximity sensing on luggage and follow-mode logic are excluded. |
| Multimodal luggage obstacle regions, UWB sectors and 3D obstacle direction | CN120010496A / granted family CN120010496B, claims 1–2 and 8–10 | Time-difference, echo-time and image data; image-derived obstacle region; UWB sensing range mapped to UWB sectors; regional binding; 3D obstacle coordinates and direction; local grid and path planning. | This is a particularly close comparator. N02 cannot claim multimodal luggage obstacle sensing, sector mapping, obstacle-direction estimation or path planning in broad terms. Exact granted-claim wording and prosecution file still require official-record verification. |
| Timestamp offset / uncertainty in camera–IMU fusion | Voges & Wagner, IROS 2018, “Timestamp Offset Calibration for an IMU-Camera System Under Interval Uncertainty” | Explicit estimation and bounded representation of timestamp offset uncertainty for camera–IMU fusion, using simulated and real data. | Timestamp-offset estimation and uncertainty representation alone are not novel. A N02 contribution would need a demonstrably distinct downstream effect on luggage-relative attribution / observability, not merely reuse calibration. |
| Energy-aware adaptive sensor fusion | Malawade et al., EcoFusion, DAC 2022 | Context-adaptive sensor fusion with joint energy/performance optimization for autonomous-vehicle perception. | Energy-aware fusion and joint energy/perception optimization alone are not novel. A luggage domain transfer is insufficient. |
| Runtime reconfiguration / sensor and compute energy | Zhang et al., CARMA, arXiv 2023 | Context-aware runtime reconfiguration of sensor-fusion computation, including energy savings through sensor / model-component clock gating. | Dynamic sensor or compute activation under energy constraints is already an established research direction. Must compare policy and objective, not merely rename it. |

## 3. Preliminary disposition by candidate claim

| ID | Candidate claim | Disposition | Required proof before reconsideration |
|---|---|---|---|
| C1 | Motion-compensated environmental attribution in luggage-body coordinates | **NARROW / HOLD** | Define coordinate frames, transform chain, motion model and uncertainty. Compare directly with established ego-motion compensation, SLAM and asynchronous fusion baselines. Demonstrate a task-specific attribution failure that existing methods do not resolve. |
| C2 | Propagate timestamp uncertainty into sector attribution / observability | **NARROW / HOLD** | Compare point-estimate time alignment against interval / probabilistic time uncertainty; show measurable calibration or risk–coverage improvement beyond prior timestamp-calibration methods. |
| C3 | OBSERVED / DEGRADED / UNKNOWN evidence-state output | **POTENTIAL SYSTEM REQUIREMENT; NOVELTY UNPROVEN** | Define machine-testable state transitions and prove that dropout, occlusion, clock faults and common-cause failures cannot silently become “no hazard” or “safe”. Search abstention, fault diagnosis, OOD and safety-monitoring prior art. |
| C4 | Energy-budgeted sensing / compute policy | **NARROW / HOLD** | Compare against EcoFusion, CARMA and energy-aware robotics baselines using measured or defensibly modeled energy, latency, coverage, calibration and attribution performance. |
| C5 | Joint deterministic benchmark | **POTENTIAL RESEARCH CONTRIBUTION; NOVELTY UNPROVEN** | Publish a reproducible scenario taxonomy, exact ground-truth equations, split rules and baseline results. Show that the benchmark tests a gap not already covered by existing robotics / sensor-fusion benchmarks. |

## 4. Candidate research question after narrowing

**RQ-N02 (provisional):** Under constrained sensing and compute budgets, how does explicit propagation of luggage motion and inter-sensor timing uncertainty affect the calibration and coverage of luggage-body-relative environmental evidence attribution when sensors are occluded, delayed or degraded?

This question is narrower than generic obstacle detection or luggage autonomy. It is still a hypothesis; the prior-art screen has not established novelty.

### Falsifiable hypotheses (not results)

- **H1:** Under controlled motion and timestamp perturbations, a method that propagates motion and timing uncertainty will produce better-calibrated sector attribution / abstention than a point-estimate, uncompensated baseline.
- **H2:** Under controlled occlusion and sensor faults, explicit observability states will reduce false “no-evidence” outputs compared with a baseline that treats unavailable measurements as negative observations.
- **H3:** Under matched energy budgets, an adaptive policy can trade coverage and latency against energy while maintaining a reported risk–coverage curve. No performance advantage is assumed.

## 5. Minimum experiment matrix required to test the candidate gap

| Factor | Controlled levels / perturbations | Ground-truth source |
|---|---|---|
| Luggage motion | Static; translation; yaw rotation; combined trajectory; abrupt motion | Scripted simulator pose, velocity and analytic transforms |
| Dynamic environment | Static obstacle; crossing object; approaching object; multiple objects | Declared object geometry and scripted trajectories |
| Time alignment | Zero offset; fixed offset; drift; jitter; missing / reordered timestamps | Injected clock parameters and exact simulator time |
| Visibility | Clear; partial occlusion; full occlusion; camera unavailable | Ray / geometry visibility calculation and declared sensor state |
| Sensor faults | Dropout; stuck value; noise increase; delayed stream; correlated failure | Deterministic fault schedule and sensor-state metadata |
| Energy | Fixed sensing budget; low / medium / high budget; activation cost variation | Declared per-modality and per-compute cost model; clearly label modeled vs measured energy |
| Output state | OBSERVED; DEGRADED; UNKNOWN | Deterministic observability rules, never model predictions as GT |

**Required baselines:** (B0) static / uncompensated sector assignment; (B1) motion compensation with point timestamps; (B2) timestamp-aware fusion without energy adaptation; (B3) energy adaptation without uncertainty propagation; (B4) proposed combined method. Implement only after the protocol is approved.

**Required metrics:** sector attribution accuracy on observable cases; calibration error; risk–coverage / abstention curve; false-negative rate under known observability; UNKNOWN precision and coverage; temporal consistency; latency; compute use; modeled energy and, later, measured energy. Report each sensor-fault family separately.

**Split policy:** split by scenario family and trajectory seed, not random adjacent frames. Keep test trajectories and fault combinations unseen during development.

## 6. Ground-truth and implementation constraints

- No human annotation, manual label correction or AI pseudo-labels.
- Ground truth only from declared simulator geometry, scripted state, exact pose / velocity / transform, deterministic visibility, timestamp injection, sensor-fault schedule and metadata.
- AI predictions must never become ground truth. If observability is not established, label UNKNOWN.
- Keep synthetic results separate from any physical test.
- The existing six-scene 2D SVG generator is an illustrative fixture only. It is **not** a calibrated camera / IMU / UWB / depth simulator and does not implement the proposed motion, timing, energy or multimodal fault experiments.
- Do not claim measured energy from a software cost model. Mark it as modeled until measured on a real target device.
- Avoid identity recognition, traveller profiling and unnecessary retention of raw audio/video. No claim of guaranteed hazard detection or safety.

## 7. Gate status

| Gate | Status | Evidence |
|---|---|---|
| G1 Novelty | **HOLD / NOT CLEARED** | Close luggage patents and established timestamp / energy-aware fusion work identified. Claim-level comparison started; full family, prosecution and citation-chain review incomplete. |
| G2 Data rights | **HOLD / NOT APPROVED** | No external dataset rights package approved. Initial simulator can be synthetic-only. |
| G3 Ground truth | **PROPOSED** | Deterministic rules specified at concept level; no calibrated multimodal simulator implemented. |
| G4 Protocol | **PROPOSED / NEEDS FORMAL REVIEW** | Candidate RQ, hypotheses, factors, baselines and metrics documented; not executed. |
| G5 Experiments | **NOT RUN** | No new experiment or benchmark run in this task. |
| G6 Independent validation | **NOT RUN** | No independent reproduction. |
| G7 Q1 readiness | **NOT ASSESSED** | Novelty, protocol and evidence gates remain open. |

## 8. Follow-up work before G1 can move

1. Retrieve official patent-register records, complete family members, granted claims, prosecution / examination documents and current legal status for the luggage patents. Google Patents status labels are informational and not legal conclusions.
2. Expand searches across patents and non-patent literature for ego-motion compensation, asynchronous sensor fusion, observability-aware fusion, sensor dropout, abstention / UNKNOWN semantics and energy-constrained perception.
3. Read full papers and cited-by chains for the timestamp-uncertainty and energy-aware fusion references; add closer methods and benchmark papers.
4. Build a second matrix at the *individual limitation* level, distinguishing what each single reference discloses from any proposed combination. Do not infer a patent-law conclusion from a feature checklist.
5. Have a qualified patent professional assess claim scope / jurisdiction / freedom-to-operate if commercial decisions depend on it.

## 9. Sources

### Patent documents
- WO2020147110A1, *Smart luggage system with ultra-wideband based target tracking system*, claims 1–8, 12, 22–32: https://patents.google.com/patent/WO2020147110A1/en
- US10423159B1, *Smart self-driving systems with side follow and obstacle avoidance*, claims 1–2 and dependent claims: https://patents.google.com/patent/US10423159B1/en
- CN120010496A / CN120010496B family, *Intelligent luggage obstacle avoidance method and system based on wireless sensor*, claims 1–2 and 8–10: https://patents.google.com/patent/CN120010496A/en
- CN110367665B, *A smart suitcase with environmental perception function*, claims 1–7: https://patents.google.com/patent/CN110367665B/en

### Research papers
- Voges & Wagner, *Timestamp Offset Calibration for an IMU-Camera System Under Interval Uncertainty*, IROS 2018: https://raphael-voges.de/publication/voges-2018-b/
- Malawade et al., *EcoFusion: Energy-Aware Adaptive Sensor Fusion for Efficient Autonomous Vehicle Perception*, DAC 2022: https://doi.org/10.1145/3489517.3530489
- Zhang et al., *CARMA: Context-Aware Runtime Reconfiguration for Energy-Efficient Sensor Fusion*, 2023: https://arxiv.org/abs/2306.15748

**Search limitations:** This matrix uses publicly indexed patent and paper records. It is not exhaustive, does not establish priority or legal status independently, and does not assess validity, infringement, patentability or freedom to operate. Patent claim interpretation depends on the full record and jurisdiction.
