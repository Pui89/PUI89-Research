# PUI89 compact prior-art evidence map — 2026-12-18

Status: **FIRST-PAPER SELECTION REMAINS ON HOLD. No candidate has Novelty PASS.**

## 1. Purpose and evidence rules

This map consolidates the closest prior work behind the three candidate formulations rejected in the bounded discovery pass. It is a **triage map**, not a systematic review or a completed full-text appraisal.

Evidence labels:
- **Primary-source abstract / metadata**: task and claimed method can be recorded; detailed implementation, baselines, limitations and results still require full-text inspection.
- **Project repository / project page**: implementation and protocol details visible in the public materials; benchmark claims still require independent reproduction.
- **Open full-text review**: review recommendations can guide the search but do not establish a primary-method gap.
- **Not verified**: do not infer details absent from accessible material.

For every candidate, the next novelty decision must compare exact claims against full primary papers, including supplements/code where relevant. A different PUI89 product, simulator, synthetic data source, or metric combination is not novelty by itself.

## 2. Prior-art evidence matrix

| Work | Exact task / question | Method / mechanism visible in available evidence | Ground-truth / reference basis | Evaluation protocol visible | Limitations / unresolved appraisal | PUI89 implication |
|---|---|---|---|---|---|---|
| **MiraBench (2026), arXiv:2605.29360** — https://arxiv.org/abs/2605.29360 | Whether action-conditioned robot world-model futures are physically plausible, follow commanded actions, and reveal optimism under failure-inducing actions. | Three-level hierarchy: physics adherence, action-following fidelity, optimism-bias detection. | Human-annotated corpus with 16,000+ judgments; exact annotation protocol and any simulator-state references require full-text review. | 12 model configurations; tasks, failure categories and model families. | Abstract establishes direct overlap but does not expose all metrics, split design, baselines, confidence intervals or limitations. Human-judgment dependence is incompatible with a direct PUI89 no-human-annotation replication. | Reject generic action-conditioned reliability / failure-calibration benchmark claims. A synthetic-only replacement is not sufficient differentiation. |
| **WorldSimProbe (2026), arXiv:2608.09298** — https://arxiv.org/abs/2608.09298; public implementation https://github.com/pxxq25/WorldSimProbe | Whether action-conditioned world models satisfy an observable simulator contract: supplied actions cause corresponding robot motion, and environment response is grounded in that realized motion. | Five probes: local action calibration, global trajectory coverage, action-source behavior preservation, interaction grounding, interaction dynamics. Public repo exposes evaluation code, task definitions, submission validator and evaluator interfaces. | Simulator-derived references; public project materials state evaluator-only states, contacts, object annotations and task labels are hidden for scored test rows. Validation references are distinct from hidden test references. | RoboTwin, ManiSkill and LIBERO; >18,000 instances in paper abstract; simulator-relative calibration, action-to-motion correspondence, false-interaction grounding and primitive-level dynamics. | Need full paper and code audit for exact metrics, reference generation, leakage controls, model/compute costs, reproducibility and known failure modes. Public repo says some evaluator models/checkpoints require CUDA and separate setup; not a zero-cost guarantee. | Reject broad action-to-motion fidelity, interaction grounding and simulator-faithfulness benchmark claims. Potential reproduction is blocked until actual free compute and all evaluator dependencies are verified. |
| **WorldEcho (2026), arXiv:2608.24885** — https://arxiv.org/abs/2608.24885 | Whether robotic world models follow broader action distributions, including off-expert actions, rather than only expert demonstrations. | Visual integrity checks and SE(3) end-effector trajectory alignment; diagnoses off-expert action failures. | Action-specific trajectory references; exact reference construction and whether references are simulator- or robot-derived require full-text review. | Broader action distribution and trajectory alignment, per abstract. | Abstract-level only in this map; task coverage, datasets, baselines, metrics, limitations and access to full text remain unverified. | Further narrows any proposed action-distribution or off-expert reliability novelty claim. |
| **MRAS-WM (Dec 2026 preprint), arXiv:2612.22378** — https://arxiv.org/abs/2612.22378 | Correcting world-model prediction errors under physics shifts at test time and improving candidate ranking. | Test-time adaptation to shifts including friction and mass distribution, based on available summary/abstract. | Exact GT and adaptation targets require full-text inspection. | Physics-shift evaluation and candidate ranking, details not yet verified. | Preprint status; full-text methods, compute, baselines, and limitations must be checked. | Direct collision with proposed physics-shift robustness/adaptation. Do not claim the shift dimension itself is novel. |
| **PhysiCalWorld (2026), arXiv:2610.30125** — https://arxiv.org/abs/2610.30125 | Calibrating predictions to instance-specific physical properties. | In-context calibration to mass distribution, damping and friction (abstract-level summary). | Exact physical parameter oracle and calibration labels require full-text review. | Instance-specific physics calibration; detailed protocol not yet verified. | Full text and reproducibility not yet appraised. | Direct collision with generic instance-specific physical calibration. |
| **Foresight (2026), arXiv:2606.23085** — https://arxiv.org/abs/2606.23085 | Detecting action-conditioned failures and calibrating predictions in long-horizon manipulation. | Failure detection and calibration; detailed method requires full text. | Exact failure oracle and labels not yet verified. | Long-horizon manipulation; full protocol not yet appraised. | Abstract-level summary only in this map. | Directly adjacent to proposed action-conditioned failure detection and calibration. |
| **EAST (2026), arXiv:2610.34358** — https://arxiv.org/abs/2610.34358 | Systematic embodied-AI safety testing from literature-grounded hazards to executable, verifiable digital-twin tests. | Expert-reviewed safety-fault taxonomy; eight operators; applicability/validity constraints; runtime verification of fault realization; simulator-state safety oracles; replayable records. | Simulator-state evidence for whether faults and safety violations occurred; taxonomy is expert-reviewed. | Six RoboTwin tasks, ACT and RDT policies; matched-budget comparisons; 74 admissible task-policy-operator combinations targeted, 63 valid evidence executions reported in abstract. | Full-text appraisal still needed for taxonomy coverage, operator details, baseline strength, oracle validity, simulator dependence and external validity. | Reject generic validity-aware fault injection, fault-realization checks, simulator-state safety oracles and replayable digital-twin safety testing as a new method. |
| **RoboWM-Bench (2026 workshop paper)** — https://videoworldmodel-workshop.github.io/accepted_papers/20_RoboWM_Bench_A_Benchmark_fo.pdf | Whether behaviors generated by video world models translate into executable robotic actions. | Converts human-hand and robot manipulation video behaviors into embodied actions and validates through execution. | Physical/simulator execution outcomes; exact labels, task splits and oracle details need full-text review. | Embodiment-grounded manipulation evaluation; details require paper appraisal. | Workshop paper; scope and generality, baselines, execution environment and limitations need verification. | Reject generic “visual realism is not physical actionability” as a new claim. |
| **Kirchner et al. (2026), survey of world models for physical AI** — https://doi.org/10.1007/s44163-026-02122-1 | Synthesis of uncertainty representation, control and evaluation for physical-AI world models. | Recommends control-centric metrics, multiple baselines, matched budgets, multiple seeds, stress tests, failure reporting and physical/HIL evidence for deployment-level claims. | Review of existing benchmark and primary literature; not a new ground-truth dataset. | Portfolio-based evaluation across manipulation, locomotion, navigation, driving and offline RL. | A survey is not a primary benchmark; cited primary work must be mined for exact methods. | Reject a broad unified reliability scorecard assembled from standard dimensions without a distinct measurement or theory contribution. |
| **State, Action, and Transition (2026)** — https://www.mdpi.com/2673-4117/7/10/561 | Application-oriented survey/protocol for world-model bottlenecks. | Multidimensional evaluation across perceptual fidelity, physical validity, action consistency, long-horizon stability, calibration and uncertainty. | Review/protocol synthesis, not a new independent oracle. | Multi-axis evaluation dimensions. | Exact primary-source lineage and protocol novelty need appraisal. | Further collision with a PUI89 composite world-model scorecard. |

