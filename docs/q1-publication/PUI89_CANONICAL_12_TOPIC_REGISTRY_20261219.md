# PUI89 — Canonical 12-Topic Research Registry

**Version:** 2.0 — P01–P12 scope migration and Founder confirmation  
**Date:** 29 December 2026  
**Status:** SCOPE LOCKED / DOCUMENTED — implementation baseline selected; scientific completion is not implied.  
**Authority:** PUI89 12-Topic Full Paper Implementation Pack v1.0 (23 December 2026), confirmed by Founder on 29 December 2026.  
**Portfolio invariant:** Exactly 12 active research topics across six products. Shared AI Core is infrastructure, not a seventh product.

## 1. Single source of truth

This registry is the sole active authority for topic IDs, product ownership, canonical working titles, research focus, permitted automatic ground truth, evaluation directions and non-claims. The P01–P12 taxonomy supersedes the former C01/C02, S01/S02, H01/H02, N01/N02, V01/V02 and M01/M02 taxonomy. Those former IDs are historical identifiers only and must not be used as active topic IDs in new work.

Final manuscript titles remain provisional until the literature review and research-design gates are complete. A working title is not a novelty claim.

## 2. Canonical P01–P12 register

| ID | Product | Canonical working title | Research focus | Permitted automatic ground truth | Evaluation direction | Explicit boundary / non-claim |
|---|---|---|---|---|---|---|
| P01 | Coconut Harvest AI | Automatic Coconut Appearance-Stage Classification | Classify four observable external-appearance groups under visual variation. | Synthetic coconut scenes; deterministic appearance attributes; rendered object masks and classes. | Macro-F1, per-class precision/recall, calibration, domain-gap analysis; occlusion, lighting, viewpoint and cultivar-like visual variation. | Appearance groups do not establish biological maturity, internal quality, cultivar, harvest readiness or harvesting safety. |
| P02 | Coconut Harvest AI | 3D Localization and Harvest Readiness | Estimate 3D coconut position and geometric accessibility; keep harvest readiness separate unless independently grounded. | Simulator object pose, camera intrinsics/extrinsics, depth/point-cloud geometry, visibility and reachability states. | 3D position error, ADD/ADD-S where suitable, reprojection error, localization recall, reachability precision; depth/view/occlusion ablations. | Localization or geometric accessibility does not prove biological harvest readiness, collision-free manipulation or safe harvesting. |
| P03 | AI HOME | Privacy-Aware Indoor Multimodal Perception | Infer indoor occupancy and selected environmental events while minimizing exposure of identifiable imagery. | Synthetic room layouts, agent trajectories, sensor states, camera privacy masks, timestamps and event states. | Occupancy F1, event mAP/F1, false alarms/hour, privacy-leakage proxies and latency; modality/privacy-transform ablations. | No face recognition, identity inference, demographic inference or legal-compliance claim. |
| P04 | AI HOME | Privacy-Preserving Edge Intelligence | Study on-device/edge inference and data minimization for home sensing under resource constraints. | Synthetic workload traces, device profiles, sensor streams, privacy transformations and deterministic task labels. | Accuracy/latency/energy/memory trade-offs, communication volume and privacy-leakage proxies; compression/modality/model-size ablations. | Simulation or device-profile estimates do not establish measured energy, certified privacy or production readiness. |
| P05 | PUI89 Sentinel | Open-Set Terrain and Anomaly Perception | Recognize known terrain classes and detect unknown/anomalous terrain without forcing unsupported labels. | Procedural terrain geometry/materials, simulator semantic states, contact/depth/LiDAR measurements. | Known-class macro-F1, AUROC/AUPR for unknown detection, false-unknown rate, calibration and sensor-shift robustness. | No universal terrain-safety guarantee, field reliability claim or physical validation from synthetic results. |
| P06 | PUI89 Sentinel | Adaptive Quadruped Mobility | Evaluate adaptive locomotion across terrain variation and disturbances in simulation before physical claims. | Simulator joint states, contact forces, friction, slope, actuator states and disturbance parameters. | Success rate, falls, traversal time, energy proxy, slip and body stability; proprioception/terrain-preview/adaptation ablations. | Simulation does not establish physical mobility, payload capacity, outdoor reliability or safe autonomous recovery. |
| P07 | AI NOMAD | Human-Aware Navigation | Evaluate safe navigation around people and obstacles for a mobile luggage platform, preserving human override and privacy. | Synthetic pedestrian trajectories, obstacle geometry, robot pose, social-distance and collision states. | Collision/near-miss, minimum distance, path efficiency, intervention and comfort proxies; prediction-horizon/sensing ablations. | No claim of certified human safety, identity recognition or deployment readiness. |
| P08 | AI NOMAD | Wheel–Terrain Interaction | Characterize rolling resistance, slip and stability across surfaces, slopes and payloads for a wheeled luggage platform. | Physics-simulator wheel states, contact forces, friction, slope, payload and wheel geometry. | Slip ratio, rolling-resistance/drawbar proxy, energy per distance, tracking error and tip-over margin; payload/surface ablations. | Simulation proxies are not physical traction measurements or validated product performance. |
| P09 | PUI89 AI Global SUV | Temporal Road-Hazard World Modeling | Build temporally consistent scene representations for road hazards and changing conditions. | Synthetic road scenes, object trajectories, weather/visibility states, map geometry and sensor timestamps. | Detection/tracking, temporal consistency, time-to-collision error, calibration and robustness; temporal-context/modality ablations. | No roadworthiness, autonomous-driving safety, wading capability or real-world performance claim. |
| P10 | PUI89 AI Global SUV | ECHO-Safe Intelligence | Evaluate safety-oriented vehicle intelligence with explicit uncertainty, fallback and hazard handling. | Deterministic scenario states, simulated sensor faults, hazard severity, system state and intervention ground truth. | Hazard recall, false-intervention rate, expected calibration error, time-to-detect and safe-fallback success; uncertainty/fault-monitor ablations. | No autonomous steering/braking authority, vehicle safety certification or production-vehicle safety claim. |
| P11 | AI Step-Through Scooter | Flood-Hazard and Water-Depth Estimation | Estimate water extent/depth and traversability cues while distinguishing visible estimates from verified physical depth. | Synthetic flood geometry, water-surface/terrain elevations, camera/depth/LiDAR measurements and exact simulator depth. | Depth MAE/RMSE, IoU, hazard recall, uncertainty coverage and robustness to turbidity/reflection/lighting. | Visual estimates are not verified physical depth; no dangerous floodwater riding tests or safe-riding guarantee. |
| P12 | AI Step-Through Scooter | Action-Conditioned Two-Wheeler World Models | Model scooter-state evolution under control actions and road/water disturbances for simulation-based safety analysis. | Simulator vehicle dynamics, steering/throttle/brake actions, wheel-ground contact, water/road states and disturbances. | One-/multi-step state-prediction error, trajectory error, stability-constraint violations, calibration and counterfactual robustness. | Simulation does not establish physical riding safety, roadworthiness, actuator authority or certification. |

