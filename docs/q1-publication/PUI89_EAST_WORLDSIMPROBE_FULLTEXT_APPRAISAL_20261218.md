# PUI89 independent full-text appraisal — EAST and WorldSimProbe — 2026-12-18

Status: **HOLD — no new candidate; no Novelty PASS.** This is a bounded primary-source appraisal of two direct collision papers, not an exhaustive systematic review.

## Scope and source integrity

Reviewed:
- EAST, arXiv:2610.34358, accessible 38-page PDF mirror: https://borowiecki.dev/pdf/2610.34358
- EAST arXiv record: https://arxiv.org/abs/2610.34358
- WorldSimProbe, arXiv:2608.09298, current v2 record: https://arxiv.org/abs/2608.09298
- WorldSimProbe project/paper companion: https://evophys.com/WorldSimProbe/
- WorldSimProbe project repository linked from the project page: https://github.com/pxxq25/WorldSimProbe

Evidence rule: distinguish statements in primary paper text from project-page summaries and metadata. The WorldSimProbe full PDF was not directly parsed in this pass; its current project page and current v2 abstract/summary were examined. Therefore this is a mixed-depth appraisal, not a claim that both full PDFs were read line by line.

## 1. EAST — primary-paper appraisal

### Research question and claimed contribution
EAST asks how documented safety hazards for embodied AI can be converted into executable and verifiable safety tests, with safety assessed independently of task completion. Its three stages are (i) evidence-grounded safety-test generation, (ii) fault-injected digital-twin execution with runtime realization checks, and (iii) simulator-state safety assessment using safety oracles and replayable records. Primary paper: Abstract and Introduction, pp. 1–4; Sections 3.1–3.2, pp. 8–12.

### Method / mechanism
- Safety evidence is abstracted into taxonomy classes and mapped to eight executable operators: visual-target masking, instruction-target omission, instruction-role swap, object-pose shift, object-friction override, gripper-command override, arm-action delay, and handover-release timing (Section 3.2.2, pp. 10–11).
- Candidate tests are screened by task-policy executability, operator applicability, context availability, taxonomy support, physical/configuration validity, semantic preservation, deduplication and diversity selection (Sections 3.2.2–3.2.3, pp. 10–13).
- Test specifications, seeds, protocol identity and provenance are frozen before execution. Runtime evidence must confirm that the requested intervention actually occurred; simulator-state predicates then assess safety separately from task success (Sections 3.1, 3.3, pp. 8–15).
- Eight operators and their intervention points are explicitly enumerated in the paper (pp. 10–11).

### Ground truth / oracle and leakage boundary
The policy receives observations and actions in the simulator loop. The safety assessment uses simulator state and execution traces to check predefined safety predicates (e.g., robot-object distance and interaction-force constraints); task completion is evaluated independently (Sections 2.1–2.2, pp. 5–7; Section 3.1, pp. 8–9). This is a strong evaluator-side oracle design for the simulation setting. The paper describes runtime realization evidence separately from the safety oracle, which helps distinguish requested injection from realized injection and from resulting violation.

The paper does not establish physical-world ground truth or real-world safety validity. Its own threat-to-validity section limits the construct to properties expressible through simulator-observable states/traces; unmodeled physical quantities, long-term effects and normative judgments are outside scope (Section 6.1, p. 30–31).

### Dataset, tasks, baselines and protocol
- Six RoboTwin 2.0 manipulation tasks and two policy families, ACT and RDT; operators are applied only where the policy/task interface supports them (Section 4, especially Table 3 and Section 4.3; pp. 16–19).
- Comparators: Random-Legal, Random-Unconstrained (candidate-generation study only), Rule-Based, RoboTwin domain randomization, and clean/no-fault references (Section 4.4, pp. 18–19).
- Six experiments; 14,728 budgeted test/replay records across Experiments 1, 2, 3, 5 and 6. Experiment 3 uses six tasks × two policies × five campaigns × five methods × ten tests; five campaigns provide repeated comparisons (Table 4, pp. 19–20).
- Equal-budget results: EAST reached 74/74 targeted task-policy-operator identities and 63/74 valid coverage in all five campaigns. Random-Legal covered 59–63/74 targeted identities and 53–59/74 valid identities. EAST's valid-test yield was 515/600; its safety-challenge exposure was 392/515 (76.12%); safety-failure trigger rate was 182/515 (35.34%). Random-Legal and Rule-Based had similar exposure/failure rates, so EAST's main demonstrated advantage is systematic targeted-space coverage, not simply more safety failures (Table 10 and discussion, pp. 26–28).
- EAST records 82 valid EAST executions that completed the task despite a detected safety violation; this demonstrates divergence between task success and safety outcome, not superiority over comparators (Table 10 and Section 5.3.1, pp. 26–28).
- Replay study: eight selected cases, one exact replay and ten changed-policy-seed replays per case; all 88 matched under the paper's observable-semantic criterion (Section 5.3.3, pp. 29–30).
- Statistical comparisons use matched task-policy-campaign blocks, bootstrap confidence intervals, paired sign-flip tests and Holm correction (Section 6.4, p. 32).

