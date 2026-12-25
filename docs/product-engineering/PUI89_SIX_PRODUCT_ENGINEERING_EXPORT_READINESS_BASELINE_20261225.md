# PUI89 Six-Product Engineering & Export-Readiness Baseline

**Document ID:** PUI89-IPES-6P-ENG-BASELINE-20261225  
**Version:** 0.1 — engineering baseline for requirements capture  
**Date:** 25 December 2026  
**Status:** DOCUMENTED / PROPOSED — NOT A RELEASED DESIGN  
**Portfolio:** Six existing PUI89 products; twelve separate research topics  
**Project status:** PUI89 is an unregistered, founder-led independent initiative. It is not represented here as a registered company, manufacturer, approved supplier, or certified product organization.

## 1. Purpose and limits

This document establishes a practical engineering path from concept models to evidence-backed product designs that can be evaluated for manufacture and destination-market conformity. It is a requirements and architecture baseline, not a production BOM, released CAD package, supplier nomination, test report, EU Declaration of Conformity, vehicle type approval, or certification.

No product is currently declared factory-ready, commercially ready, CE-compliant, EU type-approved, or validated in physical operation on the basis of this document. A concept render, simulation, component family, or proposed material is not proof of conformity.

The intended outcome is **design-for-compliance and design-for-manufacture**, with separate evidence gates for every product and destination market. No responsible engineering process can guarantee acceptance in every country or guarantee that a regulator, test laboratory, customs authority, distributor, or customer will never reject a product.

## 2. Portfolio boundary

The portfolio remains exactly six products:

1. Coconut Harvest AI
2. Sentinel All-Terrain Inspection Robot Dog
3. AI HOME (identity-free; no face ID)
4. AI NOMAD (existing four-wheel luggage assistant; not a quadruped)
5. PUI89 AI Global SUV (petrol engine primary, mild-hybrid electric assist; AI advisory scope)
6. AI Step-Through Scooter (petrol primary, mild-hybrid electric assist)

Shared AI Core is common infrastructure, not a seventh product. The twelve canonical research topics remain a separate research programme supporting these products; they are not twelve additional products. Use the canonical registry at `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md` as the source of truth for topic IDs, titles, product mapping, scope and automatic ground-truth boundaries.

## 3. Project and legal-entity language

Until a legal entity is formally registered and the facts are verified:
- Describe PUI89 as an **independent AI & robotics initiative / project**.
- Do not call PUI89 a registered company, legal manufacturer, OEM, exporter, notified body, approved supplier, or certified organization.
- Do not issue supplier declarations, commercial invoices, product declarations, warranties, or regulatory declarations in the name of a nonexistent legal entity.
- A future legal manufacturer/importer/economic operator must be identified before placing regulated products on the EU market.
- Keep founder-led design work, supplier discussions, prototype work and future commercial operations clearly distinguished.

## 4. Engineering operating system

Apply PUI89 Integrated Product Engineering System (IPES), Global Compliance & Product Assurance (GCPA), and PUI89 360° Engineering as project frameworks. These are internal working methods, not external certifications.

Lifecycle: Research → Requirements → Architecture → Design → Simulation → Prototype → Verification → Validation → Industrialisation → Production → Maintenance → End of Life.

Mandatory cross-product principles:
- Safety-by-Design and Security-by-Design.
- Quality-by-Design and Compliance-by-Design.
- Reliability, serviceability, repairability and maintainability.
- Offline-first operation where the product use case requires it.
- Secure device identity, secure boot/update, vulnerability handling and software bill of materials where applicable.
- Human factors, accessibility, foreseeable misuse and safe failure behaviour.
- Material traceability, restricted-substance screening and end-of-life planning.
- No unsupported AI autonomy or safety claims.

## 5. Evidence status vocabulary

Use only these states:
- PROPOSED: design candidate; not yet checked.
- DISCOVERED: source or candidate located.
- SCREENED: preliminary technical/legal review completed.
- RIGHTS_APPROVED: evidence supports the intended use and commercial/AI-training rights, where data is involved.
- APPROVED: authorized design decision recorded against defined criteria.
- IMPLEMENTED: artifact or component integrated; commit/build evidence exists.
- TRAINED: model training run is reproducible and logged.
- TESTED: defined test executed with retained results.
- VALIDATED: independent or appropriately controlled evidence demonstrates requirements in the declared operating envelope.

Use DOCUMENTED / IMPLEMENTED / TESTED / NOT YET VERIFIED for artifact status. Do not advance a status without dated evidence, responsible reviewer, configuration/version, acceptance criteria and retained result.

