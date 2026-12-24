# PUI89 Variable-Dimensional Engineering (VDE) Standard — v2

**Date:** 24 December 2026  
**Scope:** All six active PUI89 products and all twelve canonical research topics.  
**Status:** DOCUMENTED / GOVERNANCE STANDARD. It does not claim CAD, simulation, training, physical testing, certification or manufacturing completion.

## 1. Decision: no fixed maximum D

PUI89 replaces the idea that every product or research topic must stop at 12D with **Variable-Dimensional Engineering (VDE)**.

- There is no universal industry maximum number of “D” categories. In this standard, D means an engineering domain/viewpoint, not a mathematical spatial dimension.
- The current PUI89 baseline contains **19 engineering domains (D01–D19)**.
- Add D20 or later only when a distinct engineering concern, measurable requirement and evidence artifact justify it.
- Do not create artificial dimensions merely to increase the count.
- Every product/topic uses a tailored subset. Mark each dimension **PRIMARY**, **SUPPORTING**, **CONDITIONAL**, or **NOT APPLICABLE** with a reason.
- A topic does not need all 19 dimensions, and a high D-count is not a quality score.
- The prior 12D standard remains a compatible subset; this v2 standard extends it without changing product IDs, topic IDs or canonical research scope.

## 2. Extensible engineering-domain registry

| ID | Engineering domain | Coverage examples | Minimum evidence / artifact |
|---|---|---|---|
| D01 | Geometry & Parameters | Dimensions, coordinates, tolerances, design variables | Parameter register, units, coordinate frames, constraints |
| D02 | Technical Definition & Interfaces | 2D drawings, GD&T, interfaces, schematics | Controlled drawings, interface control document, revision |
| D03 | 3D Spatial Design | CAD parts, assemblies, packaging, clearance | Editable CAD, assembly tree, mass properties, clash review |
| D04 | Time, Motion & Sequence | Motion, trajectories, events, cycle timing | Time-indexed states, sequence and timing report |
| D05 | Mechanics & Multibody Dynamics | Loads, contact, vibration, impact, stability, fatigue | Physics model, boundary conditions, load cases, solver diagnostics |
| D06 | Materials, Thermal & Fluids | Material properties, heat, cooling, airflow, water | Property provenance, thermal/CFD assumptions, sensitivity |
| D07 | Electrical, Electronics & Power | PCB, power, sensors, actuators, communications | Schematics, power budget, wiring and signal map |
| D08 | AI, Robotics & Control | Perception, estimation, planning, control, edge inference | Task/model specification, baselines, uncertainty, compute profile |
| D09 | Environment & Operating Conditions | Weather, terrain, dust, water, light, noise | Environmental envelope and controlled scenario matrix |
| D10 | Manufacturing, Assembly & Quality | BOM, DFM/DFA, tolerances, process, inspection | Versioned BOM, drawings, process flow, inspection plan |
| D11 | Safety, Security & Hazard Management | Hazards, fail-safe behaviour, threat model, cybersecurity | Hazard log, threat model, safety requirements, fault tests |
| D12 | Lifecycle & Digital Thread | Commissioning, service, repair, update, decommissioning | Lifecycle plan, service data model, maintenance and EOL plan |
| D13 | Data Governance & Provenance | Dataset rights, lineage, privacy, retention, data contracts | Provenance ledger, rights review, schema, retention/deletion policy |
| D14 | Human Factors, UX & Accessibility | Human-machine interaction, ergonomics, warnings, accessibility | Use scenarios, UX requirements, usability and human-risk evidence |
| D15 | Reliability, Resilience & Maintainability | Availability, degradation, fault containment, repairability | FMEA/FMECA where applicable, reliability model, recovery/repair evidence |
| D16 | Operations, Observability & Diagnostics | Logs, metrics, traces, monitoring, incident handling | Diagnostic coverage, log schema, alert/runbook and observability tests |
| D17 | Supply Chain & Sustainability | Component sourcing, origin, repair, material impact, circularity | Approved-source register, supplier risk, material and end-of-life record |
| D18 | Regulatory, Standards & Compliance | Applicable laws, technical standards, certification pathway | Applicability register, standards matrix, compliance evidence plan |
| D19 | Economics, Cost & Product Value | Unit cost, energy, service cost, value and trade-offs | Cost model, assumptions, sensitivity and value/benefit case |

**Extension mechanism:** D20+ entries require a unique ID, definition, boundary against existing domains, reason for separation, measurable acceptance criteria, evidence artifact, owner and versioned registry change. Similar or overlapping concerns should remain subdomains of an existing D rather than creating a new D.

## 3. Scope and traceability

Every engineering work item must identify:
- one or more of the six canonical products;
- zero or one canonical research topic for topic-specific work (no new topic IDs);
- applicable D IDs and applicability status;
- requirement ID, acceptance criterion and interface dependencies;
- tool, version, license, configuration, units and coordinate/time conventions;
- input/output schema, provenance, rights and privacy;
- run ID, seed, logs, hashes, resource use and test environment;
- expected vs observed result, uncertainty, failure modes and evidence state.