## 3. Candidate-to-prior-art disposition

| Candidate formulation | Closest prior art | Current disposition | Why it cannot proceed as written |
|---|---|---|---|
| Action-conditioned prediction reliability under physics shifts | MiraBench, WorldSimProbe, WorldEcho, MRAS-WM, PhysiCalWorld, Foresight | **REJECT current formulation** | Core reliability, action-following, off-expert behavior, physics shifts and calibration are already directly addressed. |
| Validity-aware counterfactual safety testing in digital twins | EAST; also RoboWM-Bench for execution-grounded evaluation | **REJECT current formulation** | Fault taxonomy/operators, validity checks, realization verification, simulator-state safety oracles and replayability are already central to EAST. |
| Unified reliability scorecard for physical-AI world models | Kirchner et al. survey; State, Action, and Transition; benchmark portfolio literature | **REJECT current formulation** | Proposed dimensions are already established evaluation recommendations; combining them is not a distinct contribution. |

## 4. What remains unknown (do not turn these into novelty claims)

1. Full-text and supplement-level appraisal for MRAS-WM, PhysiCalWorld, Foresight, WorldEcho, RoboWM-Bench and EAST is incomplete in this pass.
2. Exact ground-truth construction, split leakage controls, baseline tuning budgets, confidence intervals, compute costs and failure taxonomies must be extracted from each full paper.
3. Publication status and peer-review status must be verified at manuscript submission time, especially for preprints and workshop papers.
4. Any possible gap must survive citation-chain mining: inspect the closest papers cited by each benchmark and the newer works citing them.
5. A viable PUI89 study must have an independently defined, non-leaking oracle from simulator state, geometry, physics or measured sensors; no human annotation, pseudo-labels or model predictions as ground truth.
6. Zero-cost feasibility must be demonstrated from actual accessible code, model weights, datasets and runtime requirements. A public repository or abstract does not prove free execution is possible.