## 6. Common real-component selection rules

A component is not considered selected merely because a product family or generic description is named. Each production-intent component record must contain:

| Required field | Required evidence |
|---|---|
| Function and interface | System requirement, mechanical/electrical/software interface |
| Manufacturer | Legal manufacturer name and official product identity |
| Exact part number | Exact orderable MPN, suffix and revision |
| Datasheet | Manufacturer-controlled revision and date |
| Ratings | Voltage/current/power, torque/speed, load, temperature, IP, duty cycle as applicable |
| Materials | Exact grade, temper, coating, flammability or chemical declaration as applicable |
| Compliance | Applicable test reports/declarations/certificates; verify scope and model identity |
| Lifecycle | Availability, PCN/EOL policy, lead time, second source |
| Traceability | Lot/serial/batch, country of origin and supplier chain |
| Rights/security | Firmware/software licence, SBOM, vulnerability and update support |
| Verification | Bench test, integration test and acceptance result |

Do not invent MPNs, supplier names, certificates, test ratings or prices. Use candidate status until the exact manufacturer's documentation is inspected. Obtain written confirmation from suppliers for production availability, change notification, traceability, export restrictions and permitted use.

## 7. Material engineering rules

Material names in concept designs are placeholders until a material specification is released. The released specification must identify exact standard/grade, temper or condition, thickness/diameter, product form, surface treatment, joining process, allowable property range, test/certificate requirements and approved substitutions.

Material qualification must consider:
- Strength, stiffness, fatigue, impact, creep and wear.
- Corrosion, humidity, UV, temperature, chemicals, cleaning agents and outdoor exposure.
- Flammability and heat release where relevant.
- Electrical insulation, dielectric strength, tracking and thermal ageing where relevant.
- Restricted substances, REACH obligations, RoHS scope and supplier declarations where applicable.
- Recyclability, repairability, disassembly and end-of-life routes.
- Manufacturing process capability, tolerances, weldability/machinability/formability and quality controls.

A generic material suggestion (e.g. aluminium, stainless steel, PC-ABS, TPU) is not a released material selection.

## 8. Product engineering baselines

### 8.1 Coconut Harvest AI

**Intended function to define:** mechanised assistance for coconut detection, localisation and harvesting operations. Final intended use, operator interaction, tree/crop envelope, terrain and attachment/tooling must be specified before detailed design.

**Subsystem architecture candidates**
- Mobile base: chassis, drive modules, brakes/holding mechanism, wheels/tracks, steering and service access.
- Manipulator: mast/boom/arm, joints, actuator modules, end-effector and mechanical stops.
- Tooling: guarded cutting/gripping mechanism, replaceable wear parts, interlocks and safe tool-change method.
- Perception: RGB/depth camera(s), illumination, optional ranging sensor, calibration targets and protected mounts.
- Control: real-time motion controller, safety-related control architecture, compute module, motor drives and isolated I/O.
- Sensing: joint encoders, limit switches, load/force sensing, IMU, motor temperature/current and emergency-stop circuit.
- Power: battery or other declared power source, BMS, distribution, fusing, isolation, charging and lockout.
- Operator interface: physical controls, status indicators, local stop, maintenance mode and clear operating instructions.

**Candidate material families — not approved selections**
- Main frame: structural steel grades or aluminium structural alloys selected by load, fatigue, corrosion and manufacturability calculations.
- High-load pivots/shafts: alloy steel with specified heat treatment and surface finish.
- Exposed corrosion-prone hardware: suitable stainless or protected steel, selected with galvanic-corrosion review.
- Covers: UV/weather-resistant engineering polymer with verified impact and flammability properties.
- Seals/cables/connectors: outdoor-rated parts matched to chemicals, UV, water, dust and temperature exposure.

**Critical hazards and verification**
- Falling objects, cutting/crushing/shearing, unexpected movement, pinch points, overturning, boom collapse, electrical shock, battery fire, loss of control, sensor obstruction and human/animal entry into the work zone.
- Verify stability at worst-case reach/load/slope; structural and fatigue margins; tool guarding; stopping time/distance; emergency-stop behaviour; safe maintenance isolation; environmental ingress; operator visibility; foreseeable misuse.
- Do not claim harvest safety, reachability, crop-quality accuracy or field reliability until measured in representative physical trials.

