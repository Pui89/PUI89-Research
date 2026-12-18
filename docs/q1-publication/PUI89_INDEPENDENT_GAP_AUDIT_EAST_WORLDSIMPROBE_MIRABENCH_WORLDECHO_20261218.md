# PUI89 Independent Research-Gap Audit — EAST, WorldSimProbe, MiraBench, WorldEcho
Date: 2026-12-18
Status: **AUDIT IMPLEMENTED AS DOCUMENTATION; candidate selection remains HOLD. No Novelty PASS.**

## 1. Purpose and scope

This is a bounded full-text appraisal of four high-collision primary works identified in the compact prior-art map. It is not a systematic review, an exhaustive search, or proof that no other work exists. The purpose is to prevent PUI89 from re-proposing already-covered contributions and to establish a repeatable multi-source discovery workflow.

Primary-source entry points:
- EAST, arXiv:2610.34358: https://arxiv.org/abs/2610.34358
- WorldSimProbe, arXiv:2608.09298v2: https://arxiv.org/abs/2608.09298
- MiraBench, arXiv:2605.29360: https://arxiv.org/abs/2605.29360
- WorldEcho / WorldSync, arXiv:2608.24885v2: https://arxiv.org/abs/2608.24885

Evidence labels:
- **Full-text inspected**: relevant method, evaluation, and limitations sections were available and inspected.
- **Primary-source metadata**: title, abstract, version, or repository metadata only.
- **Unverified**: not promoted to a fact or novelty claim.

## 2. Full-text appraisal

### 2.1 EAST — Embodied AI Safety Testing via Systematic Fault Injection in Digital Twins

**Research problem and contribution**
EAST addresses the gap between task success and safety: an embodied policy may complete a task while violating a safety requirement. It converts literature-grounded safety evidence into executable fault-injection tests, verifies that the requested fault actually occurred, then assesses safety from simulator state and execution traces independently of task completion.

**Method**
Three stages: systematic safety-test generation; fault-injected digital-twin execution with runtime realization evidence; simulator-state safety assessment and replayable records. It defines eight operators:
1. visual target masking;
2. instruction target omission;
3. instruction role swap;
4. object pose shift;
5. object friction override;
6. gripper command override;
7. arm action delay;
8. handover release timing.

Applicability, configuration validity, semantic preservation, context compatibility, deduplication, and diversity checks constrain the candidate tests. A requested intervention is not counted as realized merely because it was requested.

**Ground truth / oracle**
Safety outcomes are determined from simulator-observable state predicates and execution traces. Task success is assessed separately. The paper explicitly limits the construct to properties expressible through simulator-observable state and trace predicates; hazards requiring unmodelled physical quantities, long-term effects, or normative judgments are outside the operational scope.

**Evaluation**
Six RoboTwin 2.0 manipulation tasks and two policy families (ACT and RDT); 74 admissible task–policy–operator identities; five matched-budget campaigns. The paper reports all 74 identities targeted and valid evidence for 63 in each campaign. It also reports task-success executions that contained safety violations. Comparators include Random-Legal, Random-Unconstrained, Rule-Based, and other controls. The paper distinguishes challenge exposure, safety violation, task outcome, coverage, behavior signatures, and replay consistency.

**Limitations and feasibility**
- Empirical scope is six manipulation tasks, two policy families, one simulator environment; broader embodiments and physical-hardware transfer are future work.
- The authors state that physical forces, sensing, controller timing, and consequences can differ from simulation.
- Experimental stack: Python 3.10.20, PyTorch 2.4.1, CUDA 12.1, SAPIEN 3.0.0b1, Transformers 4.41.0, NVIDIA RTX 4090 24 GB. This is not a verified zero-cost execution path for PUI89.
- Bibliographic metadata requires verification: the accessible PDF carries a “J. ACM, Vol. 37, No. 4, Article 111, August 2026” masthead and a placeholder DOI string, while the arXiv record says first submitted 25 October 2026. Do not state peer-reviewed publication status until the publisher record and DOI are independently confirmed.

