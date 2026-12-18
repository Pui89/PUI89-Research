# PUI89 full-text prior-art audit — round 1 — 2026-12-18

**Status:** PARTIAL AUDIT / DOCUMENTED. This is not a completed systematic review and does not grant a Novelty PASS.
**Parent evidence map:** `PUI89_PRIMARY_PAPER_EVIDENCE_MAP_20261218.md`
**Canonical scope:** PUI89 canonical 12-topic registry dated 2026-12-17. No topic ID or title is changed.

## 1. Round-1 decision

The full-text/primary-source checks strengthen the prior stop decision:

- Candidate A (broad action-conditioned reliability under physics shifts): **REJECT current formulation**. MiraBench, WorldSimProbe, WorldEcho and MRAS-WM cover the central evaluation and adaptation mechanisms. PhysiCalWorld and Foresight add further direct overlap in physics calibration and action-conditioned failure detection.
- Candidate B (validity-aware counterfactual safety testing in digital twins): **REJECT current formulation**. EAST directly implements fault injection, applicability/validity constraints, runtime realization verification, simulator-state safety oracles and replayable execution records.
- Candidate C (unified physical-AI world-model reliability scorecard): **REJECT current formulation**. The 2026 Physical-AI survey and State–Action–Transition review already synthesize overlapping dimensions and evaluation guidance.

**No qualified first-paper candidate. No Novelty PASS. Do not begin model training or dataset acquisition for these rejected formulations.**

## 2. Primary-source audit records

### A1. MiraBench — action-conditioned reliability

- Source: https://arxiv.org/abs/2605.29360
- Title: *MiraBench: Evaluating Action-Conditioned Reliability in Robotic World Models*
- Version/date visible on arXiv: v1, 28 May 2026.
- Task/method established from primary abstract: hierarchical benchmark with Physics Adherence, Action-Following Fidelity and Optimism Bias Detection; evaluates 12 representative model configurations.
- Ground-truth/evidence warning: the abstract explicitly reports a human-annotated corpus with more than 16,000 judgments. That is external benchmark evidence, **not an acceptable PUI89 ground-truth source** under the no-human-annotation rule. Do not import its human labels as PUI89 labels.
- Evaluation/collision: directly overlaps the proposed reliability dimensions and failure-inducing action tests.
- Remaining audit: extract exact task definitions, annotation protocol, baselines, metrics, splits and limitations from HTML/PDF/supplement.
- PUI89 disposition: **DIRECT COLLISION / REJECT current broad question**.

### A2. WorldSimProbe — simulator faithfulness

- Sources: https://arxiv.org/abs/2608.09298 and https://evophys.com/WorldSimProbe/
- Title: *WorldSimProbe: Diagnosing Simulator Faithfulness in Action-Conditioned World Models for Embodied Manipulation*
- Primary-source content inspected: arXiv abstract and project benchmark description; PDF text excerpt also inspected.
- Task/method: Observable Simulator Contract; tests supplied action → realized agent motion and realized motion → environment response. Five controlled suites include local control sensitivity, global trajectory variation, source-diverse actions, interaction grounding and dynamics.
- Evaluation: six open-source action-conditioned world models across RoboTwin, ManiSkill and LIBERO; more than 18,000 instances reported. Project page exposes per-suite benchmark results and states evaluation code/sample data are available.
- Important failure evidence: paper reports visual plausibility is insufficient; action realization and interaction response can fail separately. The inspected PDF excerpt reports synthetic-data-trained policies that perform well in-distribution but deteriorate substantially out-of-distribution.
- Collision: direct with action-to-motion consistency, interaction grounding, simulator-relative calibration and counterfactual control testing.
- Remaining audit: verify all five suite definitions, exact oracles, split construction, statistical analysis, licence and current availability of code/data.
- PUI89 disposition: **DIRECT COLLISION / REJECT current broad question**. Do not assume its code/data are approved for PUI89; file-level rights and provenance remain unreviewed.

### A3. WorldEcho / WorldSync — action following and alignment

- Source: https://arxiv.org/abs/2608.24885
- Title: *Do Robotic World Models Really Follow Actions? Diagnosing and Aligning Action-Conditioned Generation for Policy Learning*
- Version/date: v2, revised 23 Oct 2026.
- Task/method established from primary abstract: WorldEcho evaluates action following over a broader action distribution using visual integrity and SE(3) end-effector trajectory alignment. WorldSync adds broader action coverage and action-forcing alignment between predicted and ground-truth changes.
- Evaluation stated in abstract: RoboTwin, simulated iterative policy improvement and real-robot experiments.
- Collision: direct with off-expert action reliability, trajectory alignment and action-conditioned generation consistency.
- Remaining audit: extract trajectory oracle construction, action distribution, integrity gating, model/data splits, baselines, ablations and exact real-robot scope from full HTML/PDF.
- PUI89 disposition: **DIRECT COLLISION / REJECT current broad question**.

