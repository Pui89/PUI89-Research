> **CANONICAL SCOPE NOTICE — 19 December 2026:** This artifact originated under an earlier 12-topic portfolio. The active portfolio is now **11 research topics across six products**. **N02 is RETIRED with no replacement**; AI NOMAD has N01 only. Shared AI Core is infrastructure, not a research topic. Follow [PUI89 Canonical 11-Topic Registry](../q1-publication/PUI89_CANONICAL_11_TOPIC_REGISTRY_20261218.md) for all current IDs, titles, product mappings and scope boundaries. This notice does not establish implementation, testing, novelty clearance or validation.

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