The canonical 12-topic registry remains the sole authority for topic identity, title, scientific scope, automatic GT and exclusions. This VDE standard must never silently redefine any topic.

## 4. Product-level and topic-level coverage are different

- **Six product tracks** cover whole-product requirements, architecture, integration, safety, manufacturing and lifecycle across all relevant D domains.
- **Twelve topic tracks** cover the narrower scientific question and only the domains needed to answer it.
- A topic-level simulation or benchmark does not validate the complete product.
- A product-level CAD assembly does not prove a research claim.
- Shared tools, schemas and infrastructure can be reused, but GT, data splits, baselines, metrics, novelty claims and paper evidence remain topic-specific.

## 5. Research integrity and evidence rules

- Synthetic-first, local/CPU-first and zero-cost by default.
- No human annotation, expert-created labels, manual label correction, pseudo-labels, clustering-derived labels or AI predictions as GT.
- Automatic GT only from simulator state, known geometry/transforms, physics, independently defined measurements, calibration and deterministic rules.
- Keep simulator oracle state out of model inputs; store it in a separate GT/audit channel.
- Use UNKNOWN / abstain for unobservable, insufficient, contradictory or out-of-envelope evidence.
- Separate synthetic GT from independently measured physical GT.
- No novelty, performance, safety, certification, Q1-readiness or manufacturing-readiness claim without the corresponding evidence.
- N02 remains PROPOSED / DOCUMENTED and NOVELTY HOLD until a claim-level prior-art review supports a defensible distinction.

## 6. Parallel delivery model

Use 18 independently tracked workstreams: six product engineering tracks and twelve research tracks. Execute independent work concurrently where resources and interface dependencies permit. The repository issue board is a work queue, not proof that work has executed or that multiple autonomous agents are running.

Sequence:
1. Parallelize requirements, architecture, tool/license admission and evidence planning.
2. Stabilize shared interface contracts: units, coordinate frames, timestamps, schemas, component IDs and versioning.
3. Build deterministic CPU-first vertical slices for each topic.
4. Run generator, semantic, leakage, integrity and regression gates.
5. Run topic-specific classical/deterministic baselines and robustness/OOD tests.
6. Integrate product-level CAD, electronics, dynamics and environment models where justified.
7. Complete safety, human factors, reliability, manufacturing, compliance, lifecycle and cost reviews.
8. Conduct physical validation only under safe, instrumented, approved protocols.
9. Prepare separate scientific paper packages and product factory-handoff packages.

Do not oversubscribe CPU by multiplying workers at both portfolio and topic levels. Respect the available laptop's memory/VRAM/disk constraints. Do not rely on GitHub Actions, Codespaces, paid APIs, paid cloud, hosted GPUs, subscriptions or purchases.

## 7. Toolchain policy

Candidate free/open-source sources include Blender, BlenderProc, FreeCAD, KiCad, OpenFOAM, Project Chrono, Gazebo, ROS 2, MuJoCo, Open3D, OpenCV, FFmpeg and Kubric. Candidate status is not approval: verify exact version, license, dependencies, origin/control, maintenance, commercial-use terms and compatibility. Prefer official sources and offline operation. A tool license does not grant rights to third-party assets, models, datasets or CAD libraries.

## 8. Evidence states and release gates

Evidence states: PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED. No state advances without evidence.

- G0 Scope/interface: canonical identity, requirements, acceptance criteria and D applicability.
- G1 Novelty: claim-level literature/patent review. Current topic status remains HOLD unless separately cleared.
- G2 Research design: GT authority, leakage controls, group splits, baselines, metrics and resource plan.
- G3 Rights: source, exact license, commercial AI/ML rights, privacy and provenance.
- G4 Implementation: reproducible code/config and versioned outputs.
- G5 Testing: actual logs tied to a revision; unit, integration, regression, robustness and fault tests.
- G6 Validation: independent and physical evidence appropriate to the claim.
- G7 Product release: approved drawings, BOM, process/inspection, hazard/security file, service/lifecycle and explicit human release approval.

## 9. Current status

| Deliverable | Status |
|---|---|
| VDE extensible D01–D19 registry | DOCUMENTED |
| 6 product / 12 topic scope | DOCUMENTED |
| Topic-level D applicability | DOCUMENTED in companion matrix |
| Parallel work queue | TO BE TRACKED in GitHub issues |
| Source code and generator execution | NOT VERIFIED in this change |
| CAD/simulation execution | NOT VERIFIED |
| Training/benchmark results | NOT VERIFIED |
| Physical validation/certification | NOT VERIFIED |
| Factory readiness | NOT VERIFIED |

**This standard extends the earlier 12D framework; it does not claim that all 19 domains have been implemented for any product or topic.**
