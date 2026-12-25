# PUI89 Six-Product Parallel Engineering Execution — v0.3.0

**Status:** PROPOSED execution baseline; not evidence of completed engineering, testing, funding, manufacture or validation.  
**Portfolio:** six active products; twelve existing research topics; Shared AI Core is infrastructure, not product #7.  
**Operating rule:** advance all six product workstreams concurrently; AI HOME is first physical-prototype priority only.  
**Resource boundary:** zero-cost, no debt, no paid APIs/cloud/GPU/hosted runners, no GitHub Actions/Codespaces or metered compute, no purchases and no unapproved external uploads.

## 1. Portfolio lock

| Workstream | Product | Existing topics | Execution |
|---|---|---|---|
| P1 | Coconut Harvest AI | C01, C02 | Parallel |
| P2 | PUI89 Sentinel All-Terrain Inspection Robot Dog | S01, S02 | Parallel |
| P3 | AI HOME | H01, H02 | First physical prototype; digital work remains parallel |
| P4 | AI NOMAD (existing luggage assistant) | N01, N02 | Parallel |
| P5 | PUI89 AI Global SUV (advisory only) | V01, V02 | Parallel |
| P6 | AI Step-Through Scooter (petrol-primary mild-hybrid + electric assist) | M01, M02 | Parallel |

No additional product or research topic is created. AI HOME has no face identification. Sentinel excludes narcotics/X-ray. AI NOMAD 2027 does not exist. SUV has no steering/braking/propulsion actuation. Scooter remains petrol-primary with electric assist. Coconut harvesting remains guarded and supervised; AI does not independently authorise cutting.

## 2. Shared engineering workstreams

| ID | Reusable deliverable | Product-specific evidence still required |
|---|---|---|
| SYS | Intended use, users, environment, operating envelope, non-goals and measurable requirements | Six independently reviewed scope sheets |
| ICD | Mechanical, electrical, data, timing, coordinate, fault and safe-state interface contract | Six product-specific interface tables |
| SAFE | Hazard analysis, misuse, safe states, stop/restart/recovery | Six hazard logs and risk owners |
| CYB | Asset/data-flow inventory, threat model, trust boundaries, SBOM/provenance, update/recovery | Six threat models and mitigations |
| PRIV | Data minimisation, retention/deletion, identity/re-identification boundary | Six data-flow/privacy reviews |
| CAD | Parametric layout, datums, assembly tree, service/motion/safety envelopes | Six compiled and reviewed models |
| SIM | Scenario matrix, deterministic GT, fault injection, reproducibility manifest | Topic-specific executed evidence |
| VER | Requirement-linked tests, criteria, raw evidence, hashes and review | Six verification records |
| MFG | DFM/DFA/DFT, process/material options, CTQ, inspection and repairability | Six manufacturing-readiness assessments |
| LCM | Energy, repair, reuse, maintenance and end-of-life | Product-specific lifecycle evidence |

Shared templates are authored once; each product still needs its own analysis, test results and release decision. A shared template never implies a shared PASS.

## 3. Six concurrent product work packages

### P1 — Coconut Harvest AI
**Architecture:** platform choice TBD; mast/bearing, articulated boom, guarded end-effector envelope, stabilisation, perception/localisation and operator controls are separate modules.

- CH-REQ: define tree/site envelope, reach, access, terrain, wind/weather, operator position, exclusion zone and recovery method. Numerical values remain TBD until sourced.
- CH-MECH: compare platform concepts; calculate centre of gravity, overturning, boom deflection, joint loads, fatigue and anchoring for worst-case reach/load/wind/slope.
- CH-TOOL: guarded non-functional interface, retention, dropped-object controls, energy isolation and manual recovery. No cutting geometry or actuation sizing before hazard review.
- CH-SENSE: camera calibration, multi-view geometry, occlusion, localisation confidence and degraded/UNKNOWN behaviour.
- CH-SAFE: independent emergency stop, motion inhibit, interlocks, exclusion zone and supervised recovery.
- CH-VER: simulate reach, occlusion, localisation loss, wind/load perturbation and stabiliser fault; physical claims wait for controlled prototype evidence.

**Blockers:** approved platform, tree envelope, reach/load, stability, anchoring, tool hazard assessment, stop architecture and safe test plan.

### P2 — PUI89 Sentinel
**Architecture:** body/battery/compute bay, four replaceable leg modules, hip/knee/foot interfaces, IMU/contact/terrain sensing, guarded actuators, communications and recovery interface.

- SE-REQ: define terrain, slope, step, obstacle, water/dust, ambient temperature, speed, duty cycle, payload and recovery envelope.
- SE-MECH: kinematic architecture, joint range, link dimensions, foot contact, body clearance, service access and actuator mounting.
- SE-ACT: derive peak/continuous torque-speed, thermal duty, gearing, current and battery requirements from verified mass and gait loads; do not guess actuator selections.
- SE-SAFE: fall, entrapment, pinch, runaway, loss-of-link, battery, thermal, ingress, emergency stop and recovery analysis.
- SE-SIM: terrain randomisation, contact/friction uncertainty, missing/stale IMU/contact data, actuator degradation and safe UNKNOWN.
- SE-VER: simulation first; controlled tethered/low-energy tests only after independent safety review.

