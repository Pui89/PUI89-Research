# PUI89 12D Engineering Profile — PUI89 AI Global SUV

**Research topics:** V01, V02  
**Status:** DOCUMENTED / PROPOSED. No vehicle integration, road test, wading capability, autonomous control or certification is claimed.

## Product engineering intent

Develop advisory vehicle intelligence for road and water-hazard perception and fault-aware multimodal risk estimation. The system is advisory only; it does not command autonomous steering, throttle or braking.

## 12D application

| Dimension | Application and required evidence |
|---|---|
| D1 Geometry | Vehicle envelope, ground clearance, camera/sensor poses, road and water geometry |
| D2 Technical definition | Sensor mounting, network topology, wiring, interfaces and vehicle integration drawings |
| D3 3D | Vehicle CAD, sensor coordinate frames, road/obstacle/water scene geometry and packaging |
| D4 Time & motion | Vehicle/world trajectories, hazard approach, asynchronous sensing and warning timing |
| D5 Mechanics | Vehicle dynamics, suspension/body motion, tire-road contact and load transfer assumptions |
| D6 Materials/thermal/fluids | Water ingress boundaries, sensor contamination, thermal limits and fluid interactions where relevant |
| D7 Electrical systems | Power, vehicle network interfaces, camera/radar/IMU/wheel streams and isolation |
| D8 AI/robotics | V01 road/water perception; V02 asynchronous risk estimation and fault-aware abstention |
| D9 Environment/human | Rain, fog, glare, night, road surfaces, standing water, driver attention and warning UX |
| D10 Manufacturing | Mounts, harness, compute enclosure, BOM, installation and inspection documentation |
| D11 Safety/security | Advisory-only boundary, false-safe risk, driver distraction, cybersecurity and fail-silent behaviour |
| D12 Lifecycle | Calibration, diagnostics, software update, sensor replacement, service and event-log retention policy |

## Free-source candidate stack

Blender/BlenderProc for road/water visual scenes; FreeCAD for mounts and packaging; Project Chrono for vehicle dynamics where suitable; OpenCV/Open3D for perception and geometry; KiCad for auxiliary electronics; OpenFOAM only for a justified fluid/thermal question.

## Research and verification boundaries

- V01 GT: road elevation/mesh, water-surface geometry, camera calibration and simulator hazard state. No safe-crossing-depth or vehicle wading claim.
- V02 GT: simulator world/vehicle state, true event state, timestamps, calibration and injected sensor faults.
- Explicitly model asynchronous timestamps, latency, drift, dropout, sensor conflict and calibration faults.
- Report risk calibration, false alerts, false-safe cases and UNKNOWN/risk–coverage.
- No autonomous steering, throttle or braking. Vehicle-level validation requires controlled proving-ground protocols and independent instrumentation.

## First implementation tranche

1. Define vehicle and sensor frames, timestamp contracts and calibration schema.
2. Generate controlled road/water geometry and adverse visibility scenes.
3. Add asynchronous multimodal streams and injected faults.
4. Establish geometry and time-window/rule-fusion baselines.
5. Evaluate depth/road metrics, risk calibration, fault detection and abstention.
6. Prepare advisory HMI and vehicle safety/cybersecurity review before integration.

## Evidence status

Vehicle CAD integration, simulation execution, on-vehicle tests, driver study, certification and factory handoff: **NOT YET VERIFIED**.
