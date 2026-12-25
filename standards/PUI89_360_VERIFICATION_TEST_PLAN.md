# PUI89 360° Engineering — Verification Test Plan & Evidence Protocol

**Document ID:** PUI89-360-VTP-001  
**Status:** PROPOSED test protocol. No tests are claimed executed.  
**Purpose:** provide repeatable, zero-cost-first verification planning across six products and twelve research topics.

## 1. Test-level separation

| Level | Test environment | What it can support | What it cannot establish |
|---|---|---|---|
| T0 | Document, requirements, architecture and source review | Scope, traceability, design consistency, provenance review | Runtime behaviour, physical safety or field readiness |
| T1 | Local static/offline checks | Selected code, dependency, secret, schema and reproducibility checks | Absence of all vulnerabilities or product safety |
| T2 | Deterministic simulation | Controlled algorithm behaviour, fault injection, synthetic GT and repeatability | Real sensor performance, physical dynamics or environmental durability |
| T3 | Bench/prototype | Measured component/system behaviour under controlled conditions | General field reliability or certification |
| T4 | Independent field/environmental | Declared real-world operating-envelope evidence | Production conformity unless production process is also assessed |
| T5 | Production/lifecycle | Build repeatability, process capability, service and end-of-life evidence | Claims outside the sampled configuration and conditions |

Do not promote evidence from a lower level to a higher level.

## 2. Test design rules

- Write the test ID, linked requirement/risk, purpose, configuration, conditions, procedure, measurement, acceptance criterion and stop condition before execution.
- Define acceptance criteria before viewing the result. Avoid tuning thresholds after a failed run.
- Include nominal, boundary, degraded, faulted and held-out cases where relevant.
- Use repeated independent runs and report sample size, uncertainty, confidence intervals or effect sizes where statistically appropriate.
- Keep training, validation and test partitions separate; group by scene, asset, session, location or source as appropriate to prevent leakage.
- Preserve all failures, negative results, inconclusive results and deviations.
- Use simulator state/geometry/physics/measurements/deterministic rules for GT. No human labels, manual corrections or AI pseudo-labels.
- Run expensive or hardware-dependent checks only when approved free resources and safe equipment are available. Otherwise record NOT RUN.
- Never energise or move physical hardware without a documented safe procedure, physical stop capability, appropriate supervision and a bounded test area.

## 3. Shared verification catalogue

| Test ID | Test | Method / measurement | Acceptance rule |
|---|---|---|---|
| VTP-001 | Requirements traceability | Audit requirement → risk → design control → test → evidence → gate links. | Every critical requirement has complete trace; missing critical trace = HOLD. |
| VTP-002 | Scope and claim audit | Compare product/research claims to canonical registry and evidence class. | No scope drift, unsupported capability or evidence promotion. |
| VTP-003 | Data/model provenance | Audit source, file/model origin, license, commercial-use and AI-training rights, privacy and SHA-256. | Unclear rights/provenance = QUARANTINE; no training/use. |
| VTP-004 | Synthetic GT integrity | Recompute labels from simulator state/geometry/physics; test invariants and leakage. | Deterministic, reproducible labels; unsupported state = UNKNOWN. |
| VTP-005 | Input fault injection | Missing, stale, bias, drift, saturation, noise, corruption, contradiction and timestamp faults. | Unsafe false certainty is zero in the declared test set; otherwise HOLD pending investigation. |
| VTP-006 | OOD and boundary robustness | Held-out scenes/conditions, boundary sweeps, weather/lighting/terrain/load variation as applicable. | Report selective risk vs coverage and UNKNOWN; limits declared before run. |
| VTP-007 | Calibration and uncertainty | Reliability diagrams, calibration error and uncertainty/coverage analysis where meaningful. | Acceptance threshold approved before run; no post-hoc threshold invention. |
| VTP-008 | Cybersecurity dependency review | SBOM, vulnerability scan, license and provenance triage. | Unresolved critical issue or prohibited dependency = HOLD. |
| VTP-009 | Secret exposure review | Current tree and history scan; investigate findings. | Any exposed credential is revoked/rotated and incident assessed. |
| VTP-010 | Privacy and deletion | Inspect data flows, access, retention, backups and deletion behaviour. | Unauthorised collection/disclosure or failed required deletion = HOLD. |
| VTP-011 | Performance non-regression | Same hardware, workload, split and configuration; compare quality, calibration, latency, memory, energy and thermal metrics. | Stay within pre-approved tolerances; safety/security/privacy cannot be traded away. |
| VTP-012 | Reliability and recovery | Repeated operation, controlled interruptions, fault recovery and restart. | Acceptance limits declared by product risk analysis; failed recovery = HOLD. |
| VTP-013 | Update and rollback | Authenticated update, interruption, integrity and recovery tests on representative target. | Device recovers to defined safe supported state; otherwise HOLD. |
| VTP-014 | Serviceability | Timed module replacement, recalibration and post-repair functional checks. | Approved service time/quality targets met; targets TBD until approved. |
| VTP-015 | Environmental durability | Temperature, humidity, ingress, vibration, shock and corrosion tests as applicable. | Test envelope and criteria derived from approved use case and applicable standards. |
| VTP-016 | Manufacturing traceability | BOM, supplier origin/control, lot traceability, inspection and pilot-build records. | Missing critical traceability or prohibited supply-chain origin = HOLD. |

