# PUI89 Six-Product Engineering Governance v1.0

**Date:** 28 November 2026  
**Status:** Proposed governance baseline — owner review required  
**Scope:** Six active products and shared engineering infrastructure  
**Authority:** Planning and requirements governance only. This is not product approval, safety certification, legal compliance, manufacturer acceptance or proof of completed validation.

## 1. Purpose

PUI89 will use one common engineering, safety, evidence, model-governance and research process across six distinct products. The aim is internationally credible development: clear requirements, transparent limitations, reproducible verification, traceable supply chains, responsible AI and product-specific compliance planning.

**Core rule: no claim without evidence; no consequential implementation without review; no physical operation without an approved product-specific safety plan.**

The human owner remains the decision-maker and approval authority. AI may assist with research, analysis, coding, testing and documentation, but cannot approve procurement, installation, physical operation, safety, deployment or product release.

## 2. Canonical six-product portfolio

| ID | Product | Canonical scope | First evidence priority |
|---|---|---|---|
| P01 | Coconut Harvest AI | Orchard perception and human-reviewed coconut maturity / harvesting decision support. Four classes: young green, mature green, yellow and brown. | Rights-cleared real-orchard data, annotation quality, leakage-resistant evaluation and supervised workflow. No autonomous cutting or validated harvesting range is assumed. |
| P02 | PUI89 Sentinel — All-Terrain Inspection Robot Dog | Human-supervised quadruped for authorised industrial, infrastructure, logistics and selected outdoor inspection. | Stability, terrain perception, localisation, sensor coverage, emergency stop and traceable inspection evidence. Narcotics, X-ray and forensic screening are excluded. |
| P03 | PUI89 AI HOME — Indoor Assistance Robot | Compact four-wheel indoor assistance and home-awareness concept. | Human/pet interaction, indoor navigation, entrapment/collision hazards, privacy, local controls and safe recovery. It does not replace certified household alarms or protective devices. |
| P04 | PUI89 AI NOMAD — Compact Four-Wheel Mobile Assistant | Upright premium suitcase-style assistant with four integrated wheels and a retractable telescopic handle; Deep Navy with restrained Electric Cyan details. Understated appearance must not conceal safety status or required disclosures. | Handling, payload stability, wheel/drive architecture, slip, stopping, handle strength, battery safety, sensor visibility and supervised operating envelope. No autonomous following or unsupervised public operation is assumed. |
| P05 | PUI89 AI Global SUV | Medium-size five-door SUV concept with driver-facing advisory AI. RWD-first with AWD capability, Full HEV and 700 mm target wading depth are research preferences only, not validated specifications. | Driver authority, vehicle safety architecture, operating design domain, automotive compliance, sensor faults, cybersecurity and advisory-only integration. |
| P06 | PUI89 AI Step-Through Scooter | Rider-first two-wheel step-through scooter concept with rider-facing advisory AI. | Vehicle dynamics, braking, stability, battery safety, rider distraction, homologation and advisory-only integration. |

PUI89 Shared AI Core, Security Core and PUI89-Research are shared infrastructure/programme resources, not additional products. Extreme Flood Rescue AI is historical/retired from the active six-product portfolio. Flood awareness may be researched as a bounded capability within a relevant active product. Sentinel's retired narcotics/X-ray screening scope must not be reintroduced.

## 3. Ten mandatory PUI89 rules

1. **Safety before capability:** safety, human authority and lawful operation take precedence over feature count, autonomy, speed, appearance or cost.
2. **Evidence before claims:** concept art, README text, simulation or generated content is not proof of physical performance, safety, certification or market readiness.
3. **Requirements before technology:** define user, mission, operating environment, operating limits, hazards and measurable acceptance criteria before selecting hardware or AI.
4. **Free/open-first:** prefer no-cost, locally operable and auditable tools; verify licence, provenance, maintenance and security before adoption.
5. **Separate rights reviews:** review source code, model weights, datasets and dependencies individually, including commercial-use and redistribution terms.
6. **Supply-chain provenance:** record manufacturer, exact part number, manufacturing origin and documentary evidence. Avoid Chinese-origin or unclear-provenance tools/resources under PUI89 policy; never infer origin from brand or reseller location.
7. **Human approval:** consequential changes, external sharing, downloads, installations, procurement, physical tests, deployment, merge and release require explicit approval at the relevant gate.
8. **Independent safety:** safety-critical stops and interlocks must not depend solely on an AI model, cloud service, phone or network.
9. **Reproducibility:** retain versioned protocols, configuration, raw results, failures, data lineage and limitations; disclose what cannot legally or safely be shared.
10. **Honest global claims:** use “designed for international markets” as an aspiration. Never claim worldwide availability, certification, compliance, manufacturing readiness or Q1 acceptance without evidence.