## 3. Portfolio-wide research controls

1. Synthetic-only core benchmark with deterministic automatic ground truth from simulator state, geometry, physics, sensor measurements and metadata.
2. No human annotation, manual label correction or AI pseudo-labels. Unsupported labels remain UNKNOWN.
3. Keep synthetic, bench, field and product evidence distinct. Synthetic evaluation never establishes physical validation or product readiness.
4. Zero-cost first: no paid APIs, paid cloud/GPU, paid services or Kaggle. GitHub Actions is not a research dependency.
5. Every external file must pass file-level provenance, rights/licence, commercial-use, AI-training-rights, privacy and SHA-256 checks before use. NC, ND, research-only or unclear rights are not accepted.
6. China-origin media may be considered only after file-level rights clearance; China-origin models, weights, cloud, compute, hardware, sensors, components and platform dependencies are prohibited.
7. Do not claim literature verification, novelty, implementation, training, experiments, results, independent validation or submission without evidence.
8. Use the evidence states: PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TESTED → VALIDATED → SUBMISSION_READY. Each transition requires artifacts and logs.
9. The common manuscript structure is Abstract, Introduction, Related Work, Research Questions/Hypotheses, Methodology, Experimental Setup, Results, Discussion, Threats to Validity & Ethics, Conclusion, References and Reproducibility Appendix.
10. Complete all 12 topics in parallel at literature/design stages; preserve topic-specific questions, methods, datasets, baselines and contributions.

## 4. Required 12-stage completion gate for every paper

1. Literature review — locate and inspect primary sources, verify DOI and bibliographic metadata, and check every reference.
2. Research gap — distinguish established work from a precisely testable proposed contribution.
3. Research formulation — define RQs, hypotheses, assumptions, variables and non-claims.
4. Method — specify architecture, equations, algorithms and reproducible workflow.
5. Synthetic benchmark — implement simulator/scenario generation, deterministic GT, dataset splits and manifests.
6. Implementation — source code, baselines, proposed method and experiment runner.
7. Verification — unit tests, integrity, leakage, physics plausibility and reproducibility checks.
8. Experiments — baseline comparison, ablations, robustness and sensitivity analysis.
9. Analysis — metrics, confidence intervals, failure analysis and appropriate statistical tests.
10. Full manuscript — complete sections, verified references and appendices.
11. Independent validation — trace every claim to code, configuration, logs and measured output; independently reproduce where feasible.
12. Submission package — journal-specific formatting, figures, tables, supplementary files and cover letter.

A manuscript may contain clearly marked planned methods before experiments, but Results must not be fabricated or written as measured findings before execution. A paper is not SUBMISSION_READY while any mandatory evidence gate is unresolved.

## 5. Status at scope-lock date

The 23 December implementation pack is a planning baseline. Its own status records literature verification, rights-cleared datasets, implemented simulator pipelines, model training, experiments, results, independent validation and journal submission as NOT YET VERIFIED. This registry migration does not change those states. G1 novelty clearance remains pending for every topic until claim-level review is completed.

## 6. Change control and downstream consistency

This registry supersedes prior active taxonomy documents. Every protocol, novelty register, execution board, completeness matrix, dataset manifest, simulator, source-code constant, test, model card, report, manuscript, README and website entry must be reconciled to P01–P12. Historical files must be explicitly marked SUPERSEDED / HISTORICAL where they retain old identifiers. Do not silently map an old topic to a new topic: use the exact scope in this registry.

Founder approval is required for any future change to ID, product mapping, canonical title, scope, ground-truth source or explicit boundary.