## 4. Product test mapping

| Product | Minimum product verification focus | Physical test status |
|---|---|---|
| Coconut Harvest AI | Reach/load/stability analysis; guarding/interlock/stop; localization fault response; weather/ingress; wear and recalibration. | NOT RUN — no prototype evidence in this document. |
| PUI89 Sentinel | Safe stop/recovery; fall/terrain and actuator envelope; communication loss; thermal/endurance; sensor faults. | NOT RUN — no prototype evidence in this document. |
| AI HOME | False absence/presence; independent alarm boundary; correlated sensor/network faults; privacy leakage/deletion; standby power. | NOT RUN — no prototype evidence in this document. |
| AI NOMAD | Payload/drop/rolling endurance; independent thermal/battery protection; cooling faults; secure update; energy per travel day. | NOT RUN — no prototype evidence in this document. |
| PUI89 AI Global SUV | Driver authority; vehicle hazard and cybersecurity review; sensor time integrity; degraded modes; update/rollback; environmental durability. | NOT RUN — no vehicle evidence in this document. |
| AI Step-Through Scooter | Rider authority; braking/steering boundaries; controlled closed-course handling; wet-weather visibility; sensor/electrical faults. | NOT RUN — no vehicle evidence in this document. |

## 5. Twelve-topic simulation verification links

| Topic | Simulation test focus | Minimum reported metrics |
|---|---|---|
| C01 | Lighting, shadow, glare, blur, contamination, camera variation and OOD appearance. | Class error, calibration, UNKNOWN, latency, memory, energy if measured. |
| C02 | Occlusion, view count, calibration perturbation, pixel noise, timestamp skew and camera dropout. | 3D error, reprojection residual, uncertainty, UNKNOWN, runtime. |
| S01 | Slope, roughness, step, clearance, friction and depth/LiDAR/IMU faults. | False-safe/false-stop, calibration, coverage, latency, energy. |
| S02 | Gait/contact/terrain variations and bias, drift, saturation, dropout. | Attribution error, false alarm/miss, delay, UNKNOWN. |
| H01 | Occupants/pets/visitors, transitions, occlusion, empty-room disturbances and modality faults. | False presence/absence, privacy leakage, UNKNOWN, latency. |
| H02 | Hazard severity, sensor freshness, drift, correlated faults and network outage. | Miss/false alarm, detection delay, UNKNOWN, calibration. |
| N01 | Payload, handling, wheel/surface, temperature, clock offset and sensor faults. | Event F1, onset error, false alarm, delay, UNKNOWN. |
| N02 | Ambient/workload/thermal parameter changes, fan degradation and sensor faults. | Temperature/residual error, detection delay, false alarm/miss, energy. |
| V01 | Speed, water, friction, visibility, temporal correlation, dropout and held-out routes. | Hazard recall, false alerts, depth/TTC error, UNKNOWN, latency. |
| V02 | Clock offset, delay/jitter, packet loss, duplicate/out-of-order/spoofed data and modality removal. | Calibration, selective risk, false-safe, p95/p99 latency, UNKNOWN. |
| M01 | Water/current, visibility, glare, rain/night, road-edge and camera quality. | Depth error, hazard recall, false-safe, UNKNOWN, latency. |
| M02 | Speed, steering, friction, load/roughness and IMU/wheel faults. | Model error, fault detection, false alarm/miss, delay, UNKNOWN. |

These tests verify bounded research hypotheses, not complete product safety.

## 6. Evidence package format

For every executed test retain:
- Test ID and protocol revision.
- Requirement, hazard and threat IDs.
- Test level (T0–T5), date/time and responsible reviewer.
- Exact software/model/data/hardware versions and configuration.
- Dataset split, simulator version, random seed and ground-truth source where applicable.
- Operating conditions, injected faults and environmental parameters.
- Predeclared acceptance criterion and stop condition.
- Raw results, derived metrics, repetitions and uncertainty.
- Logs, plots and tool versions.
- Deviations, failures, corrective actions and retest linkage.
- SHA-256 for raw artifacts and final report.

Recommended evidence folder convention:
`evidence/<product-or-topic>/<test-id>/<YYYYMMDD>/<run-id>/`

Do not place secrets, personal data or restricted datasets in public evidence folders.

## 7. Result vocabulary

- **PASS:** predeclared acceptance criterion met with complete evidence.
- **FAIL:** criterion not met.
- **INCONCLUSIVE:** evidence insufficient or result ambiguous.
- **NOT RUN:** no execution occurred.
- **BLOCKED:** prerequisites unavailable or unsafe.
- **HOLD:** release gate blocked by failure or unresolved risk.

Never convert NOT RUN, BLOCKED or INCONCLUSIVE into PASS.

**Current state:** Test plan only. No tests have been executed or passed by authoring this document.
