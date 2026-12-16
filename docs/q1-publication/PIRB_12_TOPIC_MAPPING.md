# PIRB Mapping — All 12 Research Topics
**Version 0.1 | Proposed**

PIRB is shared evaluation infrastructure, not another research topic. Every topic considers P1–P7. This mapping defines expected evidence, not completed tests or PASS results.

| Topic | P1 Accuracy | P2 Physical | P3 Counterfactual | P4 Calibration | P5 Faults | P6 Generalization | P7 Abstention / Recovery |
|---|---|---|---|---|---|---|---|
| C01 Observable appearance-group classification | Macro-F1, balanced accuracy | appearance/metadata consistency | lighting/viewpoint/occlusion | classwise ECE, Brier | camera corruption/dropout | unseen lighting/orchard | abstain on ambiguous appearance |
| C02 Occlusion-aware 3D localization and geometric reconstruction | 3D localization, reprojection error | geometric consistency | occlusion/viewpoint changes | position uncertainty coverage | camera/depth/pose faults | unseen tree/camera setup | reject insufficient views |
| S01 Robot-conditioned terrain traversability | segmentation, traversability error | slope/contact/clearance | slope/friction/roughness | risk calibration | camera/LiDAR/IMU faults | unseen terrain/robot settings | reject uncertain paths |
| S02 Terrain-vibration vs robot-anomaly separation | event F1, detection delay | dynamics/signal constraints | controlled disturbances | anomaly calibration | IMU drift/dropout | unseen terrain/dynamics | abstain on ambiguous cause |
| H01 Identity-free occupancy estimation | state F1/MAE | occupancy/sensor consistency | occupancy/nuisance changes | state calibration | motion/environment sensor faults | unseen room layouts | UNKNOWN; privacy audit |
| H02 Sensor-fault-aware home hazard evidence | hazard precision/recall, lead time | event/physical-state consistency | leak/humidity/electrical scenarios | hazard calibration | sensor dropout/drift/conflict | unseen homes/events | uncertain alert/human handoff |
| N01 Luggage handling-event reconstruction | event F1, event-time error, impact-exposure error | rigid-body/contact consistency | payload/handling/impact counterfactuals | event uncertainty calibration | IMU/contact dropout or drift | unseen luggage/handling regimes | UNKNOWN when event evidence is insufficient; impact is not proof of damage |
| N02 Privacy-preserving travel environment perception | scene/obstacle metrics | geometric/temporal consistency | context/occlusion/obstacle changes | confidence calibration | camera/motion faults | unseen terminals/routes | abstain; privacy audit |
| V01 Vehicle-centric road and water-hazard perception | hazard F1, depth MAE | road/water geometry | water/rain/visibility | depth/risk calibration | camera/depth/telemetry | unseen roads/weather | unknown hazard; advisory only |
| V02 Asynchronous multimodal vehicle risk with fault-aware abstention | state/risk error | timing/transform/kinematics | sensor availability/environment | propagated uncertainty | delay/dropout/misalignment | unseen routes/weather/sensors | fail-closed abstention |
| M01 Rider-view floodwater depth and two-wheel hazard | water IoU, depth MAE | road/water geometry | water/visibility/road | depth/risk calibration | camera/depth faults | unseen road/water | abstain if reference unobservable |
| M02 Physics-guided two-wheel stability anomaly under sensor faults | state MAE, anomaly F1 | vehicle dynamics | speed/curvature/friction/disturbance | prediction calibration | IMU/telemetry faults | unseen parameter/action/road | OOD abstention |

## Novelty and GT linkage
Each topic must prove its own novelty through a literature gap, hypothesis, baseline, ablation and topic-specific experiment. PIRB does not itself establish novelty. GT is generated only from deterministic synthetic geometry, simulator states, physics, direct sensor measurements and versioned rules/metadata. No human annotation or pseudo-labels. Unobservable targets are UNKNOWN. Synthetic and physical evidence remain separate.