**Manufacturing package required:** chassis and arm drawings, weldment specs/WPS where applicable, machining drawings, joint/actuator interface control, harness drawings, guarding drawings, assembly sequence, alignment/calibration procedure, inspection plan and end-of-line functional/safety test.

### 8.2 Sentinel All-Terrain Inspection Robot Dog

**Intended function to define:** inspection and data collection over a declared terrain and operating envelope. It is not a military product and must not be described as a certified autonomous safety system.

**Subsystem architecture candidates**
- Body frame and sealed electronics bay.
- Four leg assemblies with actuator, gearbox, bearings, encoders and mechanical travel limits.
- Foot modules with replaceable traction surfaces and contact sensing as justified.
- Compute and control: edge computer, real-time motion controller, motor drivers and safety supervisor.
- Sensors: IMU, joint encoders, foot/contact or force sensing, cameras and optional LiDAR/depth sensors based on mission requirements.
- Power: battery pack, BMS, contactors, fuses, isolation monitoring as applicable, thermal sensors and protected charging.
- Communications: secure local link, authenticated control, loss-of-link safe state and offline logging.
- Service: sealed connectors, replaceable leg modules, diagnostics and safe lifting/transport provisions.

**Candidate material families — not approved selections**
- Structural links: aluminium alloy or steel selected by fatigue, impact, mass and repair requirements.
- Shafts/gears: appropriate alloy steel, heat treatment and lubrication system.
- Covers: impact-resistant engineering polymer or formed sheet metal with verified environmental performance.
- Feet: replaceable elastomer tread with controlled friction and wear.
- Fasteners: corrosion-resistant grades selected with galvanic compatibility and preload retention.

**Critical hazards and verification**
- Fall, crushing, unexpected leg motion, pinch points, battery thermal runaway, hot surfaces, uncontrolled motion after communication loss, sensor failure, water/dust ingress and human contact.
- Test static/dynamic loads, joint thermal duty, gearbox backlash/wear, foot traction, fall/recovery envelope, emergency stop, safe state after faults, battery abuse protections and environmental exposure.
- Declare terrain, slope, step, payload, speed and temperature limits from test evidence. Simulation alone is not physical validation.

**Manufacturing package required:** link/shaft drawings, actuator specifications, gear/bearing selection, tolerance stack, harness and connector maps, sealing design, calibration procedure, replaceable-module instructions and production test fixture.

### 8.3 AI HOME

**Intended function to define:** local smart-home sensing/assistance with identity-free occupancy/environmental context. No face recognition or face ID.

**Subsystem architecture candidates**
- Main compute/controller board and power conversion.
- Sensor modules selected only after each use case is defined (e.g. temperature, humidity, air quality, light, acoustic or non-identifying presence sensing).
- Radio module(s) only where required; antenna layout and regional radio variants.
- Local storage, secure element/credential storage where appropriate, physical reset and status controls.
- Enclosure, thermal management, mounting and service access.
- Firmware, signed update path, rollback/recovery and local operation mode.
- Any actuator/relay output must have its own load, isolation, fault and safety design.

**Candidate material families — not approved selections**
- Enclosure: PC, PC-ABS or other engineering polymer selected against temperature, impact, flammability, chemical and ageing requirements.
- Internal brackets: metal or polymer based on thermal, EMC and structural needs.
- Gaskets: elastomer selected for compression set, temperature and cleaning-agent compatibility.

**Critical hazards and verification**
- Mains electrical shock/fire where mains is present, overheating, incorrect relay switching, radio interference, privacy leakage, insecure credentials, unsafe updates and loss of connectivity.
- Prefer low-voltage external certified power supply for early prototypes where feasible; this does not remove the need to assess the complete product and its intended market.
- Test electrical safety, temperature rise, EMC/radio, enclosure flammability where applicable, cybersecurity update/recovery, privacy behaviour and fault handling.

**Manufacturing package required:** PCB Gerbers/ODB++, schematics, stack-up, approved component list, enclosure drawings, antenna/radio variant controls, firmware release process, programming/test fixture and final inspection.

### 8.4 AI NOMAD — existing four-wheel luggage assistant

**Intended function to define:** four-wheel luggage with powered assistance within a declared speed, payload, travel environment and user-control envelope. It is not a quadruped robot or personal bodyguard.

**Subsystem architecture candidates**
- Luggage shell and reinforced internal chassis.
- Four-wheel module with motors/gearing where powered, bearings, brakes/holding method and replaceable tread.
- Handle and user-intent sensing; physical enable/stop and manual towing/rolling mode.
- Obstacle/proximity sensing and local motion controller.
- Battery pack, BMS, protected charging, removable/isolation provisions as transport rules require.
- Status interface, service diagnostics and secure software update.
- Mechanical lock, wheel guards and cable protection.

