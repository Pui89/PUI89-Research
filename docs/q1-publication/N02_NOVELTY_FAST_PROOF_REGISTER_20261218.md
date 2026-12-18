# N02 Novelty Fast-Proof Register — 2026-12-18

**Topic:** N02 — Privacy-Preserving Context-Aware Travel Environment Perception  
**Decision status:** NOVELTY HOLD — NOT ESTABLISHED  
**Purpose:** Fast, bounded proof-or-pivot process before expensive implementation.

## Executive decision

Do not claim that N02 is novel yet. The broad claims "wearable safety", "proximity warning", "multimodal fusion", "sensor degradation", "uncertainty estimation", and "safe abstention" are already represented in closely related literature.

The only candidate gap retained for testing is narrower:

> Quantifying wearer-relative, direction-specific residual spatial observability when every camera is physically shuttered and powered off, using only independently characterized non-camera sensing channels, with explicit geometric ground truth for blind sectors and unsupported claims.

This is a **candidate gap, not a novelty claim**. If prior art already covers this formulation or if the available sensors cannot support the measurements, pivot or stop.

## Rapid prior-art screen

| ID | Work | Verified overlap from accessible record | Implication for N02 |
|---|---|---|---|
| P1 | Yoo et al. (2026), “Feasibility of a Wearable 360° Camera for Personalized Proximity Warning on Construction Sites,” Journal of Construction Engineering and Management 152(6), 04026079. DOI: 10.1061/JCEMD4.COENG-17958 | Wearable 360-degree camera, object detection, depth estimation, personalized proximity warnings, field tests. Publisher full text was not accessible in this screen; abstract/metadata only. | Wearable proximity warning and 360-degree monitoring are not novel. Full text still required. |
| P2 | Heng et al. (2026), “IoT-Based Hazard Detection Utilizing Degradation-Aware Learned Multimodal Fusion,” Sensors 26(23), 7472. DOI: 10.3390/s26237472 | Full article accessible. Physical camera/microphone degradation benchmark; learned multimodal fusion; real occlusion/noise/low-light; baselines, quantization and deployment. | Generic degradation-aware fusion and synthetic-to-physical robustness claims are not novel. |
| P3 | Guo et al. (2026), “Uncertainty-Guided Counterfactual Sensor Selection and Safety-Gated Recognition for Autonomous Sensing Agents in IoT Systems,” arXiv:2610.35344 | Full preprint accessible. Sensor faults, uncertainty, counterfactual sensor restoration, safety-gated acceptance/request/handoff. | Generic uncertainty-aware sensor selection, recovery and abstention are not novel. |
| P4 | “From Modality Performance to Graceful Degradation: A PRISMA 2020 Systematic Review of Sensor Architectures for Autonomous Vehicles” (2026) | Review record identifies sensor health, uncertainty, cross-modal consistency and graceful degradation as established research themes. | These broad concepts cannot be claimed as the unique contribution. |

## What is not yet audited

- P1 publisher full text and its complete references.
- Earlier wearable backpack proximity systems using infrared, ultrasonic, PIR and directional haptics.
- Camera privacy shutter / camera-off sensing systems and patents.
- Wearer-relative sector observability, field-of-view coverage, occlusion geometry and blind-zone metrics in robotics, assistive devices, wearable sensing and autonomous systems.
- Sensor-specific observability under complete camera shutdown, rather than software image masking or partial visual degradation.
- Patent literature and relevant standards.

Search snippets and abstracts are discovery evidence only. They do not substitute for full-text review.

## Candidate research question to test

Can a wearable travel system quantify, sector by sector, the spatial regions that remain geometrically observable when all cameras are physically shuttered and hardware-powered-off, using only specified non-camera sensors, and correctly abstain where the available evidence cannot support an observation?

## Falsifiable contribution tests

The candidate gap survives only if all are true:

1. **Distinct task:** Prior work does not already define and evaluate the same wearer-relative, sector-wise residual observability task under physical camera-off constraints.
2. **Operational definition:** Each sensor has an explicit, measured or simulated field of view, range, occlusion model, validity state and coordinate transform. Do not infer coverage from sensor presence alone.
3. **Ground truth:** Deterministic scene geometry/simulator state provides sector-wise observable and unobservable ground truth. AI predictions are never ground truth; no human labels or pseudo-labels.
4. **Baselines:** Compare per-sensor coverage, union-of-FOV geometry, naive fusion, validity-gated fusion and the proposed method.
5. **Metrics:** Sector coverage precision/recall, coverage error, blind-sector detection, false-observability rate, unsupported-assertion rate, UNKNOWN/abstention rate, calibration where justified, latency and compute.
6. **Ablations:** Remove each sensor, perturb extrinsics/timestamps, add occlusion, invalidate a sensor, and compare camera-on versus physically camera-off states.
7. **Claim boundary:** Do not claim hazard detection, safe travel, collision prevention or real-world safety from geometry-only synthetic scenes.

## Fast decision gates

| Gate | PASS evidence | Current status |
|---|---|---|
| G1 — Prior art | Full-text and patent search completed for the nearest work | HOLD |
| G2 — Gap | A specific, evidenced distinction remains after G1 | HOLD |
| G3 — Contribution | At least one technically meaningful contribution is absent from nearest prior art | HOLD |
| G4 — Protocol | Ground truth, baselines, metrics and ablations are reproducible and feasible | PROPOSED |
| G5 — Results | Experiments support the claimed contribution | NOT TESTED |

**Decision rule:** No PASS by intuition. If G1–G3 fail, PIVOT or STOP before model training. If G1–G4 pass, build the minimum synthetic benchmark and run the pre-registered comparisons. G5 is required before claiming validated research results.

## Fast-track execution order

1. Complete P1 full text and the targeted wearable/camera-off/sector-observability patent and paper search.
2. Build a claim-by-claim comparison table: task, sensors, camera state, coordinate frame, observability definition, ground truth, metrics, and limitations.
3. Hold a formal PASS/PIVOT/STOP review at the end of the bounded novelty sprint (target: 7 calendar days; not a guaranteed completion date).
4. Only after G1–G4 pass, expand the existing six-scene synthetic prototype into a controlled geometry benchmark.
5. Run tests and report results honestly. No training, real-data download, manuscript drafting or product-safety claim is a prerequisite for this novelty decision.

## Evidence and implementation status

- This register: DOCUMENTED.
- Literature discovery: SCREENED, incomplete.
- Full-text audit: NOT COMPLETE.
- Synthetic prototype: IMPLEMENTED in the related N02 branch; its tests have not been run.
- Benchmark experiments: NOT RUN.
- Model training: NOT RUN.
- Physical product validation: NOT DONE.
- Q1 acceptance: cannot be guaranteed.

## Sources checked in this initial screen

1. Yoo et al. (2026), DOI: https://doi.org/10.1061/JCEMD4.COENG-17958
2. Heng et al. (2026), DOI: https://doi.org/10.3390/s26237472
3. Guo et al. (2026), arXiv: https://arxiv.org/abs/2610.35344
4. PRISMA review: https://pmc.ncbi.nlm.nih.gov/articles/PMC13517109/

---
This document records a preliminary screen as of 2026-12-18. It must be updated with full-text evidence, exact page/section references, and patent results before any novelty PASS decision.
