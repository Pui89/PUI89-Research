# PUI89 Six-Product Parametric CAD Concept Pack

**Revision:** 0.3.0 — six-product parallel engineering baseline and compiled/rendered detailed CAD concept models  
**Format:** OpenSCAD source (.scad), editable parametric solids  
**Status:** CONCEPT / NOT ENGINEERING-RELEASED / NOT PHYSICALLY VERIFIED

This pack gives all six active products a parallel, inspectable 3D architecture starting point. Each model is intentionally modular and can be opened independently in OpenSCAD. Geometry is schematic: it communicates subsystem placement and interfaces, not manufacturing geometry.

## Parallel engineering control — v0.3.0

The six-product execution baseline, interface-control register and execution board are maintained in:

- `standards/PUI89_SIX_PRODUCT_PARALLEL_ENGINEERING_EXECUTION_v0_3.md`
- `standards/PUI89_SIX_PRODUCT_INTERFACE_CONTROL_REGISTER_v0_3.md`
- `standards/PUI89_SIX_PRODUCT_EXECUTION_BOARD_v0_3.md`

All six product digital workstreams are intended to progress concurrently. AI HOME is first physical-prototype priority, not the only active workstream. The execution board distinguishes concept/static checks from compilation, simulation, physical testing and validation. Current CAD compile/render status remains NOT TESTED.

## Models

### Detailed assembly layouts — v0.3.0

The six v0.3.0 source models compile to STL, pass aggregate mesh watertight/winding checks, and render to PNG in a virtual display. See `PUI89_CAD_BUILD_AND_MESH_VALIDATION_v0_3.md` for measured bounds and limits. The v0.2.0 sources are retained as prior revision history.

| Product | v0.3.0 detailed model |
|---|---|
| Coconut Harvest AI | `CH_COCONUT_HARVEST_AI_DETAILED_ASSEMBLY_v0_3.scad` |
| PUI89 Sentinel | `SE_SENTINEL_DETAILED_ASSEMBLY_v0_3.scad` |
| AI HOME | `HM_AI_HOME_DETAILED_ASSEMBLY_v0_3.scad` |
| AI NOMAD | `NM_AI_NOMAD_DETAILED_ASSEMBLY_v0_3.scad` |
| PUI89 AI Global SUV | `SUV_AI_ADVISORY_DETAILED_INTEGRATION_v0_3.scad` |
| AI Step-Through Scooter | `SC_MILD_HYBRID_SCOOTER_DETAILED_ASSEMBLY_v0_3.scad` |

### Detailed assembly layouts — v0.2.0

Each product now has a second, more detailed source model with modular subsystem layout, service/removable-panel representation, mounting placeholders, cable/harness routes, and exploded-view toggles where useful. These remain schematic and are not manufacturing drawings.

| Product | Detailed model |
|---|---|
| Coconut Harvest AI | `CH_COCONUT_HARVEST_AI_DETAILED_ASSEMBLY_v0_2.scad` |
| PUI89 Sentinel | `SE_SENTINEL_DETAILED_ASSEMBLY_v0_2.scad` |
| AI HOME | `HM_AI_HOME_DETAILED_ASSEMBLY_v0_2.scad` |
| AI NOMAD | `NM_AI_NOMAD_DETAILED_ASSEMBLY_v0_2.scad` |
| PUI89 AI Global SUV | `SUV_AI_ADVISORY_DETAILED_INTEGRATION_v0_2.scad` |
| AI Step-Through Scooter | `SC_MILD_HYBRID_SCOOTER_DETAILED_ASSEMBLY_v0_2.scad` |



| Product | Model | Scope |
|---|---|---|
| Coconut Harvest AI | `CH_COCONUT_HARVEST_AI_CONCEPT.scad` | Platform envelope, support structure, articulated reach assembly, end-effector placeholder, sensor mast |
| PUI89 Sentinel | `SE_SENTINEL_QUADRUPED_CONCEPT.scad` | Quadruped body, four articulated legs, sensor mast and protected payload bay |
| AI HOME | `HM_AI_HOME_CONCEPT.scad` | Four-wheel indoor robot; 250–280 × 300–330 × 300–350 mm target envelope; 4–6 kg target, 10 kg ceiling |
| AI NOMAD | `NM_AI_NOMAD_LUGGAGE_CONCEPT.scad` | Four-wheel luggage shell, handle, wheel modules, sensor and thermal/compute bay |
| PUI89 AI Global SUV | `SUV_AI_ADVISORY_INTEGRATION_CONCEPT.scad` | Illustrative vehicle envelope with camera/radar/IMU/wheel-speed sensing and advisory HMI; no actuation |
| AI Step-Through Scooter | `SC_MILD_HYBRID_SCOOTER_CONCEPT.scad` | Step-through vehicle envelope, petrol-primary powertrain volume, electric-assist volume and battery bay |

## Open and inspect

1. Install the free OpenSCAD desktop application from its official project distribution.
2. Open any `.scad` file.
3. Press F5 for preview; F6 for full render.
4. Use the parameter block at the top of each file to adjust the schematic envelope.
5. Export STL only for visual/fit-study use; an STL export is not a manufacturing-ready part.

No downloads or local execution are required to review the source on GitHub.

## Design truth and limitations

- AI HOME's external envelope uses the centre of the supplied target ranges (265 × 315 × 325 mm) as a **visual layout target only**. The full allowed target ranges are preserved in comments and parameter limits.
- Other products have no approved dimensional envelopes in the available design baseline. Their default dimensions are explicitly marked **illustrative placeholders**, not product requirements.
- Product-specific payload, loads, speed, torque, power, battery chemistry/capacity, braking, stability, thermal limits, IP rating, materials and regulatory class remain TBD unless explicitly documented elsewhere.
- No motor, battery, sensor, fastener or supplier part number is selected.
- The SUV model is an advisory-system integration visualisation, not a new vehicle design. AI outputs do not control steering, braking or propulsion.
- The scooter is petrol-primary with electric assist. The model is not a validated powertrain design.
- The Coconut Harvest AI end-effector is a non-functional placeholder; no cutting mechanism or actuation specification is implied.
- Sentinel is a visual quadruped layout only; no gait, torque, fall safety or locomotion performance is validated.
- AI HOME does not use face identification. The model does not imply a certified home alarm or autonomous safety function.
- AI NOMAD remains the existing luggage-assistant product; no “AI NOMAD 2027” product is introduced.

## Engineering release gates

Before any model is treated as engineering CAD, add verified requirements and engineering evidence for: coordinate system, interfaces, material, tolerances, loads, centre of gravity, structural margins, motion envelopes, electrical/power architecture, thermal analysis, safety controls, service access, manufacturing process and test acceptance criteria.

**Do not fabricate, energise or test a physical system from this schematic pack alone.**
