# PUI89 Q1 Fast-Track Engine — Research Governance v1.0

**Status:** DOCUMENTED / PROPOSED GOVERNANCE STANDARD  
**Applies to:** PUI89 research topics, including AI NOMAD N02.  
**Purpose:** Reduce wasted effort by screening research opportunities early and requiring evidence at every stage.  
**No guarantee:** This process cannot guarantee novelty, Q1 acceptance, reviewer approval or publication.

## Operating principle

**Think → Screen → Prove → Build → Test → Validate → Publish**

Each gate is PASS, HOLD or FAIL. HOLD names the missing evidence and next action. FAIL stops or pivots the current direction. Parallel work is allowed only when tasks are independent.

## The 12 gates

| ID | Gate | PASS evidence | FAIL / stop condition |
|---|---|---|---|
| G01 | Problem-First | Important, bounded research problem and measurable consequence | Only a feature request; no research significance |
| G02 | Novelty-First | Closest prior-art comparison, documented gap and distinguishable contribution | Closest prior work already establishes the claimed contribution |
| G03 | Fail-Fast | Time-box, decision criteria, pivot and stop-loss set in advance | Repeated work yields no decision-relevant evidence |
| G04 | Question-First | One answerable RQ, scope and testable hypotheses/propositions | Vague, untestable or excessively broad RQ |
| G05 | Contribution-First | 1–3 specific contributions linked to evidence and distinct from prior work | Only implementation features or unsupported claims |
| G06 | Synthetic-First | Synthetic data suits the question; deterministic GT, scenario parameters, split plan and limits documented | Simulator cannot represent the phenomenon being claimed |
| G07 | Rights-First | File-level provenance, commercial/AI-training rights, privacy, model licence and dependency review | Rights unclear or prohibited dependency required |
| G08 | Baseline-First | Relevant, strong and fair baselines under comparable conditions | Proposed method is not fairly compared |
| G09 | Protocol-First | Metrics, denominators, splits, seeds, exclusions, statistics, ablations and criteria fixed before confirmatory runs | Evaluation changed after seeing results without disclosure |
| G10 | Evidence-First | Actual outputs, logs, hashes, uncertainty, negative results and limitations | Unrun code or illustrative output presented as evidence |
| G11 | Reproducibility-First | Versioned code/config/data manifests, clean rerun and independent integrity checks | Results cannot be reproduced or provenance incomplete |
| G12 | Reviewer-First | Journal fit, claim-to-evidence audit, ethics/privacy and reporting checklist | Scope mismatch or unresolved critical claim/ethics issue |

## Fail-fast sequence

1. Opportunity screen: compare importance, prior art, feasibility, evidence access and journal fit.
2. Novelty screen: read the closest primary papers and compare task, input, method, assumptions, output, metrics and limitations.
3. Contribution test: state the proposed novelty in one paragraph and distinguish it from closest work.
4. Feasibility test: confirm permitted data, models, compute and resources can answer the RQ.
5. Minimum viable experiment: run the smallest experiment capable of falsifying the central hypothesis.
6. Scale only if evidence supports the hypothesis and the novelty claim remains defensible.

## Stop-loss defaults

These are management targets, not publication-time promises:
- Opportunity screen: up to 1 working day per candidate.
- Closest-work/novelty screen: target 3–5 working days, then PASS/HOLD/FAIL with missing evidence listed.
- Feasibility spike: target 1–2 working days.
- Define experiment scope and resource cap before execution.
- Every HOLD records missing evidence, next action and review date.
- After FAIL, allow one bounded revision only if new evidence or a materially different contribution exists; otherwise pivot.
- Do not spend weeks polishing code, expanding synthetic scenes or training models before G02–G05 and G07–G09 are sufficiently resolved.

## Parallel execution

Can run in parallel when independent: prior-art search and journal scan; rights audit and synthetic generator work; reproducibility tooling and protocol drafting.

Must remain sequential: novelty decision before novelty claims; protocol freeze before confirmatory evaluation; rights approval before restricted data/model use; actual run before TESTED; independent checks before VALIDATED; evidence audit before submission.

## Synthetic-first rules

Synthetic data is a preferred starting point when it can answer the RQ with deterministic ground truth. It does not automatically establish external validity or novelty.
- Ground truth only from simulator state, geometry, physics, deterministic rules or metadata.
- No human annotation, manual label correction, pseudo-labels or AI predictions as ground truth under PUI89 policy.
- Keep synthetic GT separate from physical measured GT.
- Split by scene family/environment/parameter seed; avoid near-duplicate leakage.
- Document randomization parameters and rationale.
- Explicitly disclose 2D, illustrative, non-photorealistic or uncalibrated scenes.
- Use real data only for a defined external-validity question and after file-level rights/privacy/provenance checks.

## Q1 journal selection

Verify journal scope, article type, recent comparable papers, quartile in the relevant index/category and year, review model, fees and waiver route. Quartiles change; do not rely on journal marketing. Under PUI89's zero-cost constraint, prioritize a publication route with no mandatory APC and verify all mandatory charges before submission.

## Evidence labels and decisions

- **PROPOSED:** idea/plan exists.
- **DOCUMENTED:** requirements or protocol written.
- **IMPLEMENTED:** code/artifact exists.
- **TESTED:** tests/experiments actually run and outputs retained.
- **VALIDATED:** independent checks support the claim.
- **NOT YET VERIFIED:** evidence missing or incomplete.

**PASS:** specified evidence supports the gate. **HOLD:** evidence missing but attainable; state exactly what. **FAIL:** evidence contradicts the direction or stop condition met.

## Required decision record

For each candidate retain: canonical ID/title; problem/RQ; closest prior work/comparison; gap/contribution; rights and compute feasibility; protocol/baselines/metrics/splits; gate decisions and evidence links/hashes; GO/HOLD/PIVOT/STOP; next action, resource cap and review date.

## AI NOMAD N02 application

Canonical title remains **N02 — Privacy-Preserving Context-Aware Travel Environment Perception**. Direction-specific spatial observability under physical camera privacy constraints is a candidate contribution only and remains **NOVELTY HOLD** pending closest-work audit and comparison.

The current synthetic scene generator is an engineering fixture, not yet a validated benchmark, AI result, novelty proof or real-world performance evidence.

## Q1 readiness

A manuscript is READY FOR SUBMISSION REVIEW only when G01–G12 have recorded decisions, no unresolved critical HOLD remains, all central claims map to actual results, protocol and rights are auditable, limitations/negative results are reported, and journal scope/quartile/fee route are verified.

Submission is not acceptance. Peer review and editorial decisions are external and cannot be guaranteed.
