# AI Step-Through Scooter — Next-Stage Engineering Work Package

**Status:** PROPOSED / NOT VERIFIED. **Powertrain boundary:** petrol-primary mild-hybrid with electric assist.

## Product boundary
A step-through scooter; petrol remains the primary propulsion source and electric power is assist only. M01 is rider-view flood hazard assessment; M02 is a simplified two-wheel yaw anomaly model under sensor faults. Neither authorises riding nor replaces braking/stability protections.

## Immediate deliverables
1. Define target markets, rider/user profiles, vehicle class, duty cycle, speed/load envelope, road/weather conditions and intended mild-hybrid operating modes.
2. Create system architecture for engine, electric assist motor, battery, inverter/controller, transmission, braking, steering, chassis, sensors and rider HMI. Keep component ratings TBD until requirements and regulations are reviewed.
3. Develop packaging CAD and mass/centre-of-gravity budgets; assess service access, heat zones, ingress, vibration and crash/impact exposure.
4. Define independent mechanical braking and electrical/battery protection boundaries; AI must not command or inhibit safety-critical braking/steering.
5. Define electrical isolation, fuse/protection, thermal monitoring, charging/regen assumptions and safe service procedures with qualified engineering review.
6. Simulate M01 flood/visibility/edge scenarios and M02 yaw-model/fault scenarios, including IMU/wheel faults, friction mismatch and UNKNOWN.
7. Map applicable vehicle classification, emissions, electrical/battery and road-approval requirements for each intended market before design freeze.

## Gate blockers
- Target market, legal vehicle category, engine/motor/battery ratings, braking performance, speed and mass limits not approved.
- No verified chassis dynamics, brake performance, battery safety, emissions, homologation or closed-course testing.
- No public-road testing or riding recommendation based on AI outputs.

## Acceptance records to create
SC-REQ; SC-PT powertrain architecture; SC-CAD; SC-MASS; SC-BRAKE; SC-ELEC battery/electrical safety; SC-M01/M02 protocols; SC-REG market applicability matrix; SC-BOM provenance register.

**Next gate:** P0 vehicle classification + P1 architecture/safety review.
