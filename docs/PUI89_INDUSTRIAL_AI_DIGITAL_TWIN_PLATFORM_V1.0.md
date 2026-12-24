# PUI89 Industrial AI & Digital Twin Platform — Architecture Standard v1.0

**Status:** DOCUMENTED / ARCHITECTURE PROPOSED. No factory connection, live SCADA control, hardware integration, certification or physical validation is claimed.

## 1. Purpose and portfolio boundary

Define one reusable, vendor-neutral Industrial AI and Digital Twin architecture for the existing six PUI89 products and their canonical twelve research topics. This is shared infrastructure, not a seventh product and not a thirteenth research topic. It does not change the Canonical Product Register or Canonical 12-Topic Registry.

The architecture adopts the engineering lifecycle: Research → Design → Simulation → Prototype → Testing → Manufacturing → Maintenance → End of Life. Safety-by-Design and Cybersecurity-by-Design apply throughout.

## 2. Reference architecture

1. **Physical asset and sensing layer:** motors, actuators, batteries, thermal systems, cameras, inertial sensors, encoders, environmental sensors and machine condition signals, as applicable to each product.
2. **Connectivity and edge gateway:** protocol adapters for OPC UA, MQTT and Modbus where supported by the actual device; timestamping, unit normalization, device identity, buffering and store-and-forward. No protocol compatibility is assumed until tested against the selected equipment.
3. **Historian and data governance:** append-only event records where practical, time-series storage, asset registry, calibration metadata, provenance, access control, retention policy and SHA-256 integrity manifests for experiment exports.
4. **SCADA/HMI and operations:** read-only monitoring by default; alarms, trends, equipment state, operator acknowledgement, role-based access and audit trail. Control writes remain disabled in simulation and require a separate approved safety case for any physical deployment.
5. **Digital Twin:** versioned geometry and asset hierarchy, operating modes, kinematic/thermal/electrical/physical state variables, simulation clock, sensor-to-twin alignment, uncertainty and explicit model-to-reality discrepancy.
6. **AI intelligence:** anomaly detection, condition monitoring, forecasting, energy/performance analytics, uncertainty estimation and decision support. AI outputs are advisory unless a product-specific safety case explicitly authorizes a bounded function.
7. **Reporting and human interface:** bilingual Thai/English dashboards, event timeline, PDF/CSV/XLSX export where implemented, operator explanations and traceable links to source measurements.

## 3. Mandatory data contract

Machine-readable starter assets:
- [Telemetry event JSON Schema](../schemas/industrial-telemetry-event.schema.json)
- [Asset and signal register CSV template](../templates/industrial_asset_signal_register.csv)

Every telemetry/event record should include:
- asset_id and component_id;
- signal_id, value, unit and data_type;
- event_time_utc and ingestion_time_utc;
- source_device_id and acquisition_method;
- calibration_id or an explicit UNCALIBRATED state;
- quality/status flag: VALID, DEGRADED, MISSING, STALE or UNKNOWN;
- provenance/reference and schema_version;
- integrity hash for immutable experiment/export artifacts.

Never silently replace missing or invalid readings. Preserve UNKNOWN and record clock drift, sensor dropout, saturation and out-of-range values.

## 4. Digital Twin fidelity levels

- **DT-0 — Concept:** static asset hierarchy and 3D visualization; no live-data claim.
- **DT-1 — Simulated:** deterministic or physics-based simulated states with generated telemetry and known ground truth.
- **DT-2 — Shadow:** read-only connection to physical telemetry; twin estimates are compared with measurements; no control writes.
- **DT-3 — Validated operational twin:** documented calibration, uncertainty, fault coverage and independent physical validation for a defined operating envelope.
- **DT-4 — Bounded closed-loop capability:** only after hazard analysis, independent safety controller, fail-safe behavior, cybersecurity assessment, human override and formal release approval. This level is not authorized by this architecture document.

A 3D rendering alone is DT-0, not a validated Digital Twin.

## 5. Safety, cybersecurity and control boundaries

- PLC and independent safety controller retain authority over emergency stops, interlocks, overspeed/overtemperature limits and safety-rated functions.
- AI/LLM components must not bypass interlocks, write directly to safety-critical actuators or turn uncertain predictions into automatic commands.
- Begin with offline simulation, then read-only shadow mode. Physical control requires a separate product-specific hazard analysis, risk reduction design, verification and authorized commissioning.
- Apply least privilege, unique device identities, authenticated/encrypted transport where supported, network segmentation, signed/versioned configurations, secrets management, backup/restore tests and audit logs.
- Alarm design must include severity, trigger condition, timestamp, acknowledgement, escalation and recovery state. Avoid alarm floods and ambiguous voice-only instructions.
- Thai voice announcements are informational; safety-critical alarms must also use unambiguous visual/audible indicators and established site procedures.

## 6. AI and analytics requirements

For each AI feature, document the target, input signals, output, uncertainty, abstention rule, failure modes, baseline, metric, operating envelope and human response. Evaluate false alarms, missed detections, latency, drift, missing sensors, noisy signals, out-of-distribution conditions and recovery behavior. Energy metrics must state the measurement boundary, units, time window and production denominator (for example kWh per tonne) and must not mix simulated and measured values.

