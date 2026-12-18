> **H01 SCOPE SUPERSESSION NOTICE (19 December 2026):** The H01 section in this focused collision audit concerns the former occupancy topic and is no longer the active H01 research scope. Do not use that section as the current H01 definition or as novelty evidence for the new topic. Use `Adaptive Household Activity and Appliance-State Estimation` in the Canonical 11-Topic Registry and the new H01 scope-change record. Novelty screening for the new scope remains HOLD / NOT YET SCREENED.

# H01 / H02 / V02 — Focused Literature Collision Audit Addendum

Date: 18 December 2026  
Version: 0.1.0  
Status: targeted publisher/primary-source inspection; not a completed systematic review.

## Scope and method

This addendum deepens three topics identified as high-overlap in the all-12 scan. Publisher pages, primary scholarly records and available abstracts/section text were inspected. Some publisher full texts remain access-restricted or blocked; those are explicitly not treated as fully reviewed. This is a targeted evidence check, not PRISMA screening.

## H01 — Privacy-Preserving, Identity-Free Perception for Shared Residential Common Areas

### Additional closest work

1. Wang, Campbell & Heydarian (2023), *Building performance simulations can inform IoT privacy leaks in buildings*, Scientific Reports 13, 7602. DOI: [10.1038/s41598-023-34450-y](https://doi.org/10.1038/s41598-023-34450-y). The paper reports that indoor environmental-quality sensors can reveal occupancy and sensitive information, including identity and screen information, and explores physics-based simulation and sensor-placement choices to quantify inference exposure.
2. Zou et al. (2023), *IoTBeholder: A Privacy Snooping Attack on User Habitual Behaviors from Smart Home Wi-Fi Traffic*, Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies 7(1), Article 43. DOI: [10.1145/3580890](https://doi.org/10.1145/3580890). The record describes a real testbed with 23 IoT devices and inference of device activities, household habits and automation rules from Wi-Fi traffic.
3. *An investigation of the private-attribute leakage in WiFi sensing* (2024), High-Confidence Computing 4(4), 100209. DOI: [10.1016/j.hcc.2024.100209](https://doi.org/10.1016/j.hcc.2024.100209). The paper reports inference of private attributes such as height, weight and gender from Wi-Fi sensing data.
4. *PRASH: A Framework for Privacy Risk Analysis of Smart Homes* (2021), Sensors 21(19), 6399. [Publisher page](https://www.mdpi.com/1424-8220/21/19/6399). It formalizes a smart-home threat model, attack paths and occupant profiling risks.
5. Jeong & Park (2025), *Privacy-preserving labeling-free occupancy counting sensor based on ToF camera and clustering*, ETRI Journal. DOI: [10.4218/etrij.2025-0022](https://doi.org/10.4218/etrij.2025-0022). This was already listed in the parent audit.

### Implication

“Identity-free”, “no face recognition”, “no video storage”, or occupancy-only output are not sufficient novelty or privacy claims. Side channels and environmental sensing can reveal occupancy patterns, habits and sensitive attributes. H01 needs a declared attacker model and quantitative privacy tests, not just a sensor choice.

### Required research definition

- Define protected assets: identity, re-identification/linkability, presence/absence, occupancy schedule, activity/habit patterns and sensitive attributes.
- Define attackers and access: local observer, compromised device, network observer, retained telemetry, repeated observations and auxiliary information.
- Define output/task utility separately from leakage. Do not assume that low-resolution or non-image sensors are inherently anonymous.
- Test inference attacks using only lawfully usable, non-sensitive or synthetic data. Do not collect real household personal data without lawful basis and privacy safeguards.
- Report attack success (e.g. AUC/F1 where appropriate), leakage under repeated observations, utility, retention exposure and privacy–utility trade-off.
- Evaluate data minimization, local processing, retention limits and deletion behavior as system properties; these are not substitutes for measured attack resistance.

### Candidate defensible contribution (hypothesis, not established)

A reproducible *privacy leakage evaluation protocol* for identity-minimized residential sensing that measures both intended occupancy utility and unintended inference/linkability under explicit threat models, using deterministic synthetic building/sensor traces and independently specified ground truth. The novelty claim must be compared against PRASH, IoTBeholder, the environmental-sensor leakage study and ToF occupancy systems.

**Decision:** HOLD pending a full threat-model comparison and a demonstrable measurable contribution beyond sensor substitution or “no face recognition”.

## H02 — Uncertainty-Aware Human-Aware Indoor Navigation and Safe-Hold Decisions

### Additional closest work

1. *Bridging Requirements, Planning, and Evaluation: A Review of Social Robot Navigation* (2024), open full-text record: [PMC article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11086376/). The review organizes requirements around physical safety, perceived safety, motion naturalness and social norms, and reviews perception, planning, datasets, simulators and benchmarks. The browser could not retrieve the full text during this pass; only the available indexed article text was inspected.
2. Akhtyamov et al. (2025), *Social robot navigation through constrained optimization: A comprehensive study of uncertainty-based objectives and constraints in the simulated and real world*, Robotics and Autonomous Systems 183, 104830. DOI: [10.1016/j.robot.2024.104830](https://doi.org/10.1016/j.robot.2024.104830). Publisher abstract and page sections were inspected. The work evaluates stochastic human-motion prediction and uncertainty-aware objectives/constraints in MPC in simulation and real-world settings, and reports adaptive constraints as an important enhancement.
3. *Quantitative Metrics for Benchmarking Human-Aware Robot Navigation* (2023), IEEE Access 11, 79941–79953. DOI: [10.1109/ACCESS.2023.3299178](https://doi.org/10.1109/ACCESS.2023.3299178). The publisher record describes a benchmark with task and social metrics, accounting for imperfect human tracking, tested in simulation and with a TIAGo robot.
4. *Safe Planning in Dynamic Environments Using Conformal Prediction* (2023), IEEE Robotics and Automation Letters 8(8), 5116–5123. DOI: [10.1109/LRA.2023.3292071](https://doi.org/10.1109/LRA.2023.3292071). The publisher record describes conformal prediction regions used in MPC for safety in dynamic environments, demonstrated in CARLA with pedestrians.
5. Akhtyamov et al. (2025) is particularly close to any broad claim that uncertainty-aware human-aware navigation or adaptive safe constraints are new.

### Implication

Uncertainty-aware social navigation, adaptive constraints, quantitative human-aware metrics and conformal safe planning all predate this proposal. “Stop when uncertain” is also too broad to stand as novelty without a precise operational rule, failure taxonomy and evidence that it improves safety without unacceptable unnecessary stops.

### Required research definition

- Define Safe-hold as a *decision state* with explicit entry, persistence, release and escalation rules—not merely a low-confidence threshold.
- Separate perception uncertainty, human-motion uncertainty, localization uncertainty, stale/missing sensor evidence and conflicting modalities.
- Define a reference oracle for simulated scenarios from deterministic human-agent trajectories and geometry; keep synthetic results distinct from any future physical evidence.
- Primary outcomes: false-safe-go rate, collision/near-collision rate under scenario assumptions, unnecessary-hold rate, time-to-safe-stop, recovery/release latency and task completion.
- Compare against deterministic collision avoidance, uncertainty-aware MPC/adaptive constraints, and a calibrated/conformal baseline where implementation and license permit.
- Include counterfactual matched scenarios: same geometry with changed human motion, occlusion, sensor dropout, stale tracks and conflicting detections.
- Do not claim real human comfort or social acceptability from simulator metrics alone; these normally require appropriately designed human-subject evidence.

### Candidate defensible contribution (hypothesis, not established)

A formally specified *evidence-state transition and safe-hold protocol* that distinguishes “safe to proceed”, “hold for evidence”, and “degraded/stop” using measurable freshness, consistency and coverage conditions, evaluated against established uncertainty-aware MPC and conformal safe-planning baselines. Novelty depends on proving a new and useful decision contract, not simply adding a stop action.

**Decision:** HOLD. The nearest prior work is strong; only proceed if the evidence-state protocol is clearly distinct and can be evaluated with independent deterministic references.

## V02 — ECHO-Safe: Evidence-Conditioned Self-Challenging Intelligence for Reliable Road-Hazard Warnings

### Additional closest work

1. *Safe Planning in Dynamic Environments Using Conformal Prediction* (2023), IEEE RA-L. DOI: [10.1109/LRA.2023.3292071](https://doi.org/10.1109/LRA.2023.3292071). Conformal prediction regions are used to support safety guarantees for MPC under dynamic-agent uncertainty.
2. Seo, Nakamura & Bajcsy (2025), *Uncertainty-aware Latent Safety Filters for Avoiding Out-of-Distribution Failures*, Proceedings of the 9th Conference on Robot Learning, PMLR 305, 4442–4472. [PMLR paper](https://proceedings.mlr.press/v305/seo25a.html). The paper calibrates epistemic uncertainty with conformal prediction and uses reachability in an augmented latent/uncertainty state to address known and unseen failures; simulation and hardware experiments are reported.
3. Araújo et al. (2024), *The Road to Safety: A Review of Uncertainty and Applications to Autonomous Driving Perception*, Entropy 26(8), 634. DOI: [10.3390/e26080634](https://doi.org/10.3390/e26080634).
4. *Uncertainty-Aware LiDAR-Camera Autonomy via Conformal Prediction and Principled Abstention* (IEEE COINS 2025). [IEEE record](https://ieeexplore.ieee.org/abstract/document/11125785).
5. Mao et al. (2024), *How safe am I given what I see? Calibrated prediction of safety chances for image-controlled autonomy*, PMLR 242. [PMLR paper](https://proceedings.mlr.press/v242/mao24c.html).

### Implication

Calibration, OOD detection, conformal prediction, abstention and uncertainty-aware safety filters are already established. V02 cannot claim these ingredients, individually or in combination, as its core novelty without a much more specific distinction.

### Required research definition

- Define the warning object and the evidence contract: which measurable cues support which hazard claim, for what time horizon, and with what freshness/coverage requirements.
- Distinguish model uncertainty from *evidence insufficiency*: missing sensor, stale evidence, sensor disagreement, unobserved critical region, unsupported causal cue and contradictory temporal sequence.
- Define a deterministic challenge generator that creates matched counterfactuals while holding the underlying hazard state fixed and altering evidence availability/consistency.
- Define outputs: issue warning, downgrade warning, request more evidence, or abstain. Make the action thresholds explicit and frozen before the locked evaluation.
- Primary measures: unsupported-warning rate, missed-hazard rate, warning lead time, calibration/coverage, abstention rate and worst-condition performance.
- Compare against calibrated classifier, conformal prediction/abstention, OOD detector and uncertainty-aware safety-filter baselines.
- Ensure the ground-truth hazard state is supplied by simulator physics/geometry or independently measured sensor state—not by the same model being evaluated.

### Candidate defensible contribution (hypothesis, not established)

A *claim-to-evidence verification protocol* for road-hazard warnings, with deterministic counterfactual tests for evidence freshness, modality agreement, spatial coverage and temporal consistency. The paper would need to show that this protocol reduces unsupported warnings at a controlled missed-hazard/latency cost beyond strong calibration, conformal and OOD baselines.

**Decision:** HOLD. Strong collision with existing uncertainty-aware safety filters; do not frame as “new abstention” or “new OOD detection”.

## Cross-topic decisions

| Topic | Updated decision | Reason |
|---|---|---|
| H01 | HOLD | Environmental/IoT sensing can leak habits and private attributes; require explicit threat model and leakage metrics. |
| H02 | HOLD | Uncertainty-aware social MPC, adaptive constraints, benchmarks and conformal safe planning already exist. |
| V02 | HOLD | Conformal abstention and OOD-aware latent safety filters already exist; evidence contract must be differentiated. |

## Evidence inspected and limitations

- Publisher page/abstract/sections inspected for Akhtyamov et al. 2025; the page identifies methods, simulation/real-world evaluation and contribution statements.
- Indexed article text inspected for the 2024 social-navigation review; direct full-text retrieval was blocked by the repository access layer during this pass.
- Publisher/metadata records and abstracts inspected for the smart-home privacy and Wi-Fi sensing studies.
- PMLR paper page/abstract inspected for Seo et al. 2025.
- Publisher record inspected for the IEEE conformal-planning paper.
- This pass does not constitute complete full-text review of every cited work. DOI metadata, version of record, exact methods, supplementary material and rights must be checked before manuscript citation.
- No user data were collected. No real-home, real-human or real-road experiment was performed.
- No model was trained; no dataset or model license was cleared; no Q1 quartile or journal fee was checked.

## Immediate next gate

Before promoting any of H01/H02/V02 from HOLD:
1. Complete full-text reading and reference snowballing for the closest 5–10 works per topic.
2. Produce a claim-by-claim matrix: prior claim, PUI89 proposed claim, method difference, evidence difference, evaluation difference and falsification test.
3. Reject any claim whose only difference is product context, sensor substitution, uncertainty score, abstention threshold or synthetic-data use.
4. Lock a narrow primary endpoint and deterministic independent ground truth.
5. Proceed to experiments only after rights, provenance, compute and data gates pass.