**Blockers:** verified mass properties, actuator envelope, contact/friction assumptions, fall/recovery strategy, stop system and safe test procedure.

### P3 — AI HOME
**Approved targets:** width 250–280 mm; length/depth 300–330 mm; height 300–350 mm; complete mass target 4–6 kg including battery/hardware; maximum design ceiling 10 kg; four-wheel indoor mobility. Payload remains TBD.

**Architecture:** four-wheel chassis, replaceable drive modules, battery/BMS compartment, compute bay, identity-free sensors, bumper/stop path, shell/service panels and thermal/airflow path.

- HM-REQ: define surfaces, thresholds, gradients, obstacle classes, speed, runtime, duty cycle, noise, payload and service expectations.
- HM-MECH: wheel geometry, traction, braking, stability, centre of gravity, bumper/clearance, shell retention and service access within approved envelope.
- HM-POWER: energy budget, battery/BMS, fuse/isolation, charging, thermal separation and low-battery safe state; chemistry/capacity TBD.
- HM-SENSE: identity-free occupancy and hazard sensing; define modality purpose, privacy boundary, calibration, blind spots and sensor-health signals.
- HM-SAFE: physical stop/bumper and independent protection; AI is not the sole safety alarm or motion interlock.
- HM-SIM: floor friction, thresholds, wheel slip, obstacle contact, sensor occlusion/dropout, network loss and battery/thermal faults.
- HM-VER: measure mass, traction, braking, stability and runtime on a guarded prototype before payload approval.

**Blockers:** payload, motor/gear ratio, wheel/traction, braking, battery/BMS, stability and independent stop architecture.

### P4 — AI NOMAD (existing luggage assistant)
**Architecture:** luggage shell/frame, four wheel modules, handle/rails, battery and compute drawer, thermal duct, sensor/IMU/load interfaces, service panel and cable channel.

- NM-REQ: define luggage class, payload, handle force, stairs/curbs, rolling surface, travel duration, drop/impact and target-market constraints.
- NM-MECH: frame stiffness, handle fatigue, wheel shock, tipping, shell impact, fastener retention, serviceability and replaceable wheels.
- NM-THERM: thermal RC model, heat sources, cooling path, fanless/fan-assisted options, blocked duct and fan-failure response; hardware limits TBD.
- NM-POWER: battery capacity, BMS, charging, transport constraints and energy per travel day; no battery selection without requirements.
- NM-SENSE: handling-event reconstruction with timestamp, sensor health, impact uncertainty and UNKNOWN; impact exposure is not damage diagnosis.
- NM-SIM/VER: drop/rolling/handle-load and cooling-fault scenarios; physical durability/thermal claims require representative hardware tests.

**Blockers:** luggage class, payload, handle/wheel load cases, battery/transport rules, thermal limits and drop-test criteria.

### P5 — PUI89 AI Global SUV (advisory only)
**Architecture:** vehicle-specific sensor interfaces, camera/radar/wheel-speed/IMU time alignment, compute/ECU enclosure, HMI and harness; no control actuation path.

- SUV-REQ: choose target vehicle class/market and advisory use cases; define driver authority, warning priorities, display constraints and operating conditions.
- SUV-ICD: vehicle-specific electrical/data interfaces, timestamp source, calibration, signal quality, latency/freshness and diagnostics.
- SUV-SAFE: human factors, distraction, false-safe/false-alarm, degraded mode and separation from steering/braking/propulsion.
- SUV-CYB: automotive threat model, secure boot/update, diagnostic access, supplier/software provenance and incident response.
- SUV-SIM: route/weather/lighting/water, sensor misalignment, occlusion, clock skew, dropout, spoof/duplicate/out-of-order data.
- SUV-VER: bench/HIL/closed-course advisory-only evaluation after vehicle-owner and safety approvals; no public-road autonomy claim.

**Blockers:** vehicle platform, interface permission, target-market legal review, HMI, time synchronisation, automotive cybersecurity and isolation from vehicle controls.

### P6 — AI Step-Through Scooter
**Architecture:** step-through frame, steering/front assembly, suspension, wheel/brake systems, petrol-primary powertrain, electric-assist subsystem, protected battery, rider HMI and harness.

- SC-REQ: define target market/vehicle class, rider/load envelope, speed, grade, range, duty cycle, road/weather and homologation path.
- SC-MECH: frame geometry, fatigue/load cases, steering, suspension, ergonomics, centre of gravity, ground clearance and serviceability.
- SC-POWER: petrol-primary energy path; electric-assist torque/energy limits, battery isolation/protection, thermal separation and fault-safe disengagement.
- SC-SAFE: braking, stability, throttle/assist faults, electrical isolation, fuel/heat/fire, rider warning and test containment.
- SC-SENSE: rider-view hazard and yaw/stability anomaly with explicit sensor fault/UNKNOWN; research output is never riding permission or brake control.
- SC-SIM/VER: closed-course scenarios, wet/low-friction assumptions, IMU/wheel faults and assist cutout; physical validation and homologation remain separate gates.

