> **N02 SCOPE SUPERSESSION — 19 December 2026:** This document preserves earlier 12-topic planning content. Any previous N02 mapping, title, method, baseline or product assignment in this file is historical and is superseded. The proposed current AI NOMAD N02 is **Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage**, defined in [the N02 research charter](PUI89_NOMAD_N02_THERMAL_MODEL_RESIDUAL_RESEARCH_CHARTER_20261219.md) and [the proposed 12-topic registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md). N02 remains G1 NOVELTY HOLD / NOT ESTABLISHED; no Novelty PASS is claimed.
>
> **Authority:** use the 19 December 2026 proposed registry and N02 charter for the replacement scope. This notice does not convert historical methods or results into evidence for the new N02.

---

# PIRB Mapping — all 11 Research Topics
**Version 0.1 | Proposed**

PIRB is shared evaluation infrastructure, not another research topic. Every topic considers P1–P7. This mapping defines expected evidence, not completed tests or PASS results.

| Topic | P1 Accuracy | P2 Physical | P3 Counterfactual | P4 Calibration | P5 Faults | P6 Generalization | P7 Abstention / Recovery |
|---|---|---|---|---|---|---|---|
| C01 Appearance classification | Macro-F1, balanced accuracy | appearance/metadata consistency | lighting/viewpoint/occlusion | classwise ECE, Brier | camera corruption/dropout | unseen lighting/orchard | abstain on ambiguous appearance |
| C02 Multi-view localization | 3D localization, reprojection error | geometric consistency | occlusion/viewpoint changes | position uncertainty coverage | camera/depth/pose faults | unseen tree/camera setup | reject insufficient views |
| S01 Terrain traversability | segmentation, traversability error | slope/contact/clearance | slope/friction/roughness | risk calibration | camera/LiDAR/IMU faults | unseen terrain/robot settings | reject uncertain paths |
| S02 Vibration anomaly | event F1, detection delay | dynamics/signal constraints | controlled disturbances | anomaly calibration | IMU drift/dropout | unseen terrain/dynamics | abstain on ambiguous cause |
| H01 Occupancy/environment | state F1/MAE | occupancy/sensor consistency | occupancy/nuisance changes | state calibration | motion/environment sensor faults | unseen room layouts | UNKNOWN; privacy audit |
| H02 Home hazard | hazard precision/recall, lead time | event/physical-state consistency | leak/humidity/electrical scenarios | hazard calibration | sensor dropout/drift/conflict | unseen homes/events | uncertain alert/human handoff |
| N01 Luggage condition | event F1/anomaly metrics | impact/motion consistency | impact/payload/handling | damage calibration | IMU/camera faults | unseen luggage/handling | abstain without damage evidence |
| V01 SUV road/water | hazard F1, depth MAE | road/water geometry | water/rain/visibility | depth/risk calibration | camera/depth/telemetry | unseen roads/weather | unknown hazard; advisory only |
| V02 SUV multimodal risk | state/risk error | timing/transform/kinematics | sensor availability/environment | propagated uncertainty | delay/dropout/misalignment | unseen routes/weather/sensors | fail-closed abstention |
| M01 Scooter flood | water IoU, depth MAE | road/water geometry | water/visibility/road | depth/risk calibration | camera/depth faults | unseen road/water | abstain if reference unobservable |
| M02 Two-wheel stability | state MAE, anomaly F1 | vehicle dynamics | speed/curvature/friction/disturbance | prediction calibration | IMU/telemetry faults | unseen parameter/action/road | OOD abstention |

## Novelty and GT linkage
Each topic must prove its own novelty through a literature gap, hypothesis, baseline, ablation and topic-specific experiment. PIRB does not itself establish novelty. GT is generated only from deterministic synthetic geometry, simulator states, physics, direct sensor measurements and versioned rules/metadata. No human annotation or pseudo-labels. Unobservable targets are UNKNOWN. Synthetic and physical evidence remain separate.
