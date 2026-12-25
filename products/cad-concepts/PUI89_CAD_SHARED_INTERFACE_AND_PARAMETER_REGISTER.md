# PUI89 CAD Shared Interface & Parameter Register

**Revision:** 0.2.0  
**Status:** Concept baseline — all interfaces and parameters require engineering review.

## 1. Coordinate and modelling conventions

- Units: millimetres (mm), degrees (deg), kilograms (kg), newtons (N), newton-metres (N·m), volts (V), amperes (A), watts (W), watt-hours (Wh).
- Each independent product model uses a local right-handed coordinate frame.
- Unless a product drawing later overrides it: +X is forward/longitudinal, +Y is left/lateral, +Z is up/vertical.
- Model origin and datum surfaces must be defined in the released assembly drawing; the present concept models use convenient visual origins only.
- CAD envelope, service envelope, motion envelope and safety exclusion envelope must be separate controlled objects in the engineering release.
- Do not use rendered geometry as evidence of structural strength, collision safety, thermal performance or manufacturability.

## 2. Model status and parameter classes

| Class | Meaning | Permitted use |
|---|---|---|
| TARGET | User-approved target/range | Layout constraint; not proof of achieved dimensions |
| ILLUSTRATIVE | Placeholder selected only to make a visible concept model | Visualisation only; never procurement or fabrication |
| CALCULATED | Derived from verified inputs and a recorded calculation | Engineering review required |
| MEASURED | Captured from identified hardware with calibration and uncertainty | Evidence record required |
| TBD | No approved value | Must remain open; do not silently replace with a guess |

## 3. Product parameter register

| Product | Controlled known values | Placeholder/TBD values |
|---|---|---|
| Coconut Harvest AI | C01/C02 research scope only | Platform type/dimensions, reach, tree envelope, payload, loads, stability, tool and actuation |
| Sentinel | Quadruped inspection robot; S01/S02 research scope | Body dimensions/mass, actuator geometry, joint torque-speed, terrain envelope, battery, speed, payload |
| AI HOME | Four wheels; W 250–280, L 300–330, H 300–350 mm; complete mass target 4–6 kg; ceiling 10 kg | Payload, speed, braking, wheel size, threshold, runtime, battery, motor, material, ingress rating |
| AI NOMAD | Existing four-wheel luggage-assistant product; N01/N02 research scope | Case dimensions, payload, handle loads, wheel rating, drop/impact rating, battery, cooling and runtime |
| Global SUV | Advisory-only system; V01/V02 research scope | Vehicle platform/class, sensor part numbers, interfaces, timing tolerances, display, target market |
| Step-Through Scooter | Petrol-primary mild-hybrid; electric assist only; M01/M02 research scope | Vehicle class/market, frame geometry, engine/motor/battery ratings, braking, speed, mass and homologation |

## 4. System interface contracts to complete

Every interface must record: interface ID, source, destination, mechanical/electrical/data type, connector or protocol, units, coordinate frame, timestamp basis, update rate, latency budget, freshness timeout, accuracy/uncertainty, fault behaviour, safe state, cybersecurity boundary and verification evidence.

| Product | Minimum interface groups |
|---|---|
| Coconut Harvest AI | CH-MECH platform↔mast↔boom↔end-effector; CH-SENSE cameras↔calibration; CH-SAFE stop↔motion inhibit; CH-POWER source↔actuators |
| Sentinel | SE-MECH body↔hip↔leg↔foot; SE-SENSE IMU↔gait/contact; SE-POWER battery↔actuators/compute; SE-SAFE stop↔safe state/recovery |
| AI HOME | HM-MECH chassis↔wheel modules↔shell; HM-POWER battery/BMS↔distribution; HM-DATA sensors↔compute; HM-SAFE bumper/stop↔motion controller |
| AI NOMAD | NM-MECH case↔handle↔wheel modules; NM-THERM compute↔cooling path; NM-SENSE IMU/load/contact↔event estimator; NM-POWER battery↔loads |
| Global SUV | SUV-SENSE camera/radar/wheel speed/IMU↔time alignment; SUV-DATA perception↔risk fusion; SUV-HMI advisory↔driver; hard separation from steering/braking/propulsion |
| Scooter | SC-MECH chassis↔suspension↔brakes; SC-POWER petrol drivetrain↔electric assist↔battery protection; SC-SENSE IMU/wheel↔M02; SC-HMI rider warning |

