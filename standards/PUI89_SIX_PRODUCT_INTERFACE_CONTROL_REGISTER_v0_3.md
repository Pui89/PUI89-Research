# PUI89 Six-Product Interface Control Register — v0.3.0

**Status:** PROPOSED template. No interface values below are approved or measured.  
**Units:** SI; mechanical geometry in mm; electrical/data units declared per interface.  
**Rule:** UNKNOWN/TBD is valid; do not invent connector, voltage, protocol, timing or safety limits.

## Common interface record

| Field | Required value |
|---|---|
| Interface ID / revision | Stable unique identifier |
| Product / subsystem | One of the six products and assembly endpoints |
| Source → destination | Named module on each side |
| Interface class | Mechanical / electrical power / signal / data / thermal / fluid / human-machine |
| Geometry / connector | Drawing datum, mounting pattern, connector/pinout; TBD until selected |
| Units / coordinate frame | Explicit SI units, right-handed frame and sign convention |
| Electrical limits | Voltage/current/power/insulation/protection; TBD until calculated/selected |
| Protocol / data schema | Versioned protocol, message fields, error handling; TBD until selected |
| Timing | Timestamp source, rate, latency, synchronisation and freshness; TBD until requirements exist |
| Quality | Accuracy, uncertainty, calibration, validity and sensor-health flags |
| Fault behaviour | Missing, stale, biased, drifting, saturated, contradictory, corrupted and disconnected cases |
| Safe state | Defined response, stop/restart conditions and recovery |
| Cybersecurity | Trust boundary, authentication, privilege, integrity and update path |
| Verification | Method, criterion, configuration, evidence URI/hash, reviewer and status |

## P1 — Coconut Harvest AI

| Interface ID | From → to | Class | Required definition / open questions |
|---|---|---|---|
| CH-MECH-01 | Platform → mast/bearing | Mechanical | Mounting datum, overturning loads, vibration, fasteners, service access — TBD |
| CH-MECH-02 | Mast → boom/joint | Mechanical | Reach envelope, joint range, load cases, retention and hard stops — TBD |
| CH-MECH-03 | Boom → guarded tool interface | Mechanical/power | Guard, retention, energy isolation, manual release; tool remains non-functional concept |
| CH-SENSE-01 | Camera/sensors → perception compute | Data/power | Calibration, frame, timestamp, bandwidth, health and dropout — TBD |
| CH-SAFE-01 | Operator stop → motion inhibit | Safety signal | Independent circuit architecture, safe state and proof test — TBD |
| CH-POWER-01 | Power source → drive/actuators/compute | Electrical | Voltage, current, protection, isolation and emergency disconnect — TBD |

## P2 — PUI89 Sentinel

| Interface ID | From → to | Class | Required definition / open questions |
|---|---|---|---|
| SE-MECH-01 | Body → hip modules | Mechanical | Joint axes, mounting datum, peak/continuous loads and service access — TBD |
| SE-MECH-02 | Leg links → foot/contact module | Mechanical | Range, retention, contact geometry, impact and replaceability — TBD |
| SE-SENSE-01 | IMU/contact/terrain sensors → compute | Data/power | Frames, synchronisation, calibration, health and fault flags — TBD |
| SE-POWER-01 | Battery/BMS → actuators/compute | Electrical | Voltage/current, peak load, isolation, thermal and safe disconnect — TBD |
| SE-SAFE-01 | Operator stop → actuator inhibit | Safety signal | Independent stop, loss-of-link response, safe recovery — TBD |
| SE-COMMS-01 | Operator station ↔ robot | Data/radio | Authentication, range, loss-of-link timeout, replay protection — TBD |

## P3 — AI HOME

