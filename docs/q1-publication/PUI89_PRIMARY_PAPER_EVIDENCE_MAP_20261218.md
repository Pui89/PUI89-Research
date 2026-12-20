# PUI89 primary-paper evidence map — 2026-12-18

**Status:** DOCUMENTED / PARTIALLY POPULATED — audit worksheet only.  
**Purpose:** Execute the next bounded step after PR #181: compare the closest primary works field-by-field before reopening first-paper discovery.  
**Authority:** Canonical 12-topic registry dated 2026-12-17. This document does not add, rename, merge or approve a research topic.

## Decision carried forward

PR #181 concluded **NO QUALIFIED FIRST-PAPER CANDIDATE at the current discovery gate**. No Novelty PASS was awarded. The three candidate formulations remain rejected in their current form. This map is intended to identify whether a genuinely unresolved, testable question exists in the primary literature—not to rescue a rejected idea by changing its wording.

## Evidence discipline

- A title, abstract, search result or preprint landing page is not a substitute for full-text appraisal.
- “Not stated” means the available discovery record does not establish the detail; it does not mean the paper lacks it.
- Do not infer a paper's ground-truth source, baseline set, split design, limitations or claims without checking the paper itself and its supplements.
- Record publication status separately from first-publication date; preprints must be rechecked before manuscript claims.
- No human annotation, manual label correction or AI pseudo-label may be introduced as PUI89 ground truth.
- Any reopened candidate must be reproducible at zero cost and have independent deterministic/simulator/physics/sensor ground truth.

## A. Action-conditioned world-model reliability under physics shifts

| Primary work / source | Task and method known from discovery screen | Ground truth / evaluation known | Collision with proposed idea | Full-text items still required |
|---|---|---|---|---|
| MiraBench (2026), https://arxiv.org/abs/2605.29360 | Evaluates action-conditioned physics adherence, action-following fidelity and optimism-bias detection across model configurations. | Exact oracle/state source, split protocol, metrics and statistical treatment: NOT YET EXTRACTED. | Direct collision with action-conditioned physical reliability and detecting optimistic predictions. | Inspect paper + supplement; extract benchmark tasks, action space, physical oracle, baselines, perturbations, failure taxonomy, limitations and release/licence. |
| WorldSimProbe (2026), https://arxiv.org/abs/2608.09298 | Simulator-contract evaluation; action-to-motion correspondence, interaction grounding, dynamics and simulator-relative calibration; discovery record reports 18,000+ instances. | Exact simulator-state labels, sampling, split and calibration protocol: NOT YET EXTRACTED. | Direct collision with action-to-motion correspondence and simulator-relative calibration. | Verify instance count and construction; inspect state oracle, independence/leakage controls, metrics, baselines, uncertainty and limitations. |
| WorldEcho (2026), https://arxiv.org/abs/2608.24885 | Action following over broader action distributions and SE(3) trajectory alignment, including off-expert actions. | Exact trajectory reference source, action coverage and held-out design: NOT YET EXTRACTED. | Direct collision with off-distribution action following and trajectory alignment. | Extract action-distribution construction, trajectory oracle, alignment metric, baselines, statistical analysis and failure cases. |
| MRAS-WM (Dec 2026 preprint), https://arxiv.org/abs/2612.22378 | Test-time correction of world-model prediction errors under physics shifts, including friction and mass-distribution changes, with candidate ranking. | Exact shift generation, oracle and ranking evaluation: NOT YET EXTRACTED. | Direct collision with prediction reliability under friction/mass shifts and candidate ranking. | Confirm preprint status/version; inspect correction mechanism, data requirements, oracle, compute, comparisons and limitations. |
| PhysiCalWorld (2026), https://arxiv.org/abs/2610.30125 | In-context calibration to instance-specific physical properties such as mass distribution, damping and surface friction. | Exact calibration labels, task split and evaluation: NOT YET EXTRACTED. | Direct collision with physics-property adaptation/calibration. | Extract calibration inputs, required privileged information, held-out parameter protocol, baselines, cost and limits. |
| Foresight (2026), https://arxiv.org/abs/2606.23085 | Action-conditioned failure detection with held-out calibration for long-horizon manipulation. | Exact failure oracle, horizon protocol and calibration metrics: NOT YET EXTRACTED. | Direct collision with action-conditioned failure prediction and calibrated reliability. | Inspect failure definitions, oracle, horizon, calibration method, baselines, false-alarm/miss trade-offs and limits. |

**Current disposition:** REJECT the current broad formulation. A PUI89-specific robot body, synthetic data or a different combination of familiar metrics is not, by itself, a contribution.

## B. Validity-aware counterfactual safety testing in digital twins

