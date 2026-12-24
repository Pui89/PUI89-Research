# PUI89 12D Engineering Profile — AI Step-Through Scooter

**Research topics:** M01, M02  
**Status:** DOCUMENTED / PROPOSED. No scooter build, road trial, hybrid performance, safety certification or manufacturing readiness is claimed.

## Product engineering intent

Develop the existing mild-hybrid petrol-primary scooter with electric assist and AI-based rider-support intelligence. The AI is advisory; no autonomous throttle, steering or braking is implied. Research scope covers rider-view floodwater depth/two-wheel hazard assessment (M01) and physics-guided two-wheel stability anomaly detection under sensor faults (M02).

## 12D application

| Dimension | Application and required evidence |
|---|---|
| D1 Geometry | Wheelbase, tire/wheel dimensions, steering geometry, ground clearance, rider camera pose and centre of mass |
| D2 Technical definition | Frame/engine/electric-assist interfaces, sensor mounts, wiring and service drawings |
| D3 3D | Frame, body, wheels, powertrain packaging, battery/motor and sensor CAD |
| D4 Time & motion | Rider-view motion, road/water approach, braking/turning sequences and instability event timing |
| D5 Mechanics | Two-wheel dynamics, tire contact, lean, yaw, load transfer, vibration and stability envelope |
| D6 Materials/thermal/fluids | Engine/motor/battery thermal loads, fuel/fluids, water exposure and material durability |
| D7 Electrical systems | Mild-hybrid assist, battery/BMS, charging, sensors, power distribution and isolation |
| D8 AI/robotics | M01 floodwater geometry/hazard assessment; M02 stability anomaly and sensor-fault separation |
| D9 Environment/human | Rain, road slope, water, visibility, rider posture, warning UX and road-user interaction |
| D10 Manufacturing | Frame/powertrain BOM, assembly, wiring, tolerances, inspection and service process |
| D11 Safety/security | Two-wheel stability, battery/fuel/fire, water exposure, false alerts, cybersecurity and advisory-only control |
| D12 Lifecycle | Engine/electric system service, battery replacement, calibration, parts, maintenance and EOL |

## Free-source candidate stack

FreeCAD for frame/packaging CAD; Blender/BlenderProc for rider-view scenes; Project Chrono for vehicle dynamics where model fidelity is adequate; KiCad for control electronics; OpenCV/Open3D for image/geometry processing; OpenFOAM only for justified thermal/fluid studies.

## Research and verification boundaries

- M01 GT: road elevation/profile, water-surface geometry and calibrated rider-view camera pose. Unobservable waterline/reference is UNKNOWN.
- M02 GT: simulator vehicle/rider state, wheel/contact state, inputs, declared physical parameters and deterministic instability/fault rules.
- Keep the two-wheel dynamics envelope explicit; do not generalize to all scooters, tires, riders or road conditions.
- No dangerous floodwater riding tests. Use simulation and controlled safe instrumented tests.
- No autonomous throttle, steering or braking; no riding safety guarantee.

## First implementation tranche

1. Define vehicle geometry, rider camera pose, wheel/contact frames and sensor timestamps.
2. Create road profile/water surface scenes with controlled camera calibration and occlusion.
3. Build declared two-wheel dynamics scenarios and sensor-fault injections.
4. Compare geometric waterline and physics-residual baselines.
5. Evaluate depth error, instability detection, warning lead time, false alarms and UNKNOWN.
6. Complete powertrain, battery/fuel and rider safety analysis before hardware testing.

## Evidence status

CAD, dynamics/thermal simulation, physical road tests, mild-hybrid efficiency tests, certification and factory handoff: **NOT YET VERIFIED**.