**Candidate material families — not approved selections**
- Shell: PC, PC-ABS or another luggage-grade polymer selected by impact/drop, scratch, chemical and temperature tests.
- Frame: aluminium alloy or steel selected by load, fatigue and joint design.
- Wheel tread: TPU/TPE or suitable rubber compound selected by abrasion, noise, wet grip and rolling resistance.
- Axles/fasteners: suitable steel with corrosion and fatigue review.
- Internal battery enclosure: impact-resistant, electrically insulating and thermally considered material system.

**Critical hazards and verification**
- Runaway, collision, pinch/entrapment, tipping, wheel failure, handle failure, battery impact/fire, charging fault, radio failure and interference with airport/airline transport requirements.
- Test loaded/empty stability, stopping, obstacle response, speed limitation, handle override, manual mode, drop/impact, wheel endurance, battery safety and transport/removal procedure.
- Airline acceptance is not guaranteed by a generic statement; verify current carrier and dangerous-goods requirements for the actual battery configuration and route.

**Manufacturing package required:** shell and frame drawings, wheel module BOM, battery documentation, harness, assembly/repair instructions, drop/impact test plan, end-of-line braking/drive test and packaging/transport instructions.

### 8.5 PUI89 AI Global SUV — petrol-primary mild hybrid

**Intended function to define:** a road vehicle with petrol internal-combustion engine as primary power source and mild-hybrid electric assist. AI scope is advisory unless a separately approved vehicle control and safety case supports additional functions.

**Subsystem architecture candidates**
- Vehicle platform: body-in-white, crash structures, closures, glazing, seats and restraint systems.
- ICE powertrain: engine, fuel, intake/exhaust, aftertreatment, transmission and cooling.
- Mild-hybrid system: motor-generator, power electronics, DC/DC, low/high-voltage battery as architecture dictates, BMS, contactors, protection and thermal control.
- Chassis: suspension, steering, braking, wheels/tyres and stability systems.
- Electrical/electronic architecture: zonal/domain controllers, wiring, diagnostics, gateway and secure update.
- ADAS/AI advisory sensors and HMI, with clear driver responsibility and defined operational limits.
- HVAC, lighting, wipers, occupant protection and service diagnostics.

**Candidate material families — not approved selections**
- Body structure: automotive high-strength steel and other approved structural materials selected through crash, fatigue, joining and corrosion analysis.
- Closures/chassis: steel/aluminium/polymer according to structural, repair and production analysis.
- Interior: automotive polymers, textiles, foams, glazing and adhesives meeting applicable flammability, chemical and durability requirements.
- Battery enclosure and high-voltage components: automotive-qualified material systems with electrical, thermal, crash and chemical validation.

**Critical hazards and verification**
- Crash, occupant restraint, braking, steering, fuel leakage/fire, emissions, high-voltage shock, battery fire, thermal events, EMC, software faults, cybersecurity and driver distraction.
- Vehicle architecture must be designed around the applicable EU vehicle category and current whole-vehicle type-approval framework, including applicable UN regulations and EU implementing rules.
- Do not assume a generic CE mark substitutes for vehicle type approval. Do not claim road legality or type approval without the required approval route and evidence.

**Manufacturing package required:** vehicle-level requirements, platform and body drawings, powertrain integration, electrical architecture, safety case, calibration/diagnostics, homologation evidence, supplier quality controls, production conformity controls and service documentation. This is a major OEM-scale programme; do not imply it can be made road-legal from a concept render alone.

### 8.6 AI Step-Through Scooter — petrol-primary mild hybrid

**Intended function to define:** step-through two-wheel vehicle with petrol engine as primary power and electric assist. Final category, maximum design speed, engine displacement/power, mass and seating configuration determine the approval route.

**Subsystem architecture candidates**
- Frame and step-through structure.
- Petrol engine, fuel system, exhaust/aftertreatment, transmission and cooling.
- Mild-hybrid motor-generator, controller/inverter, battery, BMS, DC/DC and protection.
- Front/rear suspension, steering, brakes, wheels/tyres and stands.
- Lighting, indicators, mirrors, horn, instrument cluster and vehicle controls.
- Wiring, fuses, connectors, diagnostics, secure update and service access.
- Optional AI/advisory sensing only where it does not distract the rider or interfere with mandatory vehicle controls.

