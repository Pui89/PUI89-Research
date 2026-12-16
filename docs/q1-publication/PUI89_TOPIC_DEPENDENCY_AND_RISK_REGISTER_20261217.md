# PUI89 Topic Dependency & Risk Register

**Date:** 17 December 2026  
**Status:** DOCUMENTED / PROPOSED; risks and mitigations are not yet verified.

This register is a companion to [PUI89 Master Research Completeness Matrix](PUI89_MASTER_RESEARCH_COMPLETENESS_MATRIX_20261217.md). It records cross-topic dependencies, overlap controls and portfolio risks. It does not certify readiness.

## Dependency graph

| Shared capability | Consuming topics | Dependency evidence required |
|---|---|---|
| Research Registry / topic protocol | All 12 | Versioned RQ, hypothesis, variables, scope, status and claim-to-evidence map. |
| Rights and provenance registry | All 12 | File-level rights, commercial and AI-training permissions, provenance, privacy and SHA-256. |
| Geometry/physics/simulator GT | C01,C02,S01,S02,H01,H02,N01,N02,V01,V02,M01,M02 | Deterministic rule/formula, generator version, units, coordinate frames, UNKNOWN rules and validation. |
| Camera calibration / geometric projection | C02,H01,N02,V01,M01 | Intrinsics/extrinsics, transforms, synchronization and reprojection checks. |
| Temporal sensor/event pipeline | S02,H02,N01,N02,V02,M02 | Timestamp semantics, sampling, missing-data policy, event windows and deterministic replay. |
| PIRB P1–P7 evaluator | All 12 | Metric contracts, topic-specific priorities, predeclared thresholds and confidence intervals. |
| Experiment runner / reproducibility | All 12 | Config, seeds, logs, code/data/checkpoint hashes and locked splits. |
| Safety and physical-validation layer | S01,S02,H02,V01,V02,M01,M02 | Explicit operating envelope, hazard analysis, safe test plan and independent physical evidence before physical claims. |

## Critical collision controls

- **V01 vs M01 (HIGH):** SUV road/water scene understanding versus rider-view local depth relative to road profile and two-wheel hazard envelope. Distinguish sensor viewpoint, geometry target, intervention set and primary outcome.
- **S01 vs S02:** terrain-conditioned traversability versus temporal robot-system anomaly under expected terrain excitation.
- **H01 vs H02:** identity-free occupancy/environment state versus hazard evidence and sensor-integrity reasoning.
- **H01 vs N02:** room occupancy/privacy utility versus mobile travel free-space/dynamic obstacles.
- **H02 vs V02:** home hazard state versus asynchronous vehicle sensor fusion and risk uncertainty.
- **N01 vs N02:** luggage handling-event and impact-exposure reconstruction versus privacy-preserving travel-scene perception.

## Risk scoring convention

HIGH = can invalidate a scientific claim, create an unsafe conclusion, or violate a core data/policy constraint. MEDIUM = can materially reduce validity, reproducibility or feasibility. Re-score only with evidence and record residual risk.

## Required risk record fields

Risk ID, affected topic(s), cause, event, consequence, likelihood, severity, owner, mitigation, verification evidence, residual risk, review date and status.

Initial portfolio risks RK01–RK12 and mitigations are defined in the master matrix. Add topic-specific risks when a methodology, dataset, model or physical test plan is selected.
