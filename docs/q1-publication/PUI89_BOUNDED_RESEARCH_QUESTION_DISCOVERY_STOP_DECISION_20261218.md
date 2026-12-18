# PUI89 bounded research-question discovery and stop decision — 2026-12-18

Status: **NO QUALIFIED FIRST-PAPER CANDIDATE at this discovery gate. No Novelty PASS.**

This document implements the next step after H02 G1 HOLD and the early collision triage: formulate a maximum of three genuinely different research questions, compare them against recent direct prior work, and stop if none has a defensible contribution. It is a bounded discovery screen, not an exhaustive systematic review.

## Candidate A — Action-conditioned prediction reliability under physics shifts

**Proposed question:** Can a simulator-independent, deterministic evaluation protocol identify when a robot world model's action-conditioned predictions become unreliable under controlled friction, payload, contact and latency shifts, while separating prediction error from action-realization error?

**Potential measurable outputs:** action-to-motion consistency; physical constraint violations; calibration of predicted failure probability; ranking regret under held-out parameter combinations; confidence intervals across seeds.

**Direct collisions found:**
- **MiraBench (2026):** action-conditioned physics adherence, action-following fidelity and optimism-bias detection; evaluates multiple model configurations. https://arxiv.org/abs/2605.29360
- **WorldSimProbe (2026):** observable simulator contract, action-to-motion correspondence, interaction grounding, dynamics and simulator-relative calibration across 18,000+ instances. https://arxiv.org/abs/2608.09298
- **WorldEcho (2026):** action following over broader action distributions and SE(3) trajectory alignment, including off-expert actions. https://arxiv.org/abs/2608.24885
- **MRAS-WM (Dec 2026 preprint):** test-time correction of world-model prediction errors under physics shifts, including friction and mass distribution, and candidate ranking. https://arxiv.org/abs/2612.22378
- **PhysiCalWorld (2026):** in-context calibration to instance-specific physics properties such as mass distribution, damping and surface friction. https://arxiv.org/abs/2610.30125
- **Foresight (2026):** action-conditioned failure detection with held-out calibration for long-horizon manipulation. https://arxiv.org/abs/2606.23085

**Disposition: REJECT current formulation.** The proposed question overlaps directly with benchmarks and methods already published or preprinted in 2026. A PUI89-specific robot embodiment or replacing human judgments with synthetic labels would not by itself establish a new contribution.

## Candidate B — Validity-aware counterfactual safety testing in digital twins

**Proposed question:** Can deterministic simulator-state oracles distinguish whether a requested fault intervention was actually realized, whether it violated a specified safety constraint, and whether task completion concealed that violation?

**Potential measurable outputs:** intervention-realization rate; invalid-test rejection rate; safety-violation detection; replayability; test diversity under matched execution budgets.

**Direct collision found:**
- **EAST (2026):** literature-grounded safety-fault taxonomy, eight executable operators, applicability/validity checks, runtime verification that faults were realized, simulator-state safety oracles, replayable records, and matched-budget experiments on RoboTwin. https://arxiv.org/abs/2610.34358

**Disposition: REJECT current formulation.** EAST already addresses the central method and evaluation logic. Repackaging it for PUI89 products or renaming its fault operators would not be a distinct research contribution.

## Candidate C — A unified reliability scorecard for physical-AI world models

**Proposed question:** Can one benchmark score jointly characterize physical validity, action consistency, rollout stability, calibration, safety utility and compute cost across multiple PUI89 product-like tasks?

**Direct collisions found:**
- **World Models for Robotic Manipulation: A Survey (2026):** identifies fragmented evaluation metrics and open challenges in contact modeling, hallucination control, action alignment and closed-loop benchmarking. https://doi.org/10.1002/smb2.70053
- **A Survey of World Models for Physical AI with Uncertainty Representation and Control (2026):** specifies physical benchmarks, perturbation stress tests, safety/constraint metrics, statistical reliability and cross-domain benchmark portfolios. https://doi.org/10.1007/s44163-026-02122-1
- **State, Action, and Transition (2026):** proposes a multidimensional evaluation protocol spanning perceptual fidelity, physical validity, action consistency, long-horizon stability, calibration and uncertainty. https://www.mdpi.com/2673-4117/7/10/561

**Disposition: REJECT current formulation.** The proposed scorecard is substantially anticipated by recent surveys and protocols. A composite score or six-product demonstration alone is not sufficient novelty.

## Gate result

**NO QUALIFIED FIRST-PAPER CANDIDATE.**

This is a valid research decision, not a failure to fill the paper quota. Do not:
- appoint one of the three rejected formulations as the first Q1 paper;
- claim Novelty PASS based on application-domain differences, synthetic data alone, or a new metric combination;
- begin model training, dataset collection, or implementation for these rejected formulations;
- revive H02 or previously rejected canonical formulations by renaming them.

## What would justify reopening a candidate

A new candidate may enter G1 only when all of the following can be stated before implementation:
1. A falsifiable research question not already answered by the closest primary papers.
2. A specific mechanism, theory, algorithm, measurement method or benchmark property that is not merely a recombination of known components.
3. Independent, non-leaking ground truth obtainable from simulator state, geometry, physics or sensor measurements, consistent with PUI89's no-human-annotation/no-pseudo-label policy.
4. A reproducible zero-cost experiment with accessible lawful data or a fully specified simulator, explicit baselines, ablations, held-out conditions and uncertainty intervals.
5. A full-text prior-art matrix that directly compares the proposed contribution with the closest work, including limitations and publication status.

## Recommended next action

Pause first-paper selection. Build a compact evidence map from the primary papers already identified: extract their exact task, method, ground-truth source, evaluation protocol, limitations and open questions. Only reopen topic discovery if that map exposes a concrete unresolved problem that can be tested without paid compute, inaccessible data, human annotation or physical hardware.

## Evidence boundary
- This is a bounded literature-based discovery screen, not a systematic review.
- Some cited 2026 works are preprints; their peer-review/publication status must be checked before a final manuscript novelty claim.
- No candidate has Novelty PASS.
- No dataset has been downloaded or rights-approved for this work.
- No simulator has been installed or executed; no code, model, training, experiment or validation is claimed.