### A4. MRAS-WM — test-time correction under physics shifts

- Source: https://arxiv.org/abs/2612.22378
- Title: *MRAS-WM: Test-Time Adaptation of Frozen World Models for Predictive Action Selection*
- Version/date: v1, submitted 14 Dec 2026; arXiv preprint, not evidence of peer-reviewed acceptance.
- Task/method established from primary abstract: adapts a frozen world model at test time using executed action chunks and a shared linear corrector; targets ranking errors under friction/mass-distribution shifts and model mismatch.
- Results stated in abstract: simulated pushing across 30 conditions and a UR3e experiment with payload/friction changes.
- Collision: direct with the proposed physics-shift reliability and action-candidate ranking direction.
- Remaining audit: inspect correction equations, required feedback, online assumptions, baselines, coverage definition, compute and limitations.
- PUI89 disposition: **DIRECT COLLISION / REJECT current broad question**.

### A5. PhysiCalWorld — in-context physics calibration

- Sources: https://arxiv.org/abs/2610.30125 and https://bytez.com/docs/arxiv/2610.30125/paper
- Title: *PhysiCalWorld: In-Context Physics Calibration for World Models*
- Task/method established from primary abstract/full-text mirror: encodes an exploratory interaction clip into a physics descriptor token to condition subsequent predictions; does not require explicit physics labels or fine-tuning at test time.
- Ground-truth note: method claims no ground-truth physical parameter labels are needed for training; this does not mean its evaluation is automatically independent or suitable as PUI89 GT.
- Collision: direct with proposed physics-shift calibration/adaptation.
- Remaining audit: verify the authoritative arXiv version, experiments, physics-group split, baselines, compute and limitations.
- PUI89 disposition: **STRONG COLLISION / REJECT current broad question**.

### A6. Foresight — action-conditioned failure detection

- Sources: https://arxiv.org/abs/2606.23085 and https://huggingface.co/papers/2606.23085
- Title: *Foresight: Failure Detection for Long-Horizon Robotic Manipulation with Action-Conditioned World Model Latents*
- Task/method established from primary abstract: uses action-conditioned world-model latent representations to monitor manipulation trajectories; trains from final task-level success/failure labels and applies functional conformal prediction for adaptive thresholds.
- Evaluation stated in abstract: LIBERO-Long, ManiSkill-Long, BEHAVIOR-1K and real-robot tasks.
- Collision: direct with action-conditioned failure detection and calibrated reliability monitoring.
- PUI89 ground-truth note: task-level success/failure labels are not automatically prohibited if independently and deterministically produced, but the PUI89 protocol must verify their origin. Do not reuse labels without provenance review.
- Remaining audit: inspect task labels, temporal localization protocol, calibration split, baselines, real-robot evidence and limitations.
- PUI89 disposition: **STRONG COLLISION / REJECT current broad question**.

### B1. EAST — validity-aware digital-twin safety testing

- Sources: https://arxiv.org/abs/2610.34358 and https://borowiecki.dev/pdf/2610.34358
- Title: *EAST: Embodied AI Safety Testing via Systematic Fault Injection in Digital Twins*
- Primary-source content inspected: arXiv abstract and PDF excerpt around runtime fault-injection verification.
- Task/method: converts safety evidence into executable tests across perception, instructions, environments, actions and timing. Includes fault taxonomy, eight executable operators, applicability/validity constraints, runtime fault-realization checks, simulator-state safety assessment and replayable traces.
- Evaluation stated in abstract: six RoboTwin manipulation tasks, two policy architectures, matched-budget comparisons; 63 valid evidence instances from 74 admissible combinations. The abstract reports 82 valid executions that completed tasks despite safety violations.
- Collision: direct with the proposed validity-aware intervention test, realized-fault verification, independent simulator-state oracle and replayable safety test framework.
- Remaining audit: extract all operator definitions, oracle details, admissibility rules, baselines, test budgets, metrics and limitations from the complete PDF/supplement.
- PUI89 disposition: **DIRECT COLLISION / REJECT current formulation**.

### C1. World Models for Robotic Manipulation: A Survey

- Source: https://onlinelibrary.wiley.com/doi/10.1002/smb2.70053
- First published: 31 Aug 2026; open-access review.
- Primary publisher page inspected: abstract and operational definition sections.
- Scope: defines world models by predictive function under robot intervention; surveys latent dynamics, action-conditioned video, 3D/4D scene prediction, physics-informed simulation and predictive modules. It distinguishes perception-only modules from predictive models.
- Evaluation relevance: explicitly distinguishes predictive-fidelity, downstream and simulator-reliability metrics; discusses contact, physical plausibility and action alignment.
- Collision: undermines a generic world-model scorecard and broad action/physical validity dimensions as a standalone contribution.
- Remaining audit: inspect full survey tables, metric taxonomy, open problems and primary citations before making a narrow gap claim.
- PUI89 disposition: **BROAD SCORECARD ANTICIPATED / REJECT current formulation**.