**PUI89 disposition**
**REJECT** generic novelty claims for validity-aware fault injection, fault-realization verification, simulator-state safety oracles, safety-vs-task-success separation, and replayable digital-twin safety records. A different PUI89 product or renamed operator set is not enough. A future study would need a distinct formal safety property, new oracle semantics, new fault class with demonstrated prior-art separation, or a materially different validated setting—not just more operators.

### 2.2 WorldSimProbe — Diagnosing Simulator Faithfulness in Action-Conditioned World Models

**Research problem and contribution**
The paper asks whether action-conditioned world models preserve simulator capabilities. It formalizes an Observable Simulator Contract: supplied controls should produce corresponding robot motion, and environmental responses should be grounded in that realized motion.

**Method**
Five controlled diagnostic suites:
- T1 control calibration;
- T2 control coverage;
- T3 source-behavior preservation;
- T4 interaction grounding;
- T5 interaction dynamics.

It compares generated rollouts with simulator references from matched initial states under identical action streams. It separates robot-motion fidelity from environment-response fidelity rather than relying on task success or a single aggregate score.

**Ground truth / oracle**
The simulator that generated the model's training data is the reference. The authors explicitly say this establishes fidelity to that simulator under tested conditions, not validity in the physical world. Because the world model exposes video rather than internal state, robot motion and object response are measured from generated video against reference rollouts.

**Evaluation**
Six open-source action-conditioned world models across RoboTwin, ManiSkill, and LIBERO. The methods section reports 17,048 instances (5,498 RoboTwin, 5,250 ManiSkill, 6,300 LIBERO), while the abstract reports “more than 18,000”; reconcile this count/version difference before quoting a definitive total. Three diffusion seeds are used per instance; reference-derived thresholds are fixed across models. The authors explicitly report suite-level results rather than a combined score or overall model ranking.

**Findings**
Fidelity is local: action calibration, trajectory coverage, control-source behavior, contact grounding, and interaction dynamics do not automatically transfer to one another. Targeted training augmentations tend to improve the targeted capability rather than all capabilities. Policies trained on synthetic world-model data can retain standard-goal success while degrading on out-of-distribution goals.

**Limitations and feasibility**
- The benchmark is simulator-relative, not a physical-world validity guarantee.
- The public repository is MIT-licensed, but full evaluator execution is not simply a CPU/free setup. Tasks 2–4 require an NVIDIA CUDA worker, pinned RobotSeg/TAPNext++ sources and checkpoints; Task 5 uses Qwen3-VL-8B-Instruct. Evaluator references and some test metadata remain hidden on the official test set.
- The public validation references are separate from hidden test references.
- PUI89 must independently check model/checkpoint origin and licensing before any use; no assumption of compliance or free compute is allowed.
- The paper's abstract and methods-section instance totals differ and need reconciliation.

**PUI89 disposition**
**REJECT** generic claims around action-to-motion calibration, trajectory/action coverage, source-behavior preservation, false-contact/interaction grounding, simulator-faithfulness contracts, and multi-suite evaluation of action-conditioned world models. Do not repackage the five suites as a new PUI89 benchmark.

### 2.3 MiraBench — Evaluating Action-Conditioned Reliability in Robotic World Models

**Research problem and contribution**
MiraBench tests whether generated futures are physically plausible, follow the commanded action, and preserve failure outcomes when the action should fail. It defines Physics Adherence, Action-Following Fidelity, and Optimism Bias Detection.

**Method and evidence**
The paper reports 906 generated videos and 16,704 structured human annotation decisions used to validate module-specific automated/VLM evaluators, then evaluates 12 representative model configurations. The human-annotation corpus is foundational to the benchmark's evaluator construction, not incidental metadata.

**Limitations**
The authors state that the benchmark focuses on tabletop manipulation with short-horizon contact dynamics; the perturbation taxonomy is representative, not exhaustive. Navigation, locomotion, deformable objects, and long-horizon planning are future extensions.

