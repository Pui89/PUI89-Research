# PUI89 12D Engineering Profile — Sentinel All-Terrain Inspection Robot Dog

**Research topics:** S01, S02  
**Status:** DOCUMENTED / PROPOSED. No robot build, terrain test, autonomy capability or certification is claimed.

## Product engineering intent

Develop an all-terrain inspection robot with evidence-aware perception and human-supervised operation. The active research scope covers robot-conditioned terrain traversability (S01) and physics-guided separation of terrain-induced vibration from robot anomalies (S02). Narcotics detection, X-ray screening and associated forensic scope remain excluded.

## 12D application

| Dimension | Application and required evidence |
|---|---|
| D1 Geometry | Leg lengths, joint limits, body envelope, foot geometry, centre of mass and terrain coordinates |
| D2 Technical definition | Joint/interface drawings, sensor placement, harness and electrical schematics |
| D3 3D | Robot CAD, leg/foot assemblies, terrain meshes, sensor frames and collision geometry |
| D4 Time & motion | Gait phases, contact schedules, trajectories, timing, route and recovery sequences |
| D5 Mechanics | Multibody dynamics, contact/friction, support stability, impact, vibration and payload |
| D6 Materials/thermal/fluids | Actuator/motor heat, enclosure, ingress, dust, rain and thermal derating |
| D7 Electrical systems | Motor drivers, battery, BMS, IMU, joint sensing, communications and emergency stop |
| D8 AI/robotics | S01 traversability; S02 vibration/anomaly separation; uncertainty and human review |
| D9 Environment/human | Slope, roughness, steps, gaps, wet/loose terrain, weather, obstacles and operator safety |
| D10 Manufacturing | Chassis/leg BOM, joint tolerances, assembly, wiring, inspection and maintainability |
| D11 Safety/security | Fall/impact hazards, joint runaway, loss of communications, thermal faults, access and update security |
| D12 Lifecycle | Joint/gearbox wear, battery service, calibration, field repair, logs and end-of-life |

## Free-source candidate stack

FreeCAD and Blender for CAD/scene assets; Project Chrono and MuJoCo for declared dynamics/contact studies; Gazebo + ROS 2 for robotics integration and sensor simulation; OpenFOAM only for justified thermal/airflow questions; KiCad for electronics; OpenCV/Open3D for perception geometry.

## Research and verification boundaries

- S01 GT: terrain mesh/height map, declared robot configuration, contact/support state and simulator outcome.
- S02 GT: simulator excitation sources, contact forces, joint/motor state and injected fault state.
- Condition traversability on the exact robot geometry, gait, payload and operating envelope; no universal safe-terrain label.
- Distinguish external terrain excitation from internal faults; do not claim certified diagnosis or autonomous recovery.
- Simulation cannot establish physical traversal reliability. Validate progressively with instrumented, restrained and supervised tests.

## First implementation tranche

1. Define robot configuration, joint/foot frames, sensor timestamps and units.
2. Build small terrain and robot digital models with declared contact parameters.
3. Generate isolated terrain-excitation and injected-fault cases, then combined cases.
4. Compare geometric/support baselines and signal/physics-residual baselines.
5. Measure false-safe rate, event detection delay, false alarms and UNKNOWN coverage.
6. Prepare supervised test-fixture and emergency-stop requirements before hardware trials.

## Evidence status

Robot CAD, Gazebo/Chrono/MuJoCo runs, controller integration, physical terrain tests, safety certification and factory handoff: **NOT YET VERIFIED**.