## 4. Shared engineering lifecycle

Every product follows:

**Need → Requirement → Operating envelope → Hazard/privacy/cybersecurity analysis → Architecture → Design → Implementation → Verification → Validation → Independent review → Release decision → Change history.**

Each requirement must have a stable ID and revision, product/subsystem, user need, measurable acceptance criteria, operating conditions, hazard/privacy/security links, verification method, evidence reference, status, owner, reviewer and unresolved limitations. Avoid vague words such as “fast”, “safe”, “accurate”, “quiet” or “reliable” unless defined by a measurable test.

## 5. Safety architecture and risk methods

Use a layered architecture appropriate to each product:
- human control, clear status and emergency/protective stop;
- independent safety supervision, watchdogs, limits and fault-state management;
- deterministic control and conventional feedback where applicable;
- perception and AI as bounded estimation or proposal subsystems;
- physical protection such as guards, brakes, fuses, battery management, thermal protection and safe enclosures.

AI must not own safety permission or bypass independent protection. A safe response is product- and hazard-specific; immediate power removal or a generic stop is not universally safe.

Consider ISO 12100-style risk assessment, STPA, FMEA, fault-tree analysis, misuse analysis and safety-case argumentation. A completed form is not proof that risk has been reduced.

### Product-specific hazards to assess

| Product | Initial hazard themes |
|---|---|
| Coconut Harvest AI | Falling fruit/tools, work at height, moving machinery, cutting mechanisms, people/animals in work zone, incorrect maturity advice, power and weather exposure. |
| Sentinel | Fall/rollover, leg/pinch/crush points, traction loss, edges/stairs, water/dust/heat, moving vehicles, sensor occlusion, localisation/communication loss and unsafe hazardous-area deployment. |
| AI HOME | Collision, trapping/entanglement, child/pet interaction, stairs/edges, electrical/fire risks, mistaken alerts, privacy and power/network loss. |
| AI NOMAD | Tip-over under changing payload, wheel slip/jam, pedestrian collision, handle failure/pinch, slope movement, battery/charging faults, sensor blind spots and public-space/accessibility constraints. |
| AI Global SUV | Driver over-reliance/distraction, incorrect road/flood warnings, sensor degradation, cybersecurity, electrical/thermal hazards and unintended vehicle control. |
| Step-Through Scooter | Loss of balance, braking/traction failure, rider distraction, warning delay, battery/thermal faults, vibration/water ingress and unintended vehicle control. |

## 6. Verification, validation and maturity

Use capability-level maturity labels:
- **Proposed:** idea or hypothesis only.
- **Specified:** requirements and acceptance criteria reviewed.
- **Implemented:** design or code exists; validation is not implied.
- **Software-tested:** named tests ran with recorded results.
- **Simulated:** results exist for a named simulator/version and assumptions.
- **Bench-tested:** identified hardware measured in a controlled setup.
- **Integrated-tested:** identified subsystems/interfaces tested together.
- **Field-tested:** supervised test in a defined real environment.
- **Validated:** intended user need and acceptance criteria supported by reviewed evidence in the intended context.
- **Released:** authorised release gate passed for a defined configuration and region.
- **Certified:** applicable independent certification/formal approval is documented.

A test not run is Not Tested, not Pass. Synthetic, simulated, estimated and measured evidence must remain distinct. Retain failed and inconclusive results.

Every test record should include requirement IDs, product/version, hardware/software/model revisions, configuration, data rights, date, environment, operator, instrumentation, method, expected/observed results, sample count, status, logs, failures, uncertainty, limitations, reviewer and retest linkage.

## 7. Manufacturer-facing package

