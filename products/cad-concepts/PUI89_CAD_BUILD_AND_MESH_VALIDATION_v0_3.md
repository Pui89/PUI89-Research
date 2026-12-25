# PUI89 CAD Build and Mesh Validation — v0.3.0

**Status:** OpenSCAD compile/export PASS 6/6; mesh integrity checks PASS 6/6; PNG render PASS 6/6.  
**Scope:** six v0.3.0 detailed concept assembly sources.  
**Environment:** local OpenSCAD CLI; STL analysis with trimesh; headless image rendering through Xvfb.  
**Evidence boundary:** these checks establish source compilation and basic exported-mesh integrity only. They do not establish engineering correctness, assembly fit, interference-free motion, structural strength, safety, or manufacturing readiness.

## 1. Executed results

| Product | OpenSCAD compile / STL export | Mesh watertight | Winding consistent | Disconnected mesh components | STL bounds (mm) |
|---|---|---|---|---:|---|
| Coconut Harvest AI | PASS | PASS | PASS | 1 | X -571.0..758.7; Y -456..456; Z 0..2356.9 |
| AI HOME | PASS | PASS | PASS | 3 | X 0..265; Y 0..315; Z 0..325 |
| AI NOMAD | PASS | PASS | PASS | 5 | X 0..360; Y -33..273; Z 0..1002 |
| Step-Through Scooter | PASS | PASS | PASS | 3 | X -250..1570; Y -150..150; Z 0..1060 |
| Sentinel | PASS | PASS | PASS | 6 | X -297.8..297.8; Y -286..286; Z 0.5..630.8 |
| AI Global SUV | PASS | PASS | PASS | 4 | X 250..4450; Y -1125..1125; Z 0..1965.4 |

- OpenSCAD generated an STL for each model and reported a 3D top-level object with simple geometry.
- Trimesh checks reported watertight = true and winding consistent = true for all six aggregate STL exports.
- PNG render succeeded for all six models using Xvfb to provide a virtual display.
- STL component counts represent disconnected solids in the aggregate assembly export. They are not a pass/fail collision metric; separate service modules and visual placeholders can remain disconnected by design.

## 2. v0.3 geometry corrections made

1. **AI HOME:** moved wheel modules inside the approved external envelope and raised wheel centres to the ground datum. The aggregate exported bounds now equal 265 × 315 × 325 mm, within the approved target ranges. This is an envelope check only; it does not validate wheel clearance, traction, braking or stability.
2. **Sentinel:** moved the concept assembly into a ground-referenced coordinate frame so the lowest foot geometry is approximately Z=0 rather than extending below the ground datum. Link lengths and gait remain illustrative and unvalidated.
3. **AI Global SUV:** centred the generic body envelope laterally to match the wheel/sensor coordinate convention. Tire envelopes extend beyond the nominal body width as expected for the illustrative layout. This remains a generic visual integration model, not a vehicle-specific design.
4. **All six models:** added positive-dimension assertions; AI HOME also asserts its approved target envelope ranges.

## 3. Render evidence

Six per-product PNG renders were generated successfully. A contact sheet is available as a local review artifact; it is not a manufacturing drawing or photorealistic product presentation.

## 4. Not established

- Assembly interference, moving-part collision, wheel sweep, kinematic reach, service clearance, tolerance stack-up or fastener accessibility.
- Structural, fatigue, stability, braking, traction, thermal, electrical, battery, ingress, EMC, cybersecurity or functional-safety performance.
- Correctness of illustrative dimensions for products other than AI HOME.
- Supplier/part selection, BOM, cost, manufacturing process, certification, homologation or regulatory compliance.
- Physical prototype performance or intended-use validation.

**Release remains HOLD.** Use these models for concept review and further engineering only. Do not fabricate or operate hardware from these models without approved requirements, calculations, safety review and controlled test procedures.