**Candidate material families — not approved selections**
- Frame: steel or aluminium alloy selected by fatigue, impact, corrosion, joining and repair analysis.
- Brackets/swingarm: structural steel or aluminium alloy after load and fatigue analysis.
- Brake components: specified automotive/motorcycle-grade materials and supplier-qualified parts.
- Body panels: UV/weather-resistant polymer with impact and flammability review.
- Battery enclosure: impact, vibration, thermal and electrical protection designed for vehicle use.

**Critical hazards and verification**
- Braking, steering, stability, frame fatigue, fuel fire, exhaust heat, electrical faults, battery thermal event, rider visibility, lighting, vibration, water ingress and control confusion.
- Verify vehicle category and applicable EU L-category type-approval requirements before freezing architecture. Do not use CE marking as a substitute for vehicle type approval.
- Conduct controlled durability and safety testing; never use public roads for unapproved prototypes.

**Manufacturing package required:** frame and weldment drawings, powertrain integration, brake and suspension specifications, harness diagrams, battery and fuel safety, calibration, inspection fixtures, type-approval test evidence and production conformity controls.

## 9. EU and destination-market compliance strategy

Compliance is determined by the exact product, intended use, technical characteristics, date of placing on the market and destination country. Create a separate legal applicability matrix for each product and market. Do not copy one product's CE checklist to another.

Initial screening areas (applicability must be confirmed by competent regulatory review):
- Machinery legislation and machinery risk assessment for machinery within scope.
- EMC for equipment within scope.
- Radio Equipment rules for products with radio functions.
- RoHS, REACH and other substance restrictions where applicable.
- WEEE and producer-responsibility obligations where applicable.
- Battery Regulation requirements for batteries/products within scope.
- General Product Safety Regulation where applicable and not displaced by more specific legislation.
- Cybersecurity, data protection and AI requirements based on product function and role.
- Vehicle-specific EU type approval and applicable UN regulations for SUV and scooter.
- Packaging, waste, repairability, ecodesign and product-passport requirements as applicable to the product category and effective dates.

**EU timing control:** Machinery Regulation (EU) 2023/1230 generally applies from 20 January 2027, with transition and scope details requiring legal review. Until then, the applicable machinery framework must be determined for the actual placing-on-market date and product. Battery Regulation (EU) 2023/1542 has staged requirements and dates; build a dated obligations register rather than assuming every provision applies immediately. AI Act and other digital rules also have staged applicability and product-role-specific duties. Recheck current consolidated law and harmonised standards at each design freeze.

**CE process:** CE marking is a legal conformity marking only where relevant EU harmonisation legislation requires it. Identify all applicable acts, use the correct conformity assessment route, apply harmonised standards where appropriate, complete required tests, compile the technical documentation, issue the correct EU Declaration of Conformity where required, and affix CE only when legally justified. A test report, component CE mark, or consultant letter alone does not certify the complete product.

**Vehicle process:** SUV and scooter require product-category-specific vehicle approval analysis. Whole Vehicle Type-Approval is distinct from ordinary CE marking. Identify the approval authority/technical service route before design freeze and verify all applicable vehicle and system requirements.

**Non-EU markets:** maintain separate country/region matrices (e.g. UK, US, Canada, Japan, Australia, Thailand and other intended markets). EU conformity does not automatically grant market access elsewhere.

## 10. Required engineering artefacts per product

Each of the six products must have its own controlled set:
1. Product requirements specification (PRS) and intended-use statement.
2. Regulatory classification and destination-market applicability matrix.
3. System architecture and interface control documents.
4. Hazard analysis/risk assessment and safety requirements.
5. Cybersecurity threat model and software update policy.
6. Mechanical CAD, drawings, tolerances and material specifications.
7. Electrical schematics, PCB files, wiring/harness drawings and power budget.
8. Exact manufacturer-controlled BOM with MPN and revision.
9. Supplier qualification and material/component evidence.
10. Engineering calculations and simulation reports.
11. Verification plan, test procedures, raw results and signed reports.
12. Prototype configuration and change history.
13. DFM/DFA, assembly instructions, tooling and inspection plan.
14. Production control plan, traceability and end-of-line tests.
15. Technical file, declarations/approval documents and user instructions as required.
16. Service, repair, spare parts, software support and end-of-life plan.

## 11. Design gates and release criteria