Progressively prepare:
1. Product Requirements Specification and intended-use statement.
2. System architecture and interface-control documents.
3. Product-specific hazard analysis and residual-risk register.
4. Mechanical drawings/CAD, materials, tolerances and assembly sequence.
5. Electrical schematics, wiring, protection, power and thermal budgets.
6. Software architecture, source, dependency/licence manifest and test reports.
7. Verified BOM with manufacturer, exact part number, origin evidence, supplier, quote date, availability, lead time, MOQ, landed-cost assumptions and alternates.
8. DFM/DFA review, inspection plan, quality criteria and traceability.
9. Verification/validation plan, acceptance criteria and reproducible reports.
10. Service, diagnostics, repair, spare-parts, update, cybersecurity and end-of-life plan.
11. Destination-market compliance matrix and required independent test/certification plan.

Do not publish definitive BOM, cost, origin, production capacity or delivery commitments without dated evidence. Separate complete boards/modules from embedded chips to avoid double-counting.

## 8. International standards and compliance

Maintain a Standards & Regulatory Applicability Register for each product and destination market. Record standard/regulation, edition/date, issuing body, product classification, applicability rationale, requirements reviewed, access status, required tests, qualified reviewer, evidence, gaps and closure state.

Candidate reference families (applicability must be assessed; this is not a declaration of compliance):
- ISO 12100 for machinery risk assessment and risk reduction;
- ISO 13482 and relevant test guidance for personal-care/service robots;
- ISO 13849-1 or product-appropriate alternatives for safety-related control systems;
- IEC 62133-2 where applicable to portable lithium batteries;
- relevant ISO 26262 / ISO 21448 work products and vehicle regulations for automotive systems;
- market-specific rules for two-wheel vehicle classification, braking, lighting, battery and type approval;
- EMC, radio, electrical safety, privacy, accessibility, transport and environmental requirements as applicable.

Standards may be copyrighted or paid. Public abstracts are not normative text. Use qualified specialists and accredited laboratories when required. Mentioning a standard does not establish conformity or certification.

## 9. Free tools, models and data governance

Candidate tool categories include Python/C++/Git; OpenCV/PyTorch; ROS 2/Gazebo/Nav2/RViz; FreeCAD/OpenSCAD/KiCad; pytest/Hypothesis; local Markdown/JSON/CSV experiment records; MLflow or DVC with local storage; OR-Tools and SimPy where justified.

No tool is approved solely by being listed. Check OS compatibility, maintenance, dependencies, security, licence, origin, offline capability and resource requirements. No download, installation, new account or purchase without approval.

Every model/data candidate requires review of developer/origin evidence, immutable revision, code licence, weights licence, dataset rights/privacy/consent, dependency licences, commercial and redistribution terms, hardware fit, benchmark, limitations and human reviewer. “Free” or “open weights” does not automatically grant commercial rights. PUI89 research excludes YOLO11 and avoids Chinese-origin or unclear-provenance resources.

Suggested model states: DISCOVERED, PROVENANCE_REVIEW, LICENCE_REVIEW, RESEARCH_ONLY, LICENCE_REVIEWED, BENCHMARKED, PRODUCT_CANDIDATE, REJECTED or SUSPENDED. Status applies only to the reviewed scope and revision.

## 10. Research and Q1 pathway

For each paper: define a falsifiable question and unit of analysis; reproduce a literature search; verify novelty rather than assume it; establish data rights/ethics/privacy; freeze protocol, hypotheses, primary outcomes, baselines, splits and statistical plan before final test-set access; use group-aware splits; run baselines and ablations; assess uncertainty, calibration, robustness, domain shift and failure cases; report sample counts, confidence intervals/effect sizes and negative results; retain reproducibility materials where permitted; obtain independent technical/statistical review; verify journal scope and quartile in an authoritative database at submission time.

Use PRISMA 2020 when conducting an appropriate systematic review. Q1 is a target, not a guarantee. Quartiles change by year/category and acceptance depends on peer review.

## 11. Change control and execution strategy

Use feature branches and reviewable pull requests. Link material changes to affected requirements, products, hazards, tests and documents. Changes to model, sensor, battery, motor, structure, supplier or operating envelope trigger impact assessment and appropriate retesting. No automatic merge, deployment, purchase, installation or physical actuation is authorised by this document.

Do not build all six physical products simultaneously. Establish portfolio consistency and requirements first; then select one bounded, low-risk proof milestone based on rights-cleared data, resources, testability and expected learning. Keep the remaining products progressing through requirements, risk analysis and desk research.

## 12. Governance status

This is a proposed governance baseline. It does not certify PUI89, approve physical testing, prove product safety, establish manufacturer acceptance or guarantee publication. Owner review and product-specific evidence remain required.
