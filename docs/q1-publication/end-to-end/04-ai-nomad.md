# 04 — AI NOMAD: End-to-End Research Plan

**Working study title:** Load-aware wheel-slip estimation and safe mobility for an upright four-wheel suitcase-style mobile assistant.  
**Status:** Proposed research; outdoor operation and field robustness are not yet demonstrated.

## 1. Research question

Can wheel-encoder and IMU fusion estimate wheel slip and mobility risk under changing payload and indoor/outdoor floor conditions? NOMAD is an upright premium suitcase-style mobile assistant with four integrated wheels and a retractable telescopic handle, distinct from indoor-focused AI HOME. Its restrained luggage-inspired appearance is a design objective; safety status and required disclosures must remain clear. Autonomous following and unsupervised public-space operation are not assumed.

## 2. Literature and expert review

Review wheel-slip estimation, encoder/IMU sensor fusion, mobile-robot state estimation, payload-dependent dynamics, floor/surface variation, uncertainty-aware mobility and safe low-speed assistance. Seek review from robotics, field operations, terrain/agricultural engineering and safety specialists. Establish a clear operational envelope before experiments.

## 3. Global real-world data plan

Collect or license synchronised wheel-encoder, IMU and (where justified) independent motion-reference data across representative indoor floors and controlled outdoor surfaces. Vary payload, speed, surface, wheel condition and controlled disturbances. Record sensor calibration, robot configuration, payload/centre of gravity, surface, speed, session and ground-truth method. Do not infer wheel slip from appearance alone; define a measurable reference using independent motion/odometry instrumentation.

## 4. Annotation

Define wheel-slip events and severity using an explicit physical reference and predeclared thresholds; retain continuous slip estimates where possible and preserve unknown/invalid intervals. Document encoder/IMU calibration, synchronisation, independent reference uncertainty and adjudication of ambiguous events.

## 5. Dataset splits

Group by physical unit, payload configuration, surface sample/site and test session. Keep repeated traversals of the same setup in one partition; hold out entire surface/site or payload conditions where feasible. Freeze manifests and hashes before model fitting and seal the final test.

## 6. Baselines and candidate methods

Compare encoder-only, IMU-only, conventional encoder/IMU fusion, simple physics/rule-based estimation and the proposed uncertainty-aware estimator. Include a no-AI deterministic baseline. Record exact sensors, calibration, payload, firmware and model versions; do not claim a modality absent from the experiment. Review model lineage/licence and hardware fit.

## 7. Experiment matrix

- E1: terrain label validity and sensor calibration.
- E2: baseline traversability/hazard detection on held-out routes.
- E3: wet/dry, slope, vegetation, lighting and weather strata.
- E4: sensor dropout, noisy depth, glare and occlusion fault injection.
- E5: uncertainty/abstention and false-safe versus false-hazard trade-off.
- E6: unseen site/route external evaluation.
- E7: controlled physical trials only after safety review; compare simulation and field data separately.
- E8: edge compute, latency, memory and energy benchmark on actual hardware.

Primary outcomes: wheel-slip estimation error and event-detection performance on held-out conditions, with confidence intervals. Secondary outcomes: false-negative slip events, false alarms, state-estimation drift, stop-policy latency, intervention frequency, runtime, memory and energy where measured.

## 8. Statistical analysis

Account for route/site clustering, repeated traversals, weather and payload. Report confidence intervals, per-terrain results and failures. Distinguish perception metrics from robot navigation outcomes. Do not infer safe operation from offline image accuracy.

## 9. Shared AI Core

Observation records sensor inputs, timestamps, calibration and provenance. WorldState represents terrain, obstacles, route context and unknowns. ActionProposal is an advisory route/traversability suggestion; no direct motor control is authorised. FailureReport records slips, stalls, localisation loss, sensor faults and incorrect safe classifications. Evidence Passport connects all manuscript claims to trial records.

## 10. Thai edition

Provide Thai field manuals, terrain vocabulary, annotation guide, safety notices and result summaries. Include Thai regional terminology for surfaces/weather where it affects annotation. If Thai speech/language features are studied, create expert-reviewed Thai test sets and report separate results.

## 11. Safety and risks

Risks include tip-over under payload, wheel jam, loss of traction, uncontrolled movement on slopes, collision with people, battery/charging faults and misleading low-slip estimates. Use controlled test sites, speed limits, emergency stop, safety observer, weather stop criteria and mechanical inspection. No public-road autonomy or operation in hazardous floodwater is implied.

## 12. Deliverables

Literature map; operating-envelope definition; global source register; data-rights and safety reviews; bilingual terrain manual; calibrated data manifest; site-held-out splits; baselines; fault-injection results; field protocol; statistics; model card; Core evidence links and manuscript. G0–G9 require evidence, not plan completion alone.