## 7. Six-product application map

| Product | Digital Twin / monitoring focus | Safety boundary |
|---|---|---|
| Sentinel All-Terrain Inspection Robot Dog | robot state, terrain context, locomotion condition, battery and sensor health | advisory terrain/anomaly outputs; independent motion and emergency-stop safeguards |
| AI HOME | room/asset context, occupancy and environmental hazard state, device health | identity-free by design; no face identification; independent smoke/fire and electrical protections |
| AI NOMAD | four-wheel luggage state, thermal model, cooling condition, battery and energy use | no autonomous motion or thermal control beyond separately verified limits |
| PUI89 AI Global SUV | vehicle/environment twin, road-water hazard context, sensor health and diagnostics | advisory only; no autonomous steering, throttle or braking |
| AI Step-Through Scooter | two-wheel vehicle state, mild-hybrid energy flow, thermal/electrical condition and road hazard context | advisory only; no autonomous steering, throttle or braking |
| Coconut Harvest AI | machine/harvester geometry, actuator state, load, reachability and maintenance | guarded machinery, physical interlocks and human-supervised operation |

## 8. Canonical 12-topic research integration

The platform supplies reusable infrastructure and evaluation methods; it does not rename, merge or add research topics.

| Topic | Permitted platform contribution |
|---|---|
| C01 | versioned image/scene metadata, visual-condition simulation and traceable classification evaluation |
| C02 | 3D geometry, occlusion simulation, coordinate frames and geometric error measurement |
| S01 | terrain/robot state synchronization, traversability visualization and uncertainty display |
| S02 | synchronized vibration/robot-state telemetry, physics residuals and sensor-fault injection |
| H01 | privacy-preserving occupancy signals, aggregation and identity-free evidence display |
| H02 | multimodal sensor health, fault states, hazard evidence timeline and abstention |
| N01 | timestamped handling events, multimodal sequence alignment and event reconstruction |
| N02 | thermal state/residual monitoring, cooling degradation scenarios and energy-aware advisory analysis; novelty remains subject to its existing HOLD gate |
| V01 | vehicle-centric road/water scene state, environmental simulation and hazard visualization |
| V02 | asynchronous sensor alignment, risk uncertainty, stale-data detection and fault-aware abstention |
| M01 | rider-view geometry, water-depth simulation and two-wheel hazard metrics |
| M02 | vehicle dynamics signals, stability residuals, sensor fault injection and uncertainty |

Topic-specific data rights, automatic-ground-truth rules, baselines, splits and publication gates remain governed by the canonical registry and existing protocols. Synthetic ground truth must come from simulator state, geometry, physics or deterministic measurements; no human annotation, manual label correction or AI pseudo-labels.

## 9. Free/local-first reference stack

Candidate tools only; exact versions, licences, origins, dependencies and hardware compatibility must be checked before adoption:
- Blender for 3D assets and visualization;
- BlenderProc or other permitted simulator pipelines for synthetic sensor outputs;
- Node-RED for prototyping data flows;
- Eclipse Mosquitto for MQTT;
- open62541 for OPC UA integration;
- Python for deterministic analytics and evaluation;
- Grafana for monitoring dashboards;
- SQLite or another local-first store for prototypes;
- FFmpeg/OpenCV for permitted media processing.

No paid cloud, hosted API, subscription SCADA or GPU rental is required for the initial architecture and synthetic prototype stage. A local stack is not automatically secure or production-ready.

## 10. Verification and release gates

- **G0 — Design review:** architecture, asset inventory, signal dictionary, threat model and hazard analysis documented.
- **G1 — Synthetic verification:** simulator ground truth, schema validation, deterministic replay, fault injection, time synchronization and reproducibility checks pass.
- **G2 — Bench verification:** selected sensors/devices connected in an isolated bench; calibration, protocol conformance, alarm behavior, data loss and recovery measured.
- **G3 — Shadow deployment:** read-only physical telemetry; twin-to-measurement residuals, uncertainty, cybersecurity and operator workflow independently reviewed.
- **G4 — Operational release:** product/site-specific safety case, commissioning approval, maintenance plan, backup/recovery and applicable standards/conformity evidence accepted.
- **G5 — Bounded control:** separate explicit authorization and safety validation; never inferred from completion of G0–G4.

Record each item as PROPOSED, DOCUMENTED, IMPLEMENTED, TESTED or VALIDATED. Attach commit/version, configuration, test procedure, raw evidence, result, reviewer and date. Missing evidence means NOT YET VERIFIED.

## 11. Initial implementation backlog

1. Publish this architecture and link it from both repository overviews.
2. Create a versioned asset/signal dictionary template and telemetry JSON schema.
3. Build a synthetic-only 3D scene + telemetry replay vertical slice.
4. Add alarm/event history, data-quality flags and deterministic fault injection.
5. Add AI analytics only after the data contract and baseline tests pass.
6. Run read-only bench/shadow integration only when real equipment, authorization and safety review are available.

**Current implementation status:** this document and repository navigation links are documentation changes only. Runtime integration, test execution, live SCADA connectivity, physical deployment and validation remain NOT YET VERIFIED.
