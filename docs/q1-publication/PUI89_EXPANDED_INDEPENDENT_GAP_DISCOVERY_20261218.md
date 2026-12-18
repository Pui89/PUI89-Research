# PUI89 expanded independent gap discovery — world-model and embodied robotics collision screen — 2026-12-18

Decision: **NO QUALIFIED FIRST-PAPER CANDIDATE. First-paper selection HOLD. No Novelty PASS.**
This is an expanded discovery and bounded primary-source appraisal, not an exhaustive systematic review.

## 1. Scope and methods

Search expansion covered:
- Primary arXiv records and accessible HTML/PDF mirrors for MiraBench and WorldEcho.
- Project and benchmark pages for WorldSimProbe, LongWM-Bench and the World-Model-Benchmarks survey.
- Additional primary benchmark records surfaced by cross-reference search: RoboProbe/RP-Bench, WMEval, XEWorld, H2R-Bench, HandsOn, MultiWorldBench and PlayWorld.
- Cross-checks of evaluation targets, protocol, metric level and data source, rather than title-only keyword matching.

Evidence tiers:
- **Primary full text/HTML sections inspected**: WorldEcho v2 method, evaluation setup and selected appendices; MiraBench accessible paper preview through introduction/evaluator construction.
- **Primary abstract + project/benchmark page**: WorldSimProbe; LongWM-Bench and other newly surfaced benchmarks unless noted.
- **Discovery only**: do not use to assert detailed method novelty or absence.

## 2. MiraBench — collision appraisal

Source: Yang et al., “MiraBench: Evaluating Action-Conditioned Reliability in Robotic World Models,” arXiv:2605.29360 (28 May 2026), https://arxiv.org/abs/2605.29360 ; accessible paper preview https://paperity.org/p/373999616/mirabench-evaluating-action-conditioned-reliability-in-robotic-world-models

### What is already done
- Defines three nested targets: Physics Adherence, Action-Following Fidelity, and Optimism Bias Detection.
- Evaluator construction uses 906 generated videos and 16,704 structured human annotation decisions across four modules: 16-indicator physical consistency, physics-law grading with anomaly tracks, structured action-following judgments, and 18-question optimism-bias diagnosis.
- The human-grounded labels validate module-specific VLM evaluators, which are then scaled across 12 representative model configurations.
- The paper's motivating gap is that plausible-looking video may violate physics, ignore the command, or overwrite a failure-inducing action with hallucinated success.

### PUI89 implication
**Reject** broad action-conditioned reliability, physical plausibility, action-following, failure-preservation and optimism-bias benchmark claims. A synthetic-only dataset or replacing human labels with simulator state would be a methodological difference, not automatically a research contribution; it needs a new measurable property or theory and comparison to MiraBench and WorldSimProbe.

### Evidence boundary
The accessible preview provides the abstract, introduction and evaluator-construction description but not a complete auditable extraction of all experiments, baselines, confidence intervals, limitations or supplement. Do not label this a completed full-paper review. The human-annotation dependency is a major constraint for direct reproduction under PUI89's no-human-annotation policy.

## 3. WorldEcho / WorldSync — full HTML appraisal

Source: Chen et al., “Do Robotic World Models Really Follow Actions? Diagnosing and Aligning Action-Conditioned Generation for Policy Learning,” arXiv:2608.24885v2 (23 Oct 2026), https://arxiv.org/abs/2608.24885 ; accessible HTML https://rt.cindy.cat/index.php?q=aHR0cHM6Ly9hcnhpdi5vcmcv aHRtbC8yNjA4LjI0ODg1djI (canonical arXiv HTML link from the paper record).

