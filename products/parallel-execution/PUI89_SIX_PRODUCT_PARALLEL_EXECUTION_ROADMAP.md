# PUI89 Six-Product Parallel Engineering Execution Roadmap

**Status:** PROPOSED execution plan — not evidence of completed design, prototype, testing or manufacturing.  
**Portfolio:** Coconut Harvest AI, PUI89 Sentinel, AI HOME, AI NOMAD, PUI89 AI Global SUV, AI Step-Through Scooter.  
**Operating rule:** advance all six products in parallel through low-cost desk engineering; prioritise AI HOME for the first physical prototype. No debt, no paid API/cloud/GPU, no purchases until funding is available without debt.

## 1. Parallel work model

| Workstream | Immediate next deliverable | Parallel work allowed now | Physical build gate |
|---|---|---|---|
| Coconut Harvest AI | System requirements + operating envelope + concept architecture | Harvest workflow, kinematics, reach/stability calculations, camera/sensor geometry, safety-zone concept | HOLD until load cases, stability, guarding, stop system and site risks are reviewed |
| PUI89 Sentinel | Robot system requirements + terrain/mission envelope | Locomotion architecture, joint/actuator sizing method, power/thermal budgets, recovery and communications architecture | HOLD until fall/entrapment, actuator, battery, emergency stop and recovery risks are controlled |
| AI HOME | Prototype definition pack + CAD/mechanical/electrical/software interface freeze | Compact four-wheel chassis, enclosure, sensor placement, battery/power, compute, thermal and serviceability design | **First physical prototype priority**; HOLD until mass/size, stability, braking, battery, electrical and safe test plan are reviewed |
| AI NOMAD | Existing luggage assistant system requirements + thermal architecture | Four-wheel luggage layout, handle/wheel/payload loads, thermal RC model, cooling, event sensing and energy budget | HOLD until payload, drop/impact, thermal and battery limits are defined |
| PUI89 AI Global SUV | Advisory-only system boundary + vehicle integration requirements | Camera/radar/wheel/IMU interfaces, time synchronisation, driver HMI, degraded mode, cybersecurity and vehicle safety review | HOLD; advisory-only, no autonomous actuation claim; vehicle testing requires qualified environment |
| AI Step-Through Scooter | Mild-hybrid architecture requirements + safety boundary | Petrol-primary drivetrain with electric assist, packaging, battery/electrical safety, braking/steering interfaces, rider HMI and energy analysis | HOLD until powertrain architecture, braking, battery, stability and regulatory pathway are reviewed |

## 2. Shared engineering outputs for every product

Each workstream must produce:
1. Product intent, users, intended use, foreseeable misuse and explicit non-goals.
2. System requirements with stable IDs and TBD values clearly marked.
3. Functional architecture and interface contracts (units, coordinate frames, timestamps, freshness, uncertainty, faults).
4. CAD envelope and assembly breakdown; identify moving, hot, high-voltage, pinch and load-bearing parts.
5. Power, compute, thermal, mass, energy and serviceability budgets.
6. Hazard/threat register linked to design controls.
7. Verification matrix with test method and predeclared acceptance criteria.
8. BOM candidate list with country-of-origin, ownership/control, provenance and license evidence.
9. Cost model separating verified free resources from unpriced/unknown items.
10. Gate review with OPEN / HOLD / NOT VERIFIED status.

## 3. Execution order and parallelism

- **Track A — AI HOME:** first prototype candidate; progress requirements, CAD, interfaces, safe power architecture and verification plan.
- **Track B — Coconut Harvest AI:** parallel digital design and kinematic/stability analysis; no cutting tool build until hazards are controlled.
- **Track C — Sentinel:** parallel simulation/architecture; no locomotion hardware energisation until actuator and recovery hazards are controlled.
- **Track D — AI NOMAD:** parallel mechanical/thermal design; retain existing AI NOMAD identity, do not create “AI NOMAD 2027”.
- **Track E — SUV:** parallel advisory architecture and vehicle integration research; driver remains responsible.
- **Track F — Scooter:** parallel mild-hybrid packaging and safety architecture; petrol remains primary, electric is assist.

## 4. Shared gates

- **P0 Scope:** product definition, user, environment, non-goals and requirements baseline.
- **P1 Architecture:** interfaces, hazards, threat model, power/thermal/mass budget and CAD envelope reviewed.
- **P2 Simulation:** reproducible model, deterministic synthetic GT where applicable, fault injection and leakage audit.
- **P3 Prototype readiness:** safe test procedure, physical stop controls, verified electrical/battery protection, bounded test area and competent supervision.
- **P4 Verification:** predeclared criteria passed with raw evidence, uncertainty and configuration.
- **P5 Validation:** intended use demonstrated in the declared operating environment; independent evidence where risk requires.
- **P6 Manufacturing:** controlled BOM, supplier/origin traceability, inspection and process capability.
- **P7 Lifecycle:** maintenance, secure updates, repair, data sanitisation and end-of-life.

A product may not skip a gate. Evidence is not transferable between products unless the shared component, configuration and applicability are demonstrated.

## 5. Resource policy

- Prefer ChatGPT-assisted design/review, FreeCAD, Blender, BlenderProc, OpenCV and FFmpeg where relevant and compatible with the available local hardware.
- No paid cloud, API, GPU, hosted runner, subscription, debt or hardware purchase is assumed.
- Do not use GitHub Actions/CI or metered compute under this plan.
- A tool is not considered installed or tested unless verified.
- Record NOT RUN when execution cannot be performed without user-side work, hardware, paid resources or unsafe conditions.

## 6. Portfolio decision rule

AI HOME is first for physical prototyping, not the only active product. All six workstreams continue in parallel at the requirements, architecture, CAD and simulation-planning levels. Prioritisation must not silently cancel or rename the other products.

**Current portfolio status:** all six workstreams are planned; product-specific requirements, design freezes, prototype readiness and physical validation remain NOT VERIFIED.