## 5. v0.3 Detailed assembly layer

The v0.2 sources add conceptual subassemblies and layout references:

- AI HOME: chassis tray, four wheel modules, removable battery tray, compute bay, shell/service cover, sensor mast, bumper and cable corridor.
- Coconut Harvest AI: platform/deck, mast bearing, boom/joint, guarded tool envelope, sensor pole, stabiliser-foot placeholders and cable route.
- Sentinel: body shell/lid, four leg-link assemblies, hip mounts, sensor pod, protected battery volume and harness route.
- AI NOMAD: inner frame, shell/service panel, four wheel modules, handle rails, electronics/battery drawers, thermal duct and cable channel.
- Global SUV: generic vehicle envelope, sensor mount markers, ECU/HMI mounts and harness trunk; no actuation interfaces.
- Scooter: frame/footboard/seat layout, petrol-primary volume, electric-assist volume, battery enclosure, brake markers and harness route.

All mounts, fasteners, cable routes, guards, access panels and component blocks are layout placeholders. They do not specify connector standards, fastener grades, wire gauge, clearances, tolerances, materials or load ratings. The v0.3.0 models compile/export, pass aggregate mesh integrity checks and render to PNG; see PUI89_CAD_BUILD_AND_MESH_VALIDATION_v0_3.md. AI HOME envelope and ground placement, Sentinel ground datum and SUV lateral centring were corrected in v0.3.0. Assembly interference, kinematics and service clearances remain NOT VERIFIED.

## 6. Mandatory CAD review checklist

- [ ] Approved requirements and operating envelope linked to each major assembly.
- [ ] Master datum, coordinate frame, interface control document and revision control.
- [ ] Full mass properties and centre-of-gravity estimate with source for each component.
- [ ] Load cases, structural analysis, fatigue and safety factors appropriate to intended use.
- [ ] Motion/clearance, pinch/crush, entrapment, tip-over and dropped-object assessment.
- [ ] Battery, electrical isolation, overcurrent, thermal runaway and charging risk review where applicable.
- [ ] Cable routing, bend radius, strain relief, connector retention and service access.
- [ ] Thermal paths, ventilation and worst-case ambient/workload analysis.
- [ ] Tolerance stack, fasteners, materials, manufacturing method and inspection plan.
- [ ] BOM origin/control/traceability and commercial rights where software/model/data are included.
- [ ] Design FMEA / hazard register updated and residual risk approved by accountable reviewer.
- [ ] Verification plan and acceptance criteria approved before tests.
- [ ] Independent review for safety-critical design decisions.

## 7. No silent design assumptions

A visually plausible block is not a selected component. A CAD envelope is not a load rating. A sensor marker is not a sensor selection. A battery volume is not a battery design. A conceptual kinematic link is not a validated mechanism. Unknown or unsupported values remain TBD, and the design remains HOLD for fabrication until evidence closes the applicable gate.


## 8. v0.3.0 parallel engineering control

The six-product parallel execution baseline is defined in:
- `standards/PUI89_SIX_PRODUCT_PARALLEL_ENGINEERING_EXECUTION_v0_3.md`
- `standards/PUI89_SIX_PRODUCT_INTERFACE_CONTROL_REGISTER_v0_3.md`
- `standards/PUI89_SIX_PRODUCT_EXECUTION_BOARD_v0_3.md`

Each product must separately define operating envelope, assembly tree, interface endpoints, safe states, fault behaviour, service/motion/safety envelopes, verification criteria and evidence. Shared templates are reusable infrastructure, not evidence of product approval. Continue all six digital workstreams concurrently; AI HOME remains first physical-prototype priority only.

The v0.2.0 CAD sources remain concept models until actual OpenSCAD compilation/rendering, geometry/clearance review, engineering calculations and appropriate physical tests are completed. Current compile/render status: NOT TESTED.