| Gate | Exit criteria | Current portfolio status |
|---|---|---|
| G0 — Concept boundary | Product identity, intended use, exclusions and owner confirmed | DOCUMENTED at portfolio level |
| G1 — Requirements | Measurable requirements, use environment, limits and acceptance criteria | NOT YET VERIFIED per product |
| G2 — Regulatory classification | Written applicability matrix and approval route | NOT YET VERIFIED |
| G3 — Architecture | Reviewed system architecture, interfaces and safety concept | NOT YET VERIFIED |
| G4 — Component/material selection | Exact MPNs, material grades and supplier evidence | NOT YET VERIFIED |
| G5 — Detailed design | Released CAD, drawings, schematics, calculations and BOM | NOT YET VERIFIED |
| G6 — Prototype verification | Traceable prototype and passed defined engineering tests | NOT YET VERIFIED |
| G7 — Product conformity | Complete applicable conformity/type-approval evidence | NOT YET VERIFIED |
| G8 — Industrialisation | Qualified suppliers, controlled processes and pilot build | NOT YET VERIFIED |
| G9 — Market release | Legal economic operators, complete technical file, labels/instructions and market obligations | NOT YET VERIFIED |

A gate may be marked PASS only when its exit evidence is attached or referenced by stable repository path and revision. A failed or incomplete requirement remains OPEN/HOLD; it is not silently waived.

## 12. Required per-product metrics before selecting hardware

Do not select final motor, battery, compute, sensor, frame or material until these inputs exist:
- Intended duty cycle and operating hours.
- Payload, external forces, acceleration, speed, reach and stability envelope.
- Ambient temperature, humidity, dust, water, UV, chemicals, altitude and vibration.
- Required runtime, recharge time, storage and transport constraints.
- Noise, thermal, EMC and radio environment.
- Human proximity, foreseeable misuse, maintenance and emergency procedures.
- Target service life, repair strategy and production volume assumptions.
- Unit cost target and supplier/second-source strategy (not a purchase commitment).
- Destination countries and intended placing-on-market date.

## 13. Research programme connection — 12 topics

Keep the twelve topics exactly as defined in the canonical registry. Research can provide evidence for perception, estimation, uncertainty, fault detection and simulation methods, but research results do not automatically validate a physical product. Every transfer from research to product engineering requires:
- A defined product requirement and operational design domain.
- Dataset rights/provenance and leakage checks.
- Reproducible experiments and baselines.
- Robustness and uncertainty evidence.
- Software integration and safety impact review.
- Hardware-in-the-loop or physical testing where the claim requires it.

Synthetic ground truth remains simulator/geometry/physics/measurement/deterministic-rule based under the existing PUI89 policy. No manual annotation, manual label correction or AI pseudo-labels are to be represented as ground truth.

## 14. Immediate next work sequence

1. Create six separate product requirement specifications; do not start with arbitrary component shopping.
2. Define measurable operating envelopes and exclusions for each product.
3. Classify each product under EU law and identify the approval route before detailed design.
4. Produce system architecture, hazard analysis and interface maps.
5. Build a requirements-linked candidate BOM with exact MPNs only after ratings are calculated.
6. Qualify material grades and suppliers with manufacturer documentation.
7. Produce CAD, drawings, schematics and calculations.
8. Build controlled prototypes and run verification tests.
9. Engage competent test laboratories/technical services and legal/regulatory specialists for the relevant product categories.
10. Complete industrialisation and market-release gates only after evidence is complete.

## 15. Current honest status

- Six-product portfolio boundary: DOCUMENTED.
- Twelve research-topic boundary: DOCUMENTED in canonical registry.
- IPES/GCPA/360° Engineering operating approach: DOCUMENTED as internal project methods.
- Generic component architecture candidates: PROPOSED in this document.
- Exact real components and orderable MPNs: NOT YET VERIFIED.
- Exact production material grades and supplier certificates: NOT YET VERIFIED.
- Product CAD/drawings and validated calculations: NOT YET VERIFIED.
- Physical prototypes and test reports: NOT YET VERIFIED.
- EU conformity/type approval: NOT YET VERIFIED.
- Factory qualification and production validation: NOT YET VERIFIED.
- Legal company registration/manufacturer status: NOT CLAIMED; PUI89 remains an unregistered independent initiative.

**Release rule:** No product may be described as factory-ready, certified, EU-approved, export-ready, safe for unrestricted use, or commercially available until the corresponding evidence and legal responsibilities are established.

---
**Document control:** Update this file through reviewed Git commits. Keep all engineering deliverables in the relevant GitHub repository. Do not publish this project baseline to a public website unless explicitly requested.
