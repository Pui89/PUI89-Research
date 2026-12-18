# AI NOMAD N02 — Active Research Scope Reinstatement

**Date:** 19 December 2026  
**Status:** FOUNDER-DIRECTED ACTIVE RESEARCH CANDIDATE / G1 NOVELTY HOLD  
**Portfolio:** Six products × 12 active research topics  
**Topic ID:** N02  
**Product:** PUI89 AI NOMAD

## Canonical title

**Motion-Compensated Environmental Hazard Attribution for Energy-Constrained Smart Luggage**

## Scope decision

N02 is reinstated as the second AI NOMAD research topic under the Founder’s explicit instruction to restore the 12-topic portfolio. This is a portfolio-scope decision only. It does not certify novelty, approve a dataset, authorize training, or establish Q1 publication readiness.

N01 remains the separate AI NOMAD topic: **Luggage Handling-Event Reconstruction from Multimodal Sensor Data**. N02 must not replace, rename, or absorb N01.

## Research question

Can motion-compensated, time-aligned evidence from available luggage-mounted sensing modalities improve the attribution of observed environmental hazard cues to luggage-relative spatial sectors under motion, sensor degradation, occlusion, and energy constraints, while explicitly abstaining when evidence is insufficient?

## Research boundary

- Study environmental hazard *evidence attribution and observability*, not guaranteed hazard detection or safety.
- Motion compensation must account for luggage movement and sensor timestamp uncertainty; assumptions and coordinate frames must be explicit.
- Energy constraints are evaluated as measured or declared compute/sensing budgets in the experiment, not as unverified hardware battery-life claims.
- Sensor availability, field of view, range, occlusion, calibration and common-cause failures must be represented separately.
- Outputs must distinguish OBSERVED, DEGRADED and UNKNOWN evidence. Missing or contradictory evidence must never be reported as SAFE.
- SOS/radio/responder integration, autonomous intervention, person identification and claims of 360-degree physical coverage are outside this first research scope.

## Automatic ground-truth policy

No human annotation, manual label correction, or AI pseudo-labels.

Permitted ground-truth sources:
- deterministic simulator scene geometry and object trajectories;
- known simulator poses, velocities and coordinate transforms;
- deterministic sensor-availability, occlusion and fault schedules;
- analytically generated motion-compensation reference transforms;
- traceable timing and energy-budget metadata.

Model predictions are never ground truth. Ambiguous, unsupported or unobservable cases are labelled UNKNOWN. Synthetic ground truth must remain explicitly separated from physical measurements.

## Minimum experiment plan

1. Define coordinate frames, motion model, sensor timing model and energy-budget assumptions.
2. Implement deterministic scenarios for static and moving luggage, translation/rotation, crossing objects, partial occlusion, sensor dropout, clock offset/drift and correlated failures.
3. Compare un-compensated, motion-compensated, timestamp-aware and energy-budgeted baselines.
4. Evaluate attribution accuracy only where simulator observability establishes ground truth; also report UNKNOWN/abstention coverage, calibration, temporal consistency, latency and energy/compute use.
5. Run ablations for motion compensation, timing uncertainty, sensor contribution, occlusion and energy constraints.
6. Use scenario-family and trajectory-level grouped splits to prevent leakage.
7. Keep synthetic benchmark results separate from real-world and physical validation.

## Evidence gates

| Gate | Current status | Exit evidence |
|---|---|---|
| Scope | FOUNDER-DIRECTED | This scope record and canonical registry alignment |
| G1 Novelty | HOLD / NOT CLEARED | Claim-level literature and patent audit, closest-work comparison, citation-chain review |
| G2 Data rights | HOLD / NOT APPROVED | Asset-level provenance, commercial-use and AI-training rights, privacy review, SHA-256 |
| G3 Ground truth | PROPOSED | Reviewed deterministic simulator and independent integrity checks |
| G4 Protocol | PROPOSED | Frozen baselines, metrics, splits, ablations and compute budget |
| G5 Experiments | NOT RUN | Reproducible run records and raw outputs |
| G6 Independent validation | NOT RUN | Independent reproduction and review |
| G7 Q1 readiness | NOT ASSESSED | Complete evidence package and verified journal fit |

## Resource and execution constraints

- Zero-cost and local/offline-first; no paid APIs, paid cloud/GPU, purchases or Kaggle.
- No GitHub Actions or hosted jobs are triggered by this documentation change.
- No dataset download, model-weight download, training, deployment or physical build is authorized by this scope record.
- Any real media requires file-level lawful commercial-use and AI-training rights, provenance, privacy screening and SHA-256 verification before use.
- Non-media models, weights, hardware, compute, cloud and platform dependencies remain subject to PUI89 origin/control restrictions.

## Portfolio status rule

N02 counts as the 12th **active research-scope topic** following the Founder’s scope instruction. It is not yet an approved research design or novelty-cleared study. Do not report 12 topics as novelty-approved, experiment-ready, trained, tested, validated or Q1-ready.

## Related work and reconciliation

Earlier 11-topic consistency work and retired-topic notes are superseded only to the extent that they state N02 is permanently retired or that N01 is the sole active AI NOMAD topic. Their technical evidence and limitations remain usable only after checking that they match this reinstated scope. Any older N02 work that targets a different question must not be silently treated as implementation of this title.

The previously explored candidate “Motion-Compensated Environmental Hazard Attribution for Energy-Constrained Smart Luggage” is the canonical N02 title here; it remains a candidate under G1 HOLD, not a novelty finding.
