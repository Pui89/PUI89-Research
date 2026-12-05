# PUI89 Six-Product × Twelve-Research-Topic System Upgrade Master Plan (2027–2028)

**Status:** PROPOSED / founder review required. This plan is not evidence of implementation, a working prototype, completed experiments, product validation, certification or customer acceptance.

## 1. Programme architecture

PUI89 has exactly six active product programmes, supported by the Shared AI Core as common infrastructure—not a seventh product. Each product has two candidate research topics, for 12 topics total. Research outputs inform product requirements but do not automatically become approved product capabilities.

## 2. Twelve reusable engineering systems

1. **Multimodal Perception:** sensor ingestion, synchronization, calibration, quality checks and domain-specific perception.
2. **Evidence-Grounded World Model:** represent observed state, provenance, temporal context and predicted future states.
3. **Uncertainty Intelligence:** calibrated confidence, out-of-distribution awareness, unknown-state handling and abstention.
4. **Predictive Intelligence:** forecast hazards, state transitions, degradation and likely failures.
5. **Adaptive Planning:** plan under changing terrain, environment, payload, energy and mission constraints.
6. **Safety & Verification:** independent constraints, action validation, permission boundaries, safe-hold and human approval.
7. **Fault Detection & Recovery:** detect, isolate, report and safely recover from sensor, software, actuator and system faults.
8. **Energy Intelligence:** estimate and optimize energy use, battery/thermal state and hybrid power flow where relevant.
9. **Human–Machine Interaction:** clear status, explainable alerts, accessibility, confirmation and local user controls.
10. **Cybersecurity & Privacy:** secure boot/update concepts, least privilege, data minimization, local processing and privacy controls.
11. **Diagnostics & Maintainability:** modular service design, health monitoring, traceable parts, logs and repair procedures.
12. **Evidence & Validation:** dataset provenance, annotation QA, reproducible experiments, simulation, physical test records and limitations.

These systems are shared design capabilities. They must be implemented only where appropriate to each product and remain Proposed/Specified until evidence supports a higher maturity label.

## 3. Product-specific system priorities and research topics

### Product 1 — Coconut Harvest AI
**System priorities:** four-stage maturity perception; 3D fruit/bunch localization; height/reachability estimation; crane-arm workspace and collision checking; safe cutting-point and trajectory planning; orchard mapping; human-supervised harvesting; load and energy monitoring.

**Research Topic 1:** Grounded, Uncertainty-Aware VLM for Four-Stage Coconut Maturity Assessment.

**Research Topic 2:** 3D Fruit Localization and Safe Robotic Harvest Planning.

**Constraints:** ground-based crane/robotic arm; no tree climbing. Four classes are Young Green, Mature Green, Yellow and Brown; do not classify by colour alone. 0–30 m is a research/design reach target; 0–20 m is acceptable for staged evaluation. Neither is verified performance.

### Product 2 — PUI89 Sentinel
**System priorities:** disturbance-aware quadruped balance; gait and foothold adaptation; terrain classification; obstacle negotiation; fall recovery; predictive actuator/mechanical fault detection; energy-aware locomotion; supervised mission planning; 3D mapping and inspection evidence.

**Research Topic 3:** Adaptive Quadruped Locomotion and Terrain Interaction.

**Research Topic 4:** Balance Recovery and Predictive Failure-Aware Control.

**Constraints:** retain four-legged quadruped architecture. No morphobot conversion. Narcotics detection, X-ray screening and enforcement are out of scope. Hazardous missions require human supervision.

### Product 3 — AI HOME
**System priorities:** privacy-preserving RGB/depth/thermal fusion; indoor 3D spatial understanding; doorway/lift/corridor navigation; human-safe obstacle handling; smoke/heat/environmental hazard awareness; fall/unusual-event detection as decision support; evidence-linked local alerts; offline operation and privacy threat modelling.

**Research Topic 5:** Privacy-Preserving Multimodal Indoor Safety Perception.

**Research Topic 6:** Uncertainty-Aware Human-Safe Navigation and Event Reasoning.

**Constraints:** initial target is condominium common areas such as lobbies and corridors. No face identification, resident scoring, enforcement, intrusive surveillance or remote camera activation. No medical diagnosis or guaranteed emergency detection claims.

### Product 4 — AI NOMAD
**System priorities:** adaptive wheel–terrain interaction; slip/traction estimation; ramp and threshold negotiation; predictive obstacle avoidance; payload-aware stability; local mapping; human-following at safe distance; battery-aware planning; quiet operation and modular serviceability.

**Research Topic 7:** Learning Adaptive Wheel–Terrain Interaction.

**Research Topic 8:** Predictive Mobility and Payload-Aware World Models.

**Constraints:** compact upright/vertical body, four small integrated wheels, Deep Navy + Electric Cyan. 8–9 kg is a proposed target only until CAD, verified BOM and physical measurement. Not a quadruped, bodyguard or bulky conventional luggage product.

