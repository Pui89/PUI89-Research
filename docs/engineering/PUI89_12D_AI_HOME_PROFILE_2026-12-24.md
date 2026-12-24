# PUI89 12D Engineering Profile — AI HOME

**Research topics:** H01, H02  
**Status:** DOCUMENTED / PROPOSED. No home robot build, safety performance or certification is claimed.

## Product engineering intent

Develop an indoor assistance system that supports occupancy awareness and environmental hazard evidence without identifying people. AI HOME does not use face identification. Research scope is identity-free occupancy estimation (H01) and sensor-fault-aware multimodal home hazard evidence (H02).

## 12D application

| Dimension | Application and required evidence |
|---|---|
| D1 Geometry | Room maps, sensor fields of view, obstacle dimensions and navigation clearances |
| D2 Technical definition | Sensor placement drawings, wiring diagrams, charging and dock interfaces |
| D3 3D | Room/robot CAD, sensor frames, furniture/obstacle geometry and collision maps |
| D4 Time & motion | Occupancy transitions, robot routes, event timing and alert sequences |
| D5 Mechanics | Chassis stability, contact, braking/stop behaviour and obstacle interaction |
| D6 Materials/thermal/fluids | Enclosure temperature, battery thermal limits, water/leak exposure and ventilation assumptions |
| D7 Electrical systems | Power, battery/BMS, sensor buses, communications and dock/charger interfaces |
| D8 AI/robotics | Identity-free occupancy; hazard evidence fusion; sensor-fault awareness; UNKNOWN/abstention |
| D9 Environment/human | Lighting, room layouts, pets/objects, accessibility, privacy, acoustics and household interaction |
| D10 Manufacturing | Enclosure, PCB, wiring, assembly, inspection, repairability and BOM |
| D11 Safety/security | No face/identity inference; safe stop, electrical/fire/water hazards, privacy and cybersecurity |
| D12 Lifecycle | Firmware updates, calibration, cleaning, battery replacement, maintenance and data deletion |

## Free-source candidate stack

Blender/BlenderProc for rooms and synthetic sensor views; FreeCAD for enclosure and chassis CAD; Gazebo + ROS 2 for mobile robotics and sensor simulation; KiCad for electronics; OpenCV/Open3D for vision/geometry. Use deterministic Python/local scripts for sensor fault injection and evidence fusion baselines.

## Research and verification boundaries

- H01 GT: simulator occupancy geometry, anonymous agent position and sensor state. No face recognition, identity inference, demographic inference or persistent cross-session identifiers.
- H02 GT: simulator hazard/event state, declared physical-source parameters, sensor response and injected fault state.
- Keep certified smoke/fire/gas/electrical protection independent; this research is not a substitute for certified detectors or emergency response.
- Use UNKNOWN when modalities conflict or a sensor is faulty/missing; do not infer no-hazard from missing evidence.
- Physical testing must use controlled safe fixtures and independent calibrated references.

## First implementation tranche

1. Define anonymous occupancy and sensor schemas; exclude identity fields by design.
2. Create room layouts and occupancy transitions with known simulator state.
3. Add bounded leak/temperature/electrical-load scenarios and sensor faults.
4. Establish per-sensor threshold and deterministic fusion baselines.
5. Test dropout, drift, stuck-at, stale timestamps, contradiction and abstention.
6. Complete privacy/threat/hazard review before any household deployment.

## Evidence status

Room simulation, robot integration, model training, physical home-hazard validation, certification and factory handoff: **NOT YET VERIFIED**.
