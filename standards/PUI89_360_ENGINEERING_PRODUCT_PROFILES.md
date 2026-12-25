# PUI89 360° Engineering — six product profiles

**Status:** PROPOSED engineering profiles. Concept/research evidence only unless separately demonstrated. A profile is not a product safety case, certification, prototype test or manufacturing-readiness claim.

## Shared minimum before prototype/release
- Product hazard analysis, safe-state and stop conditions.
- Threat model, asset/data inventory, secure update and vulnerability response plan.
- Measurable performance, energy, thermal, reliability and environmental budgets.
- Failure-mode analysis and fault-recovery evidence.
- Privacy/data lifecycle review.
- Modular service/repair plan, BOM and manufacturing/testability plan.
- Requirement-to-test traceability and target-market compliance review.

## 1. Coconut Harvest AI
**Research links:** C01 observable appearance grouping; C02 multi-view geometric localization.  
**Key engineering concerns:** moving boom/tooling, reach envelope, falling objects, people/animals in work zone, unstable ground and loss of localisation. Independent interlocks and emergency stop; AI perception cannot directly authorise cutting. Weather/dust/water protection, camera recalibration, serviceable boom/camera/tool modules, orchard energy per task and replaceable wear parts.  
**Required validation:** reach-envelope and stability analysis; guarded motion and stop tests; occlusion/localisation fault injection; weather/ingress and vibration tests; timed module replacement and recalibration; energy/task measurement.

## 2. PUI89 Sentinel
**Research links:** S01 terrain traversability; S02 vibration source attribution.  
**Key engineering concerns:** quadruped motion, fall/entrapment, terrain collapse, actuator overheating, battery and remote-control loss. Define speed/force/torque envelope, safe stop/recovery, human exclusion and degraded locomotion. Test rough terrain, vibration, water/heat/ingress; serviceable legs, joints, batteries and sensors.  
**Required validation:** terrain-specific stability/mobility tests; emergency stop and communication-loss tests; actuator thermal/endurance tests; sensor fault injection; field repair/recalibration tests.

## 3. AI HOME
**Research links:** H01 identity-free occupancy; H02 multimodal home hazard evidence.  
**Key engineering concerns:** false occupancy/hazard inference must not be sole basis for critical actuation or emergency assurance. Local processing, identity-free sensing, sensor freshness/health, independent certified alarms where required, secure pairing, minimal retention, battery/standby budgets and easy sensor replacement.  
**Required validation:** multi-room/pet/visitor tests; false absence/presence cost analysis; correlated sensor/network fault tests; privacy leakage and deletion tests; standby energy and battery-life measurement; sensor replacement/calibration tests.

## 4. AI NOMAD
**Research links:** N01 luggage handling-event reconstruction; N02 thermal RC residual diagnosis.  
**Key engineering concerns:** protect belongings and battery/thermal system; event inference is not damage proof, and thermal model is not a protective cutoff. Define thermal limits with hardware protection, secure firmware, privacy-minimised event data, replaceable battery/fan/sensor/wheel modules, drop/impact/endurance testing and energy per travel day.  
**Required validation:** drop/impact and rolling endurance tests; payload and wheel/surface variation; independent thermal cutoff and cooling fault tests; secure update/recovery; timed repair and energy-per-day measurement.

## 5. PUI89 AI Global SUV
**Research links:** V01 road/water hazard state; V02 asynchronous multimodal risk evidence.  
**Key engineering concerns:** driver authority and independent vehicle safety controls remain primary. Automotive functional safety and cybersecurity applicability review; secure software updates, sensor authenticity/time synchronisation, degraded sensor modes, environmental durability, service calibration, energy/thermal budgets and homologation path.  
**Required validation:** safety concept and hazard analysis; automotive cybersecurity threat analysis; sensor time-sync/fault tests; environmental and durability tests; update/rollback tests; vehicle-level validation and market approval by qualified parties.

## 6. AI Step-Through Scooter
**Research links:** M01 rider-view flood hazard; M02 two-wheel yaw anomaly.  
**Key engineering concerns:** rider retains control; research estimates do not authorise riding or control stability. Define braking/steering boundaries and closed-course test envelope; sensor faults, wet-road/visibility conditions, battery/electrical safety, secure updates, replaceable sensor modules and service calibration.  
**Required validation:** controlled closed-course handling and braking tests; sensor fault and degraded-mode tests; wet-weather/visibility tests; electrical/battery safety review; secure update and post-repair calibration.

## Product evidence boundary
The linked research topic contributes component evidence only; it cannot independently establish whole-product safety, cybersecurity, durability, manufacturability, certification or customer readiness.