| Primary work / source | Task and method known from discovery screen | Ground truth / evaluation known | Collision with proposed idea | Full-text items still required |
|---|---|---|---|---|
| EAST (2026), https://arxiv.org/abs/2610.34358 | Fault taxonomy, executable operators, applicability/validity checks, runtime verification that injected faults were realized, simulator-state safety oracles and replayable records; discovery record identifies RoboTwin evaluation. | Simulator-state safety oracles and fault-realization checks are explicitly reported in the discovery record; exact operator inventory, metrics, splits and matched-budget protocol: NOT YET EXTRACTED. | Direct collision with validating fault realization, rejecting invalid tests and applying simulator-state safety oracles. | Inspect operator definitions, validity rules, oracle implementation, safety constraints, test-generation baselines, matched-budget controls, replayability and limitations. |

**Current disposition:** REJECT the current formulation. Repackaging EAST for PUI89 embodiments is not sufficient novelty.

## C. Unified reliability scorecard for physical-AI world models

| Work / source | Scope known from discovery screen | Collision | Full-text items still required |
|---|---|---|---|
| World Models for Robotic Manipulation: A Survey (2026), https://doi.org/10.1002/smb2.70053 | Survey identifies fragmented evaluation metrics and challenges in contact modelling, hallucination control, action alignment and closed-loop benchmarking. | A broad scorecard covering these dimensions is likely anticipated. | Verify survey scope, cited benchmark taxonomy and whether a precise evaluation gap remains. |
| A Survey of World Models for Physical AI with Uncertainty Representation and Control (2026), https://doi.org/10.1007/s44163-026-02122-1 | Discovery record reports coverage of physical benchmarks, perturbation stress tests, safety/constraint metrics, statistical reliability and cross-domain benchmark portfolios. | Broad multi-domain reliability scorecard is likely anticipated. | Extract exact benchmark dimensions, recommended protocols, unresolved limitations and primary sources. |
| State, Action, and Transition (2026), https://www.mdpi.com/2673-4117/7/10/561 | Discovery record reports a multidimensional evaluation protocol spanning perceptual fidelity, physical validity, action consistency, long-horizon stability, calibration and uncertainty. | Direct conceptual collision with a composite physical-AI world-model scorecard. | Verify whether this is a primary protocol or perspective; extract definitions, metrics, benchmark evidence and limitations. |

**Current disposition:** REJECT the current broad formulation. Combining established metrics into one score or demonstrating it across six product concepts is not sufficient novelty.

## D. Mandatory full-text extraction record

Complete one record per paper before any candidate is reconsidered:

1. Bibliographic record: exact title, authors, venue, DOI/arXiv ID, version and publication status.
2. Research question and claimed contribution, quoted or closely paraphrased with page/section.
3. Task definition, inputs, outputs, assumptions and operating domain.
4. Method: algorithm/mechanism, architecture, training or calibration requirements.
5. Ground truth: exact source, whether privileged, how independently obtained, and any human-labelled or model-generated component.
6. Data/simulator: source, licence, access, provenance, privacy, geography/control and reproducibility.
7. Evaluation: splits, leakage controls, held-out shifts, baselines, metrics, uncertainty intervals and statistical tests.
8. Results and failure cases: what was actually demonstrated versus claimed.
9. Limitations and authors' stated future work.
10. PUI89 collision judgement: same task, same mechanism, same oracle, same evaluation, or genuinely different contribution—with evidence for each judgement.

Use **NOT EXTRACTED** rather than guessing. Keep page/section references in the audit notes.

## E. Reopening gate

A candidate may return to G1 only if the completed evidence map supports all of the following:

- A falsifiable question not already answered by the closest primary work.
- A specific new mechanism, theory, measurement method or benchmark property—not a renamed application or metric bundle.
- Independent ground truth from simulator state, geometry, physics or direct sensor measurement.
- A zero-cost reproducible experiment with lawful accessible assets or a fully specified simulator.
- Strong baselines, ablations, held-out conditions and uncertainty intervals.
- A full-text comparison with the closest primary papers, including limitations and publication status.

If no candidate passes, retain the stop decision. Do not force a first-paper selection to meet a quota.

## F. Execution status

- Literature discovery map: DOCUMENTED.
- Full-text extraction: NOT YET COMPLETED.
- Citation-chain audit: NOT YET COMPLETED.
- Novelty gate: HOLD; no candidate has PASS.
- Dataset/model rights approval: NOT GRANTED.
- Simulator installation/execution: NOT RUN.
- Training, experiments and independent validation: NOT RUN.
- No Actions, merge, deployment, paid service or download was performed for this record.