### C2. A Survey of World Models for Physical AI with Uncertainty Representation and Control

- Source: https://link.springer.com/article/10.1007/s44163-026-02122-1
- Published: 3 Sep 2026; open-access review.
- Publisher full text inspected: taxonomy, uncertainty treatment, evaluation recommendations and physical benchmark discussion.
- Scope: state abstraction, temporal dynamics, uncertainty, structural priors, modalities and decision coupling; discusses prediction versus control, safety and benchmark portfolios.
- Evaluation guidance includes matched budgets, representative baselines, multiple seeds, variance, compute cost and failure rates.
- Collision: broad multi-domain reliability scorecard and benchmark portfolio are already extensively synthesized.
- Remaining audit: check supplementary/reference chain and the exact coverage of domain-specific sensor-fault evaluation.
- PUI89 disposition: **BROAD SCORECARD ANTICIPATED / REJECT current formulation**.

### C3. State, Action, and Transition

- Source: https://www.mdpi.com/2673-4117/7/10/561
- Title: *State, Action, and Transition: An Application-Oriented Bottleneck-Driven Survey of World Models*
- Published: 15 Oct 2026; review article, 43 pages.
- Publisher full text inspected: abstract and introduction.
- Scope: organizes world-model evaluation around state representation, action representation and transition modeling; identifies six diagnostic dimensions: perceptual fidelity, physical validity, action consistency, rollout stability, calibration and decision utility.
- Collision: very close to the proposed composite scorecard; a new combination of these dimensions would not be novel by itself.
- Remaining audit: inspect sections 8–9 and appendix for the precise evaluation matrix and stated limitations.
- PUI89 disposition: **BROAD SCORECARD ANTICIPATED / REJECT current formulation**.

## 3. Cross-paper synthesis

| Proposed novelty claim | Closest prior work | Audit conclusion |
|---|---|---|
| Evaluate whether generated futures follow commanded actions | MiraBench; WorldSimProbe; WorldEcho | Already directly studied. |
| Separate robot motion realization from environment interaction response | WorldSimProbe | Already explicitly formalized. |
| Test off-expert/counterfactual action sequences | WorldEcho; MiraBench | Already directly studied. |
| Detect optimistic predictions under failure-inducing actions | MiraBench | Already directly studied; MiraBench relies on human judgments, which PUI89 must not adopt as GT. |
| Calibrate/adapt predictions under friction and mass shifts | MRAS-WM; PhysiCalWorld | Already directly studied. |
| Detect long-horizon failure using action-conditioned world-model latents | Foresight | Already directly studied. |
| Verify that injected faults actually occurred and assess safety using simulator state | EAST | Already directly studied. |
| Create a single scorecard spanning physical validity, action consistency, stability, calibration and utility | Two 2026 surveys and State–Action–Transition | Broad formulation anticipated. |

## 4. What this audit does NOT establish

- It does not prove that every possible narrow question in the six products is exhausted.
- It does not constitute a systematic review, exhaustive citation-chain review or journal-level novelty assessment.
- It does not verify all supplements, code repositories, dataset terms, model weights or third-party assets.
- It does not establish any PUI89 model, dataset, simulator or method as approved.
- It does not authorize using human annotations or AI-generated pseudo-labels as PUI89 ground truth.
- Several robotics papers are arXiv preprints; preprint existence is not peer-reviewed publication or Q1 evidence.

## 5. Next gate: search for a truly orthogonal, product-specific question

Do not revive candidates A/B/C by changing names. If discovery resumes, compare the canonical topics directly against product-specific physical observables and independent GT, rather than generic world-model reliability:

- Coconut: appearance-group or geometric localization GT from synthetic object geometry and visibility.
- Sentinel: terrain-contact/traversability GT from contact, support polygon and robot state.
- AI HOME: occupancy/hazard evidence GT from deterministic room and sensor states, with identity excluded.
- NOMAD: luggage handling event GT from rigid-body pose, impact/contact and inertial measurements; preserve identity privacy.
- SUV: road/water geometry and asynchronous vehicle sensor state.
- Scooter: rider-view water depth and two-wheel stability GT from geometry and dynamics.

These are **discovery prompts, not approved new topics**. Each must be mapped back to its canonical ID and screened against direct primary work before implementation. Do not create a thirteenth topic.

## 6. Execution record

- Round-1 primary-source audit: DOCUMENTED / PARTIAL.
- Full extraction of every supplement and citation chain: NOT COMPLETED.
- Candidate A: REJECT current formulation.
- Candidate B: REJECT current formulation.
- Candidate C: REJECT current formulation.
- First Q1 candidate: NONE QUALIFIED.
- Novelty PASS: NONE.
- Model/data rights: NOT APPROVED.
- Download, install, training, experiment, physical validation: NOT RUN.
- No human annotation, pseudo-labeling, paid compute, GitHub Actions, merge or deployment performed.
