# PUI89 Natural Rubber — Six-Product Application Matrix

**Scope:** Six PUI89 products only  
**Status:** DOCUMENTED / PROPOSED — NOT IMPLEMENTED IN HARDWARE, TESTED OR VALIDATED  
**Date:** 19 December 2026

## 1. Purpose

This document defines candidate natural-rubber (NR), natural-rubber latex and NR-composite applications across the six PUI89 products. It is a material-engineering workstream, not an AI research topic and not a seventh product. It does not require every AI research topic to use rubber.

Material selection, formulation, dimensions, supplier, origin, durability, safety and performance remain unverified until supported by traceable evidence and appropriate tests.

## 2. Six-product application matrix

| Product | Candidate NR applications | Intended engineering function | Key measurements before any claim |
|---|---|---|---|
| Coconut Harvest AI | Replaceable compliant gripper/contact pads; protective sleeves; isolated camera/boom mounts | Reduce contact shock and protect sensing assemblies without compromising grip or geometry | Contact force/pressure, surrogate deformation, pad compression/recovery, camera vibration, localisation repeatability |
| PUI89 Sentinel | Replaceable foot pads; compliant contact inserts; isolated electronics/sensor mounts | Tune ground contact and reduce structure-borne vibration while preserving terrain feedback | Foot force, slip, contact state, body/foot acceleration, transmissibility, wear and temperature |
| AI HOME | Equipment feet; wheel tread; sensor and enclosure isolation; suitable protective seals | Reduce nuisance vibration/noise and protect indoor equipment | Vibration transfer, wheel noise, sensor pose/timestamp stability, compression set, seal ingress tests |
| AI NOMAD | Firmer outer NR protection layer + softer natural-latex cushioning layer + isolated electronics tray | Cushion luggage impacts while preserving event-sensor fidelity | Input/transmitted acceleration, payload mass/centre of gravity, deformation, event timing, recovery, sensor saturation |
| PUI89 AI Global SUV | Candidate sensor/electronics isolation mounts, seals and selected contact components; tyre materials only as a separate qualified automotive workstream | Control vibration transfer and protect components under vehicle conditions | Frequency-dependent transmissibility, phase delay, temperature ageing, mount drift, environmental compatibility |
| AI Step-Through Scooter | Candidate vibration-isolating mounts, seals and selected tyre/contact components | Protect electronics and manage vibration/contact response under two-wheel operating conditions | IMU transfer, mount integrity, wheel/contact condition, temperature, water-ingress testing, stability telemetry |

All entries are candidate applications only. They are not approved designs, BOM selections, supplier specifications or product capabilities. Do not assume one rubber compound or hardness is suitable for all six products.

## 3. Material families to screen

- Solid natural rubber: candidate for resilient contact pads, feet, sleeves and mounts.
- Natural-rubber latex foam: candidate for soft cushioning where compression behaviour and ageing are suitable.
- Layered NR/latex assemblies: candidate where a firmer protective outer layer and softer inner cushioning are beneficial.
- Filled or compounded NR: consider only when composition, additives, origin, processing and safety evidence are disclosed and acceptable.

No formulation is selected. Natural latex and solid NR are not interchangeable; characterize each candidate independently.

## 4. Common evaluation sequence

### Stage A — zero-cost desk and simulation work
1. Build a parameter register for stiffness, damping, density, thickness, geometry, preload and temperature.
2. Clearly label literature-derived or assumed parameters; do not present assumptions as measured material properties.
3. Use a simple spring-damper or validated physics model to explore sensitivity and counterfactuals.
4. Generate synthetic sensor signals and deterministic ground truth from simulator state only.
5. Keep simulation results separate from physical evidence.

Simulation can test the analysis and AI pipeline. It cannot prove real rubber performance, fire resistance, waterproofing, fatigue life or product safety.

### Stage B — evidence-led material screening
For any future candidate specimen, record source, country of origin, batch, composition/additives, processing, dimensions, conditioning, test method, raw measurements, uncertainty and SHA-256. Review applicable commercial-use and provenance rights for external data. No purchase is authorized by this document.

### Stage C — controlled physical evaluation (only after resources and approval)
Compare a non-rubber reference with candidate NR and, where relevant, NR/latex layers under matched geometry, mass, preload, fixture and conditioning. Measure input and transmitted response, repeat trials, preserve raw data and calibration, and report uncertainty. Do not hand-label waveforms.

### Stage D — AI interface evaluation
Evaluate whether material changes alter sensor signals, event/perception performance, calibration, latency, fault detection or uncertainty. Use task-specific baselines and metrics. AI predictions are never ground truth; use UNKNOWN when evidence is insufficient.

## 5. Safety and design boundaries

- No claim of impact protection, fire resistance, flame retardancy, waterproofing, electrical insulation, durability, automotive qualification or certification without applicable composition- and product-specific testing.
- For vehicle and scooter applications, do not alter tyres, suspension, steering, braking or load-bearing safety components without qualified engineering review.
- For Coconut Harvest AI and Sentinel, begin with simulation and inert/bench fixtures; no live-tree harvesting or unsupervised field testing is authorized.
- For AI HOME, do not introduce resident surveillance or identity inference as a material test requirement.
- For AI NOMAD, damping must not be interpreted as proof that no impact occurred; preserve event detectability and UNKNOWN/abstention behaviour.

## 6. Evidence status

| Deliverable | Status |
|---|---|
| Six-product candidate application matrix | DOCUMENTED |
| Material formulation/specimen selection | NOT YET VERIFIED |
| Material property measurements | NOT YET RUN |
| Material-sensor simulator | NOT YET IMPLEMENTED |
| Physical specimen tests | NOT YET RUN |
| Product integration | NOT YET IMPLEMENTED |
| AI performance impact | NOT YET TESTED |
| Safety, durability and certification | NOT YET VERIFIED |

**Release rule:** Advance a status only when dated protocols, raw data, calibration, hashes, measured results and explicit acceptance criteria are available.