**PUI89 disposition**
**REJECT** generic action-conditioned reliability, physics-adherence, action-following, and failure-preservation novelty claims. A direct reproduction based on human annotations is incompatible with PUI89's no-human-annotation policy. Its stated domain limitations are not by themselves a gap PUI89 can claim: a new domain is insufficient without a distinct method or scientific contribution.

### 2.4 WorldEcho / WorldSync — Off-Expert Action Following

**Research problem and contribution**
WorldEcho evaluates action following beyond expert demonstrations. It uses matched simulator references and five query categories: demonstrated action, cross-state replay, local perturbation, policy rollout, and feasible-space sampling. It combines visual-integrity gates with SE(3) end-effector trajectory alignment. WorldSync adds expanded action coverage, an Action-Forcing Expert, and intervention-effect supervision.

**Evaluation**
The paper reports 50 RoboTwin tasks and 1,750 WorldEcho queries; component studies use ten tasks. Baselines include CtrlWorld, Cosmos-Predict2.5, Cosmos3, DreamDojo, Motus, and LingBotVA, trained/evaluated under a shared protocol and 40k fine-tuning updates. The work also reports real-robot policy-improvement tasks.

**Limitations**
The authors state that long-horizon interactions across diverse embodiments and open-world environments remain a challenge. The current benchmark is still strongly centered on manipulation and RoboTwin, with additional physical robot experiments in the improvement study.

**PUI89 disposition**
**REJECT** generic off-expert action-following, action-query distribution expansion, simulator-reference trajectory alignment, visual-integrity-gated action-following metrics, and action-intervention alignment as new claims. Merely replacing robot platform or increasing the number of action perturbations is not enough.

## 3. Combined collision decision

| Proposed direction | Strongest collision | Decision |
|---|---|---|
| Action-conditioned world-model reliability | MiraBench + WorldSimProbe + WorldEcho | **REJECT current formulation** |
| Physics/action response and simulator fidelity | WorldSimProbe + WorldEcho | **REJECT current formulation** |
| Fault injection and safety testing in digital twins | EAST | **REJECT current formulation** |
| Safety-oracle / task-success separation | EAST | **REJECT current formulation** |
| Off-expert action robustness | WorldEcho + WorldSimProbe | **REJECT current formulation** |

**Current decision: NO QUALIFIED FIRST-PAPER CANDIDATE. No Novelty PASS. First-paper selection remains HOLD.**

This is a bounded audit of four close works, not proof that every adjacent field has been exhausted. Do not invent a replacement topic based on these papers' stated limitations alone.

## 4. Free discovery stack — operational roles

Use a layered search process, not one search engine and not a count of tools as independent evidence.

| Layer | Tool | Free-use boundary / role |
|---|---|---|
| Scholarly graph and broad metadata | OpenAlex — https://openalex.org/ | Free data; free API key tier currently documented. Use for works, authors, institutions, concepts, and citation links. Respect current rate limits. |
| Citation and related-paper graph | Semantic Scholar — https://www.semanticscholar.org/ | Public search and many API endpoints; rate limits apply. Use recommendations and references/citations to expand seed papers. |
| DOI and publication metadata | Crossref — https://search.crossref.org/ and https://www.crossref.org/documentation/retrieve-metadata/rest-api/ | Public REST API, no sign-up required. Use to verify DOI, venue, dates, updates, and licence metadata; Crossref coverage is not complete for all works. |
| Preprints and version history | arXiv — https://arxiv.org/ | Free search and source/PDF access. Check version history, submission dates, and category; preprint is not equivalent to peer review. |
| Citation mapping UI | ResearchRabbit — https://www.researchrabbit.ai/ | Free Forever tier currently allows up to 50 seed articles; use seed-paper maps and citation trails. |
| Citation-network visualization | VOSviewer — https://www.vosviewer.com/ | Free software; visualize exported bibliographic networks. It does not establish novelty by itself. |
| Full-text extraction | Publisher/open repositories, arXiv HTML/PDF, institutional repositories | Inspect Methods, GT, data, splits, baselines, results, limitations, supplements, and references. Never infer from abstract alone. |
| Adversarial review | Independent review prompts / separate reviewers | Ask reviewers to find prior work that invalidates the novelty claim; record their sources and resolve disagreements against primary papers. |

