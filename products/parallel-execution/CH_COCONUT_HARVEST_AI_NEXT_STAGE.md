# Coconut Harvest AI — Next-Stage Engineering Work Package

**Status:** PROPOSED / NOT VERIFIED. **Priority:** parallel digital engineering; physical build is gated.

## Product boundary
AI-assisted coconut harvesting system. C01 remains observable external-appearance grouping only (four bins); it does not infer biological maturity or harvest readiness. C02 remains multi-view geometric localisation, with four lateral views and calibration/reprojection evidence.

## Immediate deliverables
1. Define operating scenarios: tree/canopy geometry, ground slope, access, weather, operator position, bystander exclusion and emergency recovery.
2. Create system block diagram: perception, calibration, localisation, planning, mechanical reach/tool, power, operator interface, safety controls.
3. Create CAD envelope for base, mast/boom, joints, end-effector, guards, cable routing and service access. Dimensions/load ratings remain TBD pending site and payload assumptions.
4. Calculate reach, payload moment, overturning/stability margin, joint loads, braking/anchoring needs and dropped-object exposure before selecting actuators.
5. Define independent emergency stop, safe motion limits, exclusion-zone controls and a manual recovery method. AI perception must not be the sole authorisation to cut.
6. Define C01/C02 simulation cases: lighting/OOD, occlusion, view/calibration perturbation, camera dropout, reprojection residual and UNKNOWN.
7. Create BOM candidates only after requirements; screen origin, ownership/control, supplier traceability, licenses and commercial rights.

## Gate blockers
- No confirmed site envelope, tree geometry distribution, payload, reach, duty cycle or operating weather limits.
- No verified structural calculations, physical stop, guarding, actuator sizing or field risk assessment.
- No physical harvesting capability or safety claim until E2+ and appropriate E3 evidence exists.

## Acceptance records to create
CH-SYS requirements; CH-CAD assembly tree; CH-LOAD load-case workbook; CH-SAFE hazard controls; CH-IF interface contract; CH-VTP test plan; CH-BOM provenance register.

**Next gate:** P0 scope + P1 architecture review. No hardware purchase/build authorised by this plan.