### Research question / method
- WorldEcho evaluates demonstrated and four off-expert action-query categories by executing the same action sequence from the same initial simulator state to obtain action-specific ground-truth futures; it evaluates visual integrity and SE(3) end-effector trajectory alignment (Sections 3.3 and 4.1).
- WorldSync improves action following using expanded action coverage, an Action-Forcing Expert (AFE) predicting future end-effector changes, and Intervention-Effect (IE) supervision comparing paired trajectories sharing observation/instruction but differing in action (Sections 3.4.1–3.4.4).
- Experiments use 50 RoboTwin tasks and 1,750 WorldEcho queries across five action categories; component studies use ten tasks. Baselines include CtrlWorld, Cosmos-Predict2.5, Cosmos3, DreamDojo, Motus and LingBotVA; fine-tuning is matched at 40k updates (Sections 4.1–4.2).
- The paper also evaluates policy improvement in simulation and four real-robot tasks across three platforms (Section 4.1 and Appendix A).
- The paper reports that an earlier reproduction of VLAW reduced policy success from 59% to 46% and then 14%, motivating rollout filtering (Appendix C.1).
- Robotic pretraining uses approximately 1,010.87 hours from AgiBot-World-Alpha and DROID (Appendix B / Section 3.4).

### PUI89 implication
**Reject** generic off-expert action-following, action-specific simulator replay, SE(3) action alignment, intervention-effect supervision and world-model action-conditioning claims as novel. WorldEcho already compares generated futures to action-specific simulator GT; WorldSync already adds action coverage, intermediate action grounding and counterfactual/intervention effect supervision.

### PUI89 feasibility / governance
- The paper's reported pretraining and 40k fine-tuning setup is not evidence of zero-cost reproducibility; no PUI89-compatible compute feasibility is established.
- Affiliations and cited data/platform dependencies must be screened under PUI89's China-origin/platform-dependency exclusions before any reuse. Reading and citing is allowed; adoption is not implied.
- This is a literature appraisal only; no code or models were run.

## 4. Additional independent collision discoveries

| Work | What it covers | PUI89 impact | Evidence level in this pass |
|---|---|---|---|
| **RoboProbe / RP-Bench**, arXiv:2611.32152 | Five physical-law metrics: contact fidelity, object persistence, solidity, robot deformation and object deformation; RP-Bench reports 761 human-labeled generated videos and 130 real demonstrations across 239 manipulation tasks / 12 robot datasets. | Reject generic physical-plausibility video judging, contact/persistence/deformation metrics and VLM-assisted physical-law assessment as novel. Human labels also conflict with PUI89 constraints. | Primary PDF first-page/abstract only. |
| **WMEval**, arXiv:2610.33894 | Unity-based physical simulation as GT across nine scenes; action controllability, scene/character consistency, prompt adherence, kinematics, fluid mechanics, physical causality and lighting. | Reject broad simulator-oracle world-model evaluation and generic multi-physics metric suite claims. | Primary abstract only. |
| **XEWorld**, arXiv:2608.05799 | Held-out robot embodiments under matched scenes; separates kinematic distance from visual appearance distance; 25 tasks × 5 robots, held-out robots and paired train/test seeds. | Reject generic cross-embodiment world-model generalization, appearance-vs-kinematics disentanglement and held-out-robot benchmark claims. | Abstract plus accessible detailed section/table excerpt. |
| **H2R-Bench**, arXiv:2608.13049 | Human-to-robot manipulation video generation; task goals, action events, functional contacts, embodiment correctness and video quality; 11 models, six manipulation families, two embodiments. | Reject generic human-video-to-robot-video transfer evaluation and functional-contact/embodiment scorecards. | Primary abstract only. |
| **HandsOn**, arXiv:2610.26765 | Cross-embodiment dexterous manipulation simulator; five arms, six hands, ~200 assets, 18k curated human demonstrations, 66 verified tasks and transfer split. | Signals saturation in general dexterous manipulation transfer benchmarks; PUI89 must avoid another generic multi-task simulation benchmark. | Primary abstract only. |
| **LongWM-Bench** | 300 tasks, target rollouts 60–180 s, 12 world models; sustained control and revisit memory, with visual/motion measures and scene checklists. | Reject generic long-horizon persistence/revisit-memory benchmark claims. | Official project page / abstract. |
| **MultiWorldBench**, arXiv:2610.11723v4 | 495 configurations, seven suites, ten capabilities for independent control, cross-view motion, shared-state sync, persistence, delayed revisit and structural reasoning, with engine GT. | Reject generic multi-view shared-world consistency, state synchronization, and revisit identity claims. | Primary HTML abstract excerpt. |
| **PlayWorld**, arXiv:2608.13552 | Agent-player long-horizon objective evaluation, adaptive actions and VQA rubric across geometry, interaction, out-of-sight evolution and insight evolution. | Reject generic agent-driven interactive world-model evaluation and out-of-sight evolution claims. | Primary HTML abstract excerpt. |
| **A Survey of World Model Benchmarks** (2026 snapshot) | Catalogues 130 representative benchmarks, 108 cross-category; separates target, open/closed-loop protocol, metric level and data source. Reports 80 new benchmarks in 2026. | Establishes that broad world-model benchmark ideation is crowded; use its normalized catalogue as a mandatory citation-mining index, not as proof that every specific gap is closed. | Survey/project page, manuscript snapshot and taxonomy inspected. |