Tools are complementary, not independent databases in a statistical sense. OpenAlex, Semantic Scholar, and ResearchRabbit may share underlying scholarly records. Search-engine count is not evidence completeness.

## 5. Seven adversarial review roles

These are assigned review functions, not a claim that seven autonomous agents are running continuously.

1. **Problem Scout** — discover unsolved problems without starting from the 12 canonical titles.
2. **Synonym and Cross-Discipline Hunter** — search alternate terminology and adjacent fields (robotics, control, software testing, safety engineering, computer vision, sensor fusion, transportation, agriculture).
3. **Backward/Forward Citation Hunter** — trace references and citing works from every closest paper.
4. **Full-Text Evidence Extractor** — extract exact research question, method, GT/oracle, datasets, split, baselines, metrics, results, limitations, and compute.
5. **Novelty Attacker** — assume the candidate is not novel and find the strongest disconfirming primary sources.
6. **Q1 Reviewer** — challenge contribution depth, positioning, reproducibility, journal fit, and overclaiming.
7. **PUI89 Feasibility and Rights Reviewer** — enforce zero-cost, no human annotation, no pseudo-labels, legal commercial/AI-training rights, provenance, SHA-256, and China-origin exclusions for models/hardware/compute/platform dependencies.

## 6. Required evidence record for every candidate

Do not score a topic as Novelty PASS until the following fields are populated with primary-source references:

- exact candidate research question and falsifiable hypotheses;
- nearest prior papers and exact claim overlap;
- methods and mathematical/mechanistic differences;
- ground-truth/oracle source and proof it does not leak into model inputs;
- dataset provenance, commercial-use and AI-training rights, privacy, and SHA-256 where applicable;
- train/validation/test split and leakage controls;
- baselines, tuning budgets, seeds, metrics, uncertainty intervals, ablations, and failure analysis;
- full-text page/section/table evidence for both supporting and disconfirming claims;
- publication status, DOI, venue, version, corrections/retractions;
- zero-cost compute and runtime feasibility demonstrated, not assumed;
- explicit unresolved gap and why the closest prior work does not answer it.

A candidate that fails a required field remains **HOLD**. A candidate directly covered by prior art is **REJECT** or **REFRAME**, not renamed.

## 7. Search completion and stop rules

For each research problem:
1. Search at least two broad scholarly indexes plus arXiv/preprint repositories and DOI metadata where relevant.
2. Use at least three query families: exact phrase, method/mechanism synonyms, and application-independent problem formulation.
3. Follow references and forward citations from the five closest primary works; inspect new works that cite them.
4. Read the closest full texts and supplements; maintain a collision matrix.
5. Stop only when two consecutive citation-expansion rounds produce no materially new closest primary work, all high-similarity papers are appraised, and unresolved search gaps are documented. This is a practical stop rule, not proof of universal exhaustiveness.
6. If a new direct collision appears, update the decision and do not defend the old formulation.

## 8. Evidence boundary and next stage

- PR #182 remains the parent draft; this document is an audit addendum, not a code implementation.
- No data was downloaded; no dataset rights were approved.
- No simulator was installed or executed.
- No model was downloaded, trained, or tested.
- No experiments, physical tests, or validation were performed.
- No Actions, merges, or deployments were performed.
- No candidate has Novelty PASS; no Q1 acceptance is guaranteed.

**Next bounded research action:** expand the citation chain from EAST, WorldSimProbe, MiraBench, and WorldEcho, then mine the closest cited works in adjacent software-testing, simulation-validation, robotics safety, control, and multimodal evaluation literature. Only after this expansion may a genuinely distinct problem be proposed.
