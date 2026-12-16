# PIRB — Six Product Profiles
**Version 0.1 | Proposed**

These are research evaluation profiles, not claims of built products, physical integration, field performance, safety certification or commercial readiness.

**Canonical scope authority:** topic IDs and active scope follow [Canonical 12-Topic Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md). Historical P01–P12 definitions do not override it.

## 1. Coconut Harvest AI — C01/C02
P1 appearance Macro-F1 and 3D localization/reprojection error. P2 appearance/metadata and 3D geometric consistency. P3 lighting, viewpoint, occlusion and camera-pose interventions. P4 classwise and position calibration. P5 camera/depth/pose dropout, blur and calibration drift. P6 held-out orchards, tree geometry and camera setups. P7 abstain on ambiguous appearance or insufficient multi-view evidence. Appearance groups are visual categories, not biological maturity or harvest readiness.

## 2. PUI89 Sentinel — S01/S02
P1 terrain segmentation/traversability and vibration anomaly metrics. P2 slope, contact, clearance and robot dynamics. P3 slope, friction, roughness, impact and payload changes. P4 traversability and anomaly calibration. P5 camera/LiDAR/IMU dropout, drift, delay and saturation. P6 held-out terrain and robot parameters. P7 reject uncertain paths; recovery only in an explicit simulator. Simulation does not certify physical locomotion safety.

## 3. AI HOME — H01/H02
P1 occupancy/environment state and hazard precision/recall/lead time. P2 physical-event/sensor-state consistency. P3 occupancy, leak, humidity and electrical-hazard scenarios. P4 occupancy and hazard calibration. P5 water/electricity/humidity/motion sensor faults and conflicts. P6 held-out room layouts and homes. P7 UNKNOWN/uncertain alerts and human handoff. Privacy leakage and data-minimization audit are mandatory for H01 and relevant H02 paths; identity recognition is not required.

## 4. AI NOMAD — N01/N02
P1 luggage handling-event and travel-scene/obstacle metrics. P2 rigid-body/contact, motion and geometric/temporal consistency. P3 payload, handling, impact and context interventions. P4 event-time, impact-exposure and obstacle uncertainty calibration. P5 IMU/contact/camera faults. P6 held-out luggage, handling regimes, routes and terminals. P7 UNKNOWN when event evidence is insufficient; impact is not proof of damage. Minimize identity recognition and continuous tracking.

## 5. PUI89 AI Global SUV — V01/V02
P1 road/water hazards, depth and multimodal risk-state error. P2 road geometry, water depth, timestamps, transforms and vehicle-state consistency. P3 rain, water level, visibility, sensor availability and hazard interventions. P4 depth/risk calibration. P5 camera/depth/IMU delay, dropout, calibration error and conflict. P6 held-out roads, weather and sensor configurations. P7 conservative abstention; no actuator authority. Perception research does not imply autonomous steering, throttle or braking.

## 6. AI Step-Through Scooter — M01/M02
P1 water-region IoU, water-depth MAE and vehicle-state error. P2 road/water geometry and two-wheel dynamics. P3 water level, speed, curvature, friction and disturbances. P4 depth/stability calibration. P5 IMU/telemetry/camera faults and stale measurements. P6 held-out roads, water conditions and vehicle parameters. P7 OOD abstention; recovery only in a declared validated simulation. Advisory research only; no actuator control or dangerous floodwater testing.

## Cross-product rule
Use common metadata, provenance, hashes, split rules and report templates, but keep each product's ODD, physical model, limits and acceptance criteria distinct.
