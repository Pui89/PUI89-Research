# PUI89 12D Engineering Profile — Coconut Harvest AI

**Research topics:** C01, C02  
**Status:** DOCUMENTED / PROPOSED. No machine, prototype, simulation result, field performance or manufacturing readiness is claimed.

## Product engineering intent

Develop a safe, maintainable coconut-harvesting system with perception, localization and mechanical handling as separately verified subsystems. The current research scope is limited to observable external-appearance groups (C01) and occlusion-aware 3D localization/reconstruction (C02). Neither topic establishes biological maturity, harvest readiness, arm reachability or safe harvesting.

## 12D application

| Dimension | Application and required evidence |
|---|---|
| D1 Geometry | Coconut/cluster dimensions, orchard coordinate frames, reach envelope and measurement uncertainty |
| D2 Technical definition | Camera mounting, mechanical interfaces, drawing datums and sensor/electrical schematics |
| D3 3D | Editable orchard, coconut, branch, platform and manipulator CAD/scene assemblies; clearance review |
| D4 Time & motion | Observation-to-localization sequence, arm trajectory concepts, cycle timing and motion envelope |
| D5 Mechanics | Loads, contact, grip, branch interaction, vibration and stability; do not infer safe contact from visuals |
| D6 Materials/thermal/fluids | Outdoor material exposure, water ingress, heat, dust and relevant actuator thermal limits |
| D7 Electrical systems | Power budget, sensor/actuator wiring, emergency stop and communication interfaces |
| D8 AI/robotics | C01 appearance grouping; C02 3D localization; uncertainty and UNKNOWN when hidden/unobservable |
| D9 Environment/human | Wind, rain, lighting, foliage occlusion, terrain, operator exclusion zones and ergonomics |
| D10 Manufacturing | Frame/arm BOM, standard components, tolerances, assembly, inspection and service access |
| D11 Safety/security | Fall/drop hazards, pinch/crush zones, emergency stop, fault containment and access control |
| D12 Lifecycle | Field maintenance, corrosion/wear inspection, spare parts, cleaning, battery/service and end-of-life |

## Free-source candidate stack

Blender + BlenderProc for procedural orchard scenes and synthetic RGB/depth/masks; FreeCAD for mechanical parts/assemblies and drawings; Project Chrono or MuJoCo for appropriate dynamics/contact studies; KiCad for control electronics; OpenCV/Open3D for vision and 3D geometry. Use OpenFOAM only when a defined airflow/thermal/fluid question justifies it.

## Research and verification boundaries

- C01 automatic GT: generator appearance/material parameters and deterministic observable-appearance rules.
- C02 automatic GT: known 3D transforms/mesh geometry, camera calibration and rendered depth.
- Keep unobservable targets UNKNOWN. Do not use AI predictions as GT.
- Separate perception/localization validation from manipulation, reachability, collision avoidance and harvesting safety.
- Physical harvesting requires separate hazard analysis, controlled test fixtures and independently measured references.

## First implementation tranche

1. Freeze camera, coordinate-frame and scene schemas.
2. Create a low-complexity procedural orchard/coconut scene and deterministic C01/C02 records.
3. Export editable CAD and camera calibration metadata.
4. Add group-held-out splits, occlusion strata, geometry/leakage audits and CPU baselines.
5. Record actual test logs before advancing any evidence state.
6. Build a separate mechanical demonstrator only after requirements and safety review.

## Evidence status

CAD execution, simulator execution, model training, physical harvesting tests, certification and factory handoff: **NOT YET VERIFIED**.