| Interface ID | From → to | Class | Required definition / open questions |
|---|---|---|---|
| HM-MECH-01 | Chassis → four wheel modules | Mechanical | Pattern, alignment, wheel sweep, loads, service replacement — TBD |
| HM-MECH-02 | Chassis → shell/bumper | Mechanical/safety | Clearance, impact path, retention and access — TBD |
| HM-POWER-01 | Battery/BMS → protected distribution | Electrical | Chemistry/capacity TBD; fuse, isolation, charge and thermal requirements |
| HM-DATA-01 | Identity-free sensors → compute | Data/power | Purpose, frame, calibration, freshness, privacy and fault handling |
| HM-SAFE-01 | Physical bumper/stop → motion inhibit | Safety signal | Independent stop path, safe state, restart and proof test — TBD |
| HM-THERM-01 | Compute/power → enclosure/air path | Thermal | Heat loads, ambient, ventilation, surface temperature — TBD |

## P4 — AI NOMAD (existing luggage assistant)

| Interface ID | From → to | Class | Required definition / open questions |
|---|---|---|---|
| NM-MECH-01 | Case frame → handle/rails | Mechanical | Pull, bending, fatigue, locking and pinch protection — TBD |
| NM-MECH-02 | Frame → four wheel modules | Mechanical | Shock, rolling, curb/drop, retention and replacement — TBD |
| NM-POWER-01 | Battery/BMS → compute/drive | Electrical | Capacity, peak current, protection and transport rules — TBD |
| NM-THERM-01 | Compute/heat sources → cooling path | Thermal | Thermal resistance/capacitance, airflow, blocked duct and fan fault — TBD |
| NM-SENSE-01 | IMU/load/contact sensors → event estimator | Data/power | Time sync, calibration, impact uncertainty and UNKNOWN behaviour |
| NM-SERVICE-01 | Service panel → replaceable modules | Mechanical | Tool access, connector access, ingress after service — TBD |

## P5 — PUI89 AI Global SUV (advisory only)

| Interface ID | From → to | Class | Required definition / open questions |
|---|---|---|---|
| SUV-SENSE-01 | Camera/radar → perception compute | Data/power | Vehicle-specific protocol, calibration, timestamp and diagnostics — TBD |
| SUV-SENSE-02 | Wheel speed/IMU → fusion compute | Data | Signal source, frame, rate, synchronisation, validity — TBD |
| SUV-POWER-01 | Vehicle accessory supply → protected compute | Electrical | Vehicle transient, isolation, fuse, sleep/wake and EMC — TBD |
| SUV-DATA-01 | Risk fusion → advisory HMI | Data/HMI | Warning priority, freshness, driver acknowledgement and fail-silent rules |
| SUV-CYB-01 | Diagnostic/update interface → ECU | Cybersecurity | Authentication, least privilege, signed update and recovery — TBD |
| SUV-BOUNDARY-01 | Advisory system ↔ vehicle controls | Safety boundary | Explicitly NO steering/braking/propulsion actuation; physical/logical isolation evidence required |

## P6 — AI Step-Through Scooter

| Interface ID | From → to | Class | Required definition / open questions |
|---|---|---|---|
| SC-MECH-01 | Frame → steering/suspension | Mechanical | Geometry, loads, fatigue, clearances and service — TBD |
| SC-MECH-02 | Frame → front/rear brake assemblies | Mechanical/safety | Brake architecture, loads, redundancy and acceptance criteria — TBD |
| SC-POWER-01 | Petrol drivetrain ↔ electric-assist subsystem | Mechanical/electrical | Torque envelope, isolation, disengagement and thermal separation — TBD |
| SC-POWER-02 | Battery/BMS → assist inverter/controller | Electrical | Chemistry/capacity, current, isolation, overcurrent and thermal protection — TBD |
| SC-SENSE-01 | IMU/wheel sensors → anomaly estimator | Data/power | Frame, calibration, rate, fault flags and UNKNOWN behaviour — TBD |
| SC-HMI-01 | Advisory output → rider display | HMI | Warning priority, visibility, distraction and fail-silent behaviour — TBD |

## Approval and change control

An interface can progress only through PROPOSED → REVIEWED → APPROVED → IMPLEMENTED → VERIFIED. Approval requires both endpoint owners, safety/security review where applicable, versioned drawings/schema and acceptance criteria. Any change to connector, geometry, voltage, protocol, timing, calibration, software, supplier or fault response triggers impact analysis and regression review. No TBD is treated as an approval.
