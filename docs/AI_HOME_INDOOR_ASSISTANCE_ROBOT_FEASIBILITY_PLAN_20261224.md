# PUI89 AI HOME — Indoor Assistance Robot Feasibility Plan

**Version:** 1.0  
**Date:** 24 December 2026  
**Status:** FEASIBILITY PLAN — no physical prototype or safety validation is claimed  
**Product identity authority:** [Canonical Product Register](CANONICAL_PRODUCT_REGISTER.md)  
**Research authority:** H01 and H02 in the [Canonical 12-Topic Registry](q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md)

## 1. Product identity and boundary

PUI89 AI HOME is the compact four-wheel indoor assistance robot in the canonical product register. The current design targets recorded there are approximately 4–6 kg complete-system mass and a maximum target of 10 kg, including battery and installed hardware. These are design targets, not measured prototype specifications.

AI HOME is the first physical feasibility program in the six-product portfolio. This priority does not authorize spending, supplier orders, factory orders, electrical connection, powered mobility or production commitments.

AI HOME is not a generic smart-home hub. Its research scope must preserve:
- H01: Privacy-Preserving Identity-Free Occupancy Estimation.
- H02: Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment.

No face recognition, identity inference, demographic inference, persistent cross-session identity, or unsupported home-safety protection claim is allowed. The robot is an assistance concept; no autonomous operation or certified safety capability is implied.

## 2. Feasibility objective

Determine whether a compact four-wheel indoor assistance robot can be engineered within the declared mass, privacy, safety, reliability and zero-cost research constraints. First prove software and mechanical/electrical feasibility separately; only then consider a non-powered or isolated bench prototype.

## 3. Stage gates

### AH-F0 — Requirements and intended-use definition

Deliver:
- Intended users, indoor environments and excluded environments.
- Assistance tasks and explicit non-goals.
- Operating envelope, speed and payload as TBD until justified.
- Complete-system mass budget with uncertainty.
- Privacy/data-flow map.
- Preliminary hazard log and safe-state definitions.
- Accessibility and human-factors considerations.

Exit: requirements are internally consistent, bounded and reviewed. No hardware purchase.

### AH-F1 — System architecture

Define subsystem interfaces without selecting unverified components:
- Mechanical chassis, four-wheel layout, stability and tip-over envelope.
- Power architecture, isolation boundaries and emergency energy removal.
- Compute and resource budget.
- Sensor interfaces and time synchronization.
- Local inference and data retention policy.
- Communications, authentication and update threat model.
- Manual override and safe-state behavior.

Exit: architecture, interface contracts, mass/power/thermal budgets and hazard analysis reviewed. No powered build.

### AH-F2 — Software-only simulation

Implement a simulator-independent software contract first. Use synthetic state and deterministic fixtures to test:
- Occupancy estimation without identity labels.
- Sensor missingness, delay, drift, stuck-at and contradictory readings.
- H02 output classes: supported hazard, supported no-hazard, insufficient evidence.
- Confidence/uncertainty and abstention behavior.
- Local logging, privacy minimization and data deletion.
- Safe-state requests as advisory outputs only; no motor command or actuation.

Exit: tests pass on synthetic fixtures and results are reproducible from pinned configuration. Simulation is not physical safety evidence.

### AH-F3 — Non-powered mechanical feasibility

Only after F0–F2 review, evaluate CAD envelope, center-of-mass range, wheel placement, stability, enclosure, serviceability, pinch points and manual handling. A non-powered mock-up may be considered only under a separate explicit Founder approval and confirmed zero-cost sourcing. No purchase is authorized here.

Exit: mechanical feasibility report with measured or clearly estimated values, assumptions and unresolved risks.

### AH-F4 — Isolated electrical / bench feasibility

Requires separate Founder approval, qualified review and verified component provenance, datasheets, voltage/current limits, protections and isolation. No direct mains wiring. No battery charging or powered mobility tests under this plan.

Exit: reviewed electrical safety plan and bounded bench test protocol before any energized test.

### AH-F5 — Physical prototype validation

Requires separate approval after F0–F4. Define test fixture, sample size, measurement uncertainty, stop criteria, emergency stop, human supervision, failure logging and applicable standards. Never infer certification from internal tests.

Exit: physical results, limitations and incident/failure records reviewed independently where appropriate.

## 4. Initial subsystem requirements

| Subsystem | Feasibility question | Evidence required |
|---|---|---|
| Chassis and four-wheel mobility | Can the intended form fit mass and stability budgets? | CAD, mass budget, stability analysis |
| Compute | Can local processing meet latency and thermal budgets? | Resource profiling and measured latency |
| Sensors | Can selected modalities support H01/H02 without identity capture? | Datasheets, field-of-view and privacy review |
| Occupancy (H01) | Can occupancy be estimated without identity? | Simulator GT, grouped tests, false-positive/negative analysis |
| Hazard evidence (H02) | Can the system abstain under sensor faults and contradiction? | Fault-injection tests and confusion/error analysis |
| Power | Can the power budget support the declared duty cycle? | Power model, protection architecture, later measurements |
| Cybersecurity | Can unauthorized access and unsafe updates be constrained? | Threat model, access-control and update tests |
| Human factors | Can users understand robot state and override it? | Use scenarios, interface review, supervised usability protocol |

No subsystem is marked implemented or passed by the existence of this plan.

## 5. Safety engineering

Maintain a hazard log covering, at minimum:
- Collision with people, children, pets and obstacles.
- Tip-over, trapped limbs, pinch/shear points and dropped payload.
- Runaway motion, unexpected restart and loss of communication.
- Battery, charging, thermal, short-circuit and electrical hazards.
- Sensor failure, stale data, contradictory evidence and false confidence.
- Privacy exposure, unauthorized access and malicious update.
- Fire/egress obstruction and operation near stairs, wet floors or restricted areas.

For every hazard, record initiating condition, severity, likelihood rationale, detection, mitigation, safe state, residual risk and verification evidence. Do not assign a risk as acceptable without an identified reviewer and documented rationale.

## 6. Privacy and data governance

- Default to local processing and data minimization.
- Do not use face recognition or persistent identity.
- Do not store raw audio/video by default.
- Use synthetic scenes for early development.
- Real data requires per-file rights, provenance, privacy review and SHA-256 approval.
- Separate training, validation and test scenes/subjects/sequences to avoid leakage.
- Do not use AI-generated pseudo-labels as ground truth.

## 7. Resource constraints

Design the first software workflow for CPU execution and modest memory. Use the RTX 3050 4 GB only for bounded optional acceleration. Prefer small deterministic tests and lightweight simulation before photorealistic rendering. Do not make paid cloud/GPU services or purchases a dependency.

## 8. Required deliverables before any prototype claim

1. Approved requirements and intended-use statement.
2. System architecture and interface definitions.
3. Mass, power, compute and thermal budgets.
4. Hazard analysis and safe-state definition.
5. Privacy and cybersecurity threat models.
6. H01/H02 synthetic test specifications and actual test results.
7. Reproducibility record with source revision, config, seeds and environment.
8. Separate review of physical, electrical and human-factors feasibility.

## 9. Current status

All items in this file are plans or requirements until evidence is linked. At creation:
- Physical prototype: NOT VERIFIED.
- Hardware selected: NOT VERIFIED.
- Software implementation for AI HOME: NOT VERIFIED by this plan.
- H01/H02 training or test results: NOT VERIFIED by this plan.
- Safety certification: NOT CLAIMED.
- Spending or purchase authorization: NOT GRANTED.

The first deliverable is a reviewed digital feasibility package, not a purchase or powered robot build.