**Blockers:** jurisdiction/class, vehicle platform, frame/load cases, brake architecture, powertrain interfaces, battery safety and test venue/procedure.

## 4. Interface contract — mandatory fields

Every interface must record: ID/revision; source/destination and owner; mechanical/electrical/data type; connector/protocol; units, coordinate frame, datum and sign convention; update rate, timestamp source, synchronisation tolerance, latency and freshness timeout; accuracy/uncertainty, validity, calibration and health diagnostics; missing/stale/biased/drifting/saturated/contradictory/corrupt behaviour; safe state, stop/restart/recovery; cybersecurity trust boundary/authentication/privilege/update path; verification method, criterion, evidence URI/hash and status.

No interface is approved until both endpoints and failure behaviour are reviewed.

## 5. Parallel execution waves

| Wave | Concurrent deliverables for all six | Exit evidence |
|---|---|---|
| A — Scope | Intended use, non-goals, operating envelope, unknowns, target-market questions | Six product scope sheets |
| B — Architecture | Assembly tree, interface inventory, system block diagram, power/data boundaries | Reviewed architecture and ICD draft |
| C — CAD | Datum, envelope, subsystem placement, service/motion/safety envelopes, mass-property input register | Source review plus actual compile/render record |
| D — Safety/security | Product hazard log, safe states, stop/recovery, threat model, privacy/data-flow | Reviewed controls; blockers explicit |
| E — Simulation | Scenario matrix, deterministic GT, fault injection, seeds, reproducibility | Executed tests with raw logs/hashes |
| F — Verification | Test procedures, criteria, performance/resource baselines | Repeated results and regression report |
| G — Prototype readiness | BOM, assembly, fixtures, tools, supervision, stop controls | Safe-build and safe-test review |
| H — Validation | Representative user/environment tests, serviceability, durability | Evidence appropriate to claims and market |

Do not wait for AI HOME to finish a digital work package before progressing another product. Physical prototype priority is separate from parallel digital-engineering throughput.

## 6. Full-speed operating rules

- Reuse shared standards, schemas, checklists and test harnesses; keep product decisions separate.
- Work concurrently on independent requirements, CAD, prior-art review, simulation design and risk analysis.
- Resolve dependencies explicitly; do not parallelise conflicting edits to the same source file.
- Automate only with free/local tools already available and resource-safe.
- Maintain one canonical status board and evidence register.
- Every change has an owner, revision, source hash and acceptance test.
- A blocker stops only the affected work package where safe; it does not justify false completion claims.
- No fabricated measurements, novelty, safety, performance, Q1 acceptance, manufacturing or readiness claims.

## 7. Evidence and release semantics

Evidence progression: PROPOSED → DISCOVERED → SCREENED → APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED.

Result labels: PASS, FAIL, INCONCLUSIVE, NOT TESTED, NOT VERIFIED, HOLD, UNKNOWN.

A document/CAD block can be IMPLEMENTED without being TESTED. A static source check is not a compiler test. A successful compile is not geometry validation. A render is not structural analysis. Simulation is not physical validation. A prototype is not manufacturing readiness.

## 8. Zero-cost tool policy

Permitted candidates subject to local availability and license review: OpenSCAD, Blender, BlenderProc, FFmpeg, OpenCV, ROS 2, Gazebo, Python and locally installed open-source static analysis. Local execution only when installed and resource-safe. Colab Free/Drive Free are optional, not assumed unlimited. No paid cloud/API/GPU, GitHub Actions, Codespaces, hosted runners, Kaggle, metered services, purchases or third-party uploads. Never upload private source, personal data, credentials or restricted assets without explicit rights and approval.

## 9. Immediate implementation sequence

1. Complete six product scope sheets with explicit TBDs and target-market questions.
2. Draft six product-specific interface-control tables from the shared contract.
3. Expand each CAD source with stable datums, parameter classes, separate service/motion/safety envelopes and compile/render checklist.
4. Create product-specific hazard/threat registers linked to the existing twelve topics.
5. Define one deterministic simulation scenario/fault matrix per research topic; use simulator-state ground truth only.
6. Record local compile/render/test evidence only after actual execution; attach raw outputs and SHA-256.
7. Prepare AI HOME for first physical prototype only after safe-build, mass, traction, braking, stability, battery and stop-system gates pass; continue the other five digital workstreams in parallel.

**Evidence boundary:** this document is a coordinated execution baseline. It does not establish that any work package has been executed, tested or validated. All six products remain at concept/requirements planning status wherever objective evidence is absent.