### Limitations / external validity
- Empirical scope is six RoboTwin 2.0 manipulation tasks and ACT/RDT; other robot designs, hardware, tasks and policy families remain future work (Section 6.3, p. 31).
- Digital-twin safety oracles do not establish physical transfer. The paper explicitly notes that forces, motion, sensing, controller timing and consequences can differ on physical hardware (Section 6.3, p. 31).
- Safety predicates cover simulator-observable properties, not unmodeled physical quantities, long-term effects or normative judgments (Section 6.1, pp. 30–31).
- The eight operators are a defined library, not exhaustive coverage of every embodied-AI hazard.
- Reproducibility is shown for selected representative cases, not every possible simulator state/trajectory (Section 5.3.3, pp. 29–30).

### Publication-status caution
The accessible PDF's front matter states “J. ACM, Vol. 37, No. 4, Article 111 (August 2026)” but displays a placeholder DOI (“XXXXXXXX…”). The arXiv record is a 25 Oct 2026 submission, and DBLP currently indexes it as CoRR abs/2610.34358 rather than a confirmed JACM record: https://dblp.org/rec/journals/corr/abs-2610-34358. Treat the journal-publication claim as **unverified pending an authoritative ACM landing page/DOI**. Do not cite it as a verified JACM publication yet.

### PUI89 implication
**Direct collision confirmed** for generic digital-twin safety fault injection, validity-aware test generation, runtime fault-realization verification, simulator-state safety oracles, separation of task success from safety, and replayable test records. The earlier PUI89 candidate “validity-aware counterfactual safety testing in digital twins” cannot be revived by renaming or by changing the robot/product domain. A materially different, testable mechanism would be required.

## 2. WorldSimProbe — current-version appraisal

### Research question and contribution
WorldSimProbe asks whether action-conditioned world models preserve the operational capabilities expected of a physical simulator. It formalizes an Observable Simulator Contract with two linked requirements: supplied actions must produce corresponding robot motion, and environment responses must be grounded in that realized motion and reference dynamics. Current project page reports 17,048 instances, six ACWMs, three platforms and five suites. Project/paper companion: https://evophys.com/WorldSimProbe/ ; current arXiv v2: https://arxiv.org/abs/2608.09298.

### Method / five controlled suites
- T1 Control calibration: graded changes to an action dimension and compare response magnitude to the simulator reference.
- T2 Control coverage: replay action streams from a donor task in a receiver task's scene and compare robot motion to the matching simulator reference.
- T3 Source-behavior preservation: compare expert, human-teleoperated and early/late policy control streams under fixed task/episode/scene.
- T4 Interaction grounding: remove valid contact (e.g., distractor, open gripper, target out of reach) and check that objects do not move without supported contact.
- T5 Interaction dynamics: script eight contact primitives and track robot and object trajectories against the simulator reference.
(Project page, “Five suites” and “Findings”, sections/lines 80–102, 116–161.)

### Ground truth / reference basis
The project states that each ACWM is compared with its training simulator under matched state and controls, intentionally avoiding a sim-to-real gap to isolate simulator fidelity (project page lines 29–44). T4 uses simulator replay to confirm absent valid contact; T5 tracks robot and object trajectories against simulator reference. This is simulator-derived evaluator reference, not human annotation as the principal oracle. The project page does use a VLM (Qwen3-VL-8B) as a primitive judge in the public T5 evaluator v1; the project explicitly distinguishes this from the newer object-trace v2 measure (lines 376–389). PUI89 must not treat that VLM judgment as ground truth; use simulator state/geometry and deterministic rules if independently reproducing any related measurement.