### Product 5 — PUI89 AI Global SUV
**System priorities:** evidence-grounded temporal road/flood world model; calibrated uncertainty and conservative warnings; all-terrain condition awareness; petrol-primary Full HEV energy optimization; battery/thermal health; predictive maintenance; climate/water-ingress durability; modular diagnostics; global serviceability; cabin comfort/privacy and digital-twin-supported verification.

**Research Topic 9:** Evidence-Grounded Multimodal Temporal World Modeling for Predictive Road-Hazard Intelligence.

**Research Topic 10:** ECHO-Safe Evidence-Conditioned Self-Challenging Intelligence.

**Constraints:** five-seat luxury SUV; petrol-primary Full HEV, not PHEV; RWD-first with AWD under study. AI is advisory-only and must not directly command steering, throttle or braking. Engine, mass, payload, GVWR, wading and climate figures remain targets unless formally specified and tested.

### Product 6 — PUI89 AI Step-Through Scooter
**System priorities:** road/wet-surface perception; flood hazard and water-depth estimation with uncertainty; conservative rider warnings; predictive hazard assessment; engine/electric-assist energy coordination; battery/motor thermal monitoring; water-ingress protection; corrosion resistance; durable serviceable design and low-maintenance diagnostics.

**Research Topic 11:** Uncertainty-Aware Multimodal Flood-Hazard Perception and Water-Depth Estimation for Risk Assessment and Adaptive Rider Assistance.

**Research Topic 12:** Action-Conditioned Hybrid World Models for Predictive Mobility in Two-Wheelers.

**Constraints:** petrol-primary Mild Hybrid with electric assist, not battery-electric-only. 20 cm water depth is a design/validation target only, not a safe crossing recommendation or verified capability. AI is advisory-only and must not command steering, throttle or braking.

## 4. Shared AI Core interfaces and execution boundaries

Preserve explicit contracts for **Observation**, **WorldState**, **ActionProposal** and **FailureReport**. Add provenance, timestamps, sensor-health and uncertainty metadata where appropriate. Product adapters retain domain-specific logic. The Core may evaluate and reject an action proposal; it does not grant actuator authority. Physical actuation requires separate product-specific engineered safety systems and verification. Vehicle AI remains advisory-only.

## 5. Minimum evaluation framework

Each research topic must specify:
- Research question and literature gap, with no assumed novelty.
- Rights-cleared, provenance-tracked, non-China-origin/control data and resources.
- Dataset split policy, leakage controls and annotation quality review.
- Baselines and ablation studies.
- Product-relevant metrics, uncertainty calibration and failure analysis.
- Reproducible code/configuration/environment records.
- Statistical plan, limitations and independent review.
- Simulation-to-physical transfer plan where hardware exists.

Candidate metric families include precision/recall, F1, calibration error, abstention coverage/risk, localization error, prediction horizon/lead time, false-warning rate, collision/near-miss rate, energy per task, recovery success, durability and service diagnostic accuracy. Define numeric acceptance thresholds only after requirements, risk analysis and test protocols are agreed.

## 6. Stage gates and evidence maturity

- **G0 — PROPOSED:** concept, research question and scope recorded.
- **G1 — SPECIFIED:** requirements, interfaces, risks, datasets, metrics and test protocol documented.
- **G2 — IMPLEMENTED:** code/model/system artifact exists and is traceable.
- **G3 — TESTED:** reproducible tests executed with actual results and failures recorded.
- **G4 — VALIDATED:** relevant product-specific evidence supports intended use under defined conditions.

A document, plan, PR or simulation does not by itself establish implementation or physical validation. Keep DOCUMENTED / IMPLEMENTED / TESTED / NOT YET VERIFIED labels accurate.

## 7. Mandatory resource and governance gates

- Free resources only unless the founder explicitly approves otherwise; no paid API, subscription, cloud GPU, purchase or deployment.
- Exclude China-origin or China-controlled models, tools, datasets, cloud, hardware and suppliers.
- Verify exact commercial-use rights for code, weights, datasets, images, videos and dependencies; non-commercial, research-only, personal-use or unclear terms mean HOLD.
- Preserve privacy, consent, security, safety and data minimization.
- Avoid unnecessary GitHub Actions runs.
- Work on feature branches and Draft PRs only. No default-branch edits, merge or deployment without explicit approval.

## 8. Programme-level definition of progress

Progress is measured by verified requirements, rights-cleared data, reproducible baselines, tested interfaces, documented failures, simulation evidence, physical evidence when hardware exists, maintainability and user/customer evidence—not by the number of models, commits or marketing claims.


**Canonical title register:** [PUI89 Twelve-Paper Research Title Register](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/research/PUI89_TWELVE_PAPER_TITLE_REGISTER.md). Preserve recovered wording and do not invent the missing AI NOMAD Paper 2 title.