## 5. Reopening gate — required before selecting a first paper

A candidate may return to G1 only if the evidence map supports all of the following:

- A falsifiable question that is not answered by the closest primary work.
- A distinct mechanism, theory, algorithm, measurement property or benchmark capability—not merely a new domain or a weighted metric combination.
- A precise claim-to-source matrix with page/section/table references from full texts.
- Independent simulator/physics/sensor ground truth with explicit separation from model inputs.
- Lawful, accessible data and model rights, plus SHA-256/provenance where files are used.
- A reproducible zero-cost protocol with explicit baselines, ablations, held-out conditions, multiple seeds where feasible, uncertainty intervals and failure reporting.
- A clear journal fit and a contribution whose scope does not imply physical safety validation from simulation alone.

## 6. Decision and evidence boundary

**Decision: NO QUALIFIED FIRST-PAPER CANDIDATE. No Novelty PASS. Keep first-paper selection on HOLD.**

This map is a structured first-pass synthesis of available primary-source abstracts, public project materials and one open-access review. It does not establish exhaustive prior-art coverage and does not claim that every cited paper has been read in full.

No dataset was downloaded or rights-approved. No simulator was installed or executed. No code, model, training, experiment, validation or physical test was performed. No Q1 acceptance or novelty is guaranteed.

## 7. Immediate next action

Do not invent a fourth topic yet. Complete a bounded full-text appraisal of the closest papers in this matrix, beginning with EAST and WorldSimProbe (direct method collisions), then MiraBench and WorldEcho (action-conditioned reliability), and then the physics-calibration preprints. Record exact page/section/table evidence and stop if the candidate space remains saturated.