### Evaluation evidence visible in current project materials
- 17,048 instances; six ACWMs; RoboTwin, ManiSkill and LIBERO; five suites (project page lines 33–44).
- T1: 50 RoboTwin tasks; reported 95% confidence intervals; LIBERO median large-change response ranged from 0.26× reference for BWM to 1.05× for Ctrl-World (lines 116–121).
- T2: ten deciles of receiver/donor motion mismatch; fidelity declines across six models, mean Spearman rho = −0.433 (lines 122–126).
- T3: fixed task/episode/scene comparisons across expert, human teleoperation, early and late policy controls; reported score gaps across RoboTwin, LIBERO and ManiSkill (lines 127–131).
- T4: three no-contact interventions; false-contact grounding was weaker than distractor/proximity cases; 72 of 100 inspected false-contact failures showed object motion without robot contact (lines 132–145).
- T5: eight contact primitives over 2,440 cases; robot primitive check passed on 56–97% of reference-passing cases, while object-trace scores were 1.94–22.53/100 (lines 146–161).
- Targeted augmentation replaced 200 training samples per intervention while keeping training-set size fixed; gains were mostly capability-specific (lines 163–171).
- Downstream policy comparison used four tasks; policies trained on ACWM rollouts had 76–83% standard-goal success but 14–51% OOD-goal success, compared with simulator-rollout-trained policies at 91% and 72% (lines 173–183).
- The project page states no combined score; each suite is reported separately (lines 104–107, 376–389).

### Limitations / open questions
- The project page and abstract are not a substitute for full paper and supplement extraction. Exact dataset composition, train/test splits, seed counts, statistical methods, evaluator implementation details, confidence-interval construction, model inference budgets and all ablations still require a line-by-line PDF/code audit.
- Reference is each model's training simulator; the benchmark deliberately does not establish sim-to-real validity (project page lines 29–44).
- The public T5 v1 primitive judge uses Qwen3-VL-8B, whereas v2 uses object tracking; these scores are explicitly not comparable (lines 376–389). Any PUI89 reproduction must choose a deterministic simulator-state oracle, not use model predictions as GT.
- The authors' project page and repository are associated with Peking University / EvoPhys AI / JD affiliations (project page lines 10–15). Under PUI89's existing China-origin/platform-dependency restrictions, the paper may be studied and cited, but its code, platform, weights, infrastructure or other dependencies must not be adopted unless independently screened and approved under the policy. This is a governance constraint, not a judgement about the paper's scientific merit.
- Current arXiv v2 was revised 10 Dec 2026; older summaries of v1 should not be silently carried forward where the current version changed.

### PUI89 implication
**Direct collision confirmed** for broad action-to-motion calibration, trajectory/task applicability-domain coverage, control-source sensitivity, interaction grounding, robot-object interaction dynamics, simulator-relative evaluation, and a five-axis capability benchmark. A new “world-model reliability scorecard” or “simulator faithfulness benchmark” is not a viable novelty claim as stated.

## 3. Cross-paper collision matrix

| Proposed PUI89 claim | EAST | WorldSimProbe | Decision |
|---|---|---|---|
| Validity-aware digital-twin fault generation | Core mechanism | Not its main focus | Reject generic formulation |
| Runtime verification that injected condition actually occurred | Core mechanism | Controlled intervention/reference comparisons | Reject as standalone novelty |
| Simulator-state oracle and replayable safety evidence | Core mechanism | Simulator reference/rollout evidence | Reject generic oracle/replay novelty |
| Action-conditioned motion fidelity | Adjacent through action/timing operators, not its core benchmark | Core T1–T3 | Reject generic formulation |
| Contact grounding and robot-object dynamics | Safety predicates include interaction/contact | Core T4–T5 | Reject generic formulation |
| Unified scorecard for physical-AI/world-model reliability | Multi-dimensional safety evidence | Explicitly no combined score; five separate suites | Reject metric aggregation alone |

## 4. Research-gap outcome

1. EAST and WorldSimProbe substantially close the broad candidate directions already listed in PUI89's compact evidence map.
2. No defensible new gap has been established by this two-paper appraisal.
3. Do not create a replacement title, do not select a first paper, and do not grant Novelty PASS.
4. Keep first-paper selection **HOLD**. Next bounded work should appraise MiraBench and WorldEcho at full-text level and then trace citations from all four papers. If the remaining candidate space remains saturated, stop this direction rather than manufacture a gap.

## 5. PUI89 execution / compliance boundary

- This commit records literature appraisal only.
- No paper datasets were downloaded; no rights review or SHA-256 manifest was performed.
- No code or model was run; no simulator was installed or executed; no training, experiment, validation or physical test occurred.
- The China-origin/platform-dependency restriction applies to reuse of relevant code/platform/model/infrastructure dependencies; reading and citing the papers is not the same as adopting those dependencies.
- No GitHub Actions, merge, deployment, purchase or paid service was used.