## 5. Consequence for the existing PUI89 registry

This expanded screen strengthens the HOLD decision for:
- C01/C02: appearance classification and geometric localization remain subject to crop/occlusion/3D reconstruction prior-art review; this pass does not clear them.
- S01/S02: generic terrain traversability, vibration/fault diagnosis and uncertainty claims remain on HOLD/REJECT according to the earlier collision records; no new novelty evidence here.
- H01/H02: identity-free occupancy and sensor-fault-aware home hazard detection need a separate domain-specific collision audit; this world-model review does not clear them.
- N01/N02: luggage event reconstruction and privacy-preserving travel perception need a separate domain-specific collision audit; not cleared.
- V01/V02 and M01/M02: road/water hazards, asynchronous fusion, flood depth and two-wheel stability need a separate domain-specific collision audit; not cleared.

No topic is upgraded. No first paper is selected.

## 6. Candidate discovery beyond the world-model benchmark cluster

The new evidence suggests that simply switching from world-model reliability to long-horizon memory, multi-view consistency, cross-embodiment transfer, or physical-plausibility evaluation will not escape the crowded area. A fresh candidate must come from a concrete unresolved operational problem and survive a targeted search in its own field, not from renaming one of these benchmark dimensions.

Priority areas for next independent discovery (not candidate titles and not novelty claims):
1. **Causal observability under sensor common-cause failures** in domestic/industrial monitoring — must distinguish from existing dependency-aware conformal fusion, fault diagnosis and safety-risk frameworks.
2. **Identity-free occupancy under sensor ambiguity and privacy constraints** — must compare against occupancy estimation, device-free localization, radar/thermal sensing, privacy-preserving activity recognition and multi-person occlusion literature.
3. **Geometric uncertainty under partial observability for agricultural manipulation** — must compare against fruit detection, 3D localization, active perception, occlusion reasoning, pose uncertainty and robotic harvesting systems.
4. **Water-depth uncertainty from vehicle/rider viewpoint under refraction, glare and dynamic surface conditions** — must compare against flood-depth computer vision, monocular depth, vehicle/water interaction and two-wheeler stability research.
5. **Luggage event reconstruction from non-identifying inertial/pressure signals** — must compare against smart luggage, activity recognition, IMU event segmentation, baggage tracking and sensor-fusion literature.

These are search directions only. None is a proposed paper until exact closest prior work and a measurable unresolved gap are established.

## 7. Stop conditions and next work

- Continue with cross-domain searches on the five operational areas above, one at a time, with primary-source evidence and citations.
- Do not run all 12 registry topics through superficial keyword searches and call that a review.
- Do not call a gap “novel” merely because the exact product combination is not found.
- A candidate must specify the unresolved question, closest prior art, independent GT, feasible baseline, free compute/data, held-out tests and journal contribution.
- If no candidate survives, report **NO QUALIFIED CANDIDATE** and stop.

## 8. Execution boundary

Literature and project-page review only. No data downloaded, no license/rights approval, no SHA-256 manifest, no code execution, no simulator install/run, no training, no experiment, no validation and no physical test. No GitHub Actions, merge, deployment, purchase or paid resource used.
