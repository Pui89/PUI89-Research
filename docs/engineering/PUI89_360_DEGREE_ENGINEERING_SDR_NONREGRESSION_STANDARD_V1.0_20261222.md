# PUI89 360° Engineering — Performance-Preserving, Safety-First & SDR Integration Standard

**Version:** 1.0  
**Date:** 22 December 2026  
**Portfolio:** Six active products; twelve canonical research topics  
**Status:** DOCUMENTED / PROPOSED — Founder review required. No product implementation, SDR integration, benchmark execution, certification or physical validation is claimed.

**Slogan:** Build Smart. Build Safe. Build Efficient. Build to Last.

## 1. Purpose and lifecycle

PUI89 360° Engineering is the common engineering governance framework for the six active PUI89 products and their twelve existing canonical research topics. It applies from Research → Design → Simulation → Prototype → Testing → Manufacturing → Maintenance → End of Life.

It complements, and does not silently replace, the canonical product register, canonical 12-topic registry, product requirements, data-rights policy, safety/security policies or existing research protocols. Shared AI Core is common infrastructure, not another product or research topic.

The outcome sought is intelligent, safe, secure, efficient, reliable, repairable, sustainable, affordable and human-centred products.

## 2. Non-negotiable performance and quality non-regression rule

> **Resource reduction is never an acceptable reason to reduce product capability, performance, accuracy, output quality, safety, reliability, robustness or user value. PUI89 must improve these properties or preserve them at the approved baseline.**

This rule applies to every optimization and technology integration, including quantization, pruning, distillation, model replacement, sensor reduction, lower sampling rates, compute consolidation, radio changes, battery/power management, mechanical lightweighting and material substitution.

### 2.1 Baseline before optimization

Before changing a system, define and version a representative baseline on the same task, data split, operating envelope, hardware class and measurement method. Record:
- task quality: all primary metrics, class-wise results, calibration and uncertainty where relevant;
- system performance: latency distribution (including p95/p99 where applicable), throughput, availability and response time;
- robustness: environmental variation, OOD cases, sensor degradation, dropout and fault recovery;
- safety: hazards, safe-state response, interlocks and unacceptable failure modes;
- resource use: energy per task/session, average/peak power, RAM, storage, compute, thermal behaviour, mass and BOM cost;
- user outcome: task completion, false alarms/missed events, usability and accessibility where relevant.

Use fixed, versioned evaluation data and independent holdout scenarios. Preserve raw results and configuration hashes.

### 2.2 Acceptance gate

An optimization or integration may be accepted only when:
1. Every safety-critical and quality-critical acceptance criterion passes.
2. No required primary metric is worse than its approved baseline beyond measurement uncertainty; for stochastic systems, the predeclared confidence interval/non-inferiority analysis must support no degradation. For safety-critical metrics, no regression is permitted.
3. At least one intended benefit is demonstrated with measured evidence (for example lower Wh/task, lower peak RAM, lower thermal load, lower mass or lower cost) without violating constraints.
4. Robustness, failure handling, privacy, cybersecurity and interoperability are not weakened.
5. The result is reproducible on a named revision and configuration.

If evidence is inconclusive, status is HOLD, not PASS. If any critical metric regresses, reject or revert the change. Do not conceal regressions by averaging unrelated metrics or changing the test set after seeing results.

### 2.3 Multi-objective optimization

Treat quality, safety and reliability as hard constraints; optimize resource use only inside the feasible region. A smaller model, fewer sensors, lower power draw or cheaper BOM is not inherently better. Do not trade away task capability for an efficiency score.

Suggested record:

| Dimension | Required comparison |
|---|---|
| Capability and output quality | Same or better than baseline |
| Safety and reliability | No regression; all safety gates pass |
| Robustness and generalization | Same or better over declared envelope |
| Energy and thermal | Measured improvement, not estimated claims |
| Compute, RAM and storage | Measured; no hidden latency/quality penalty |
| Mass, repairability and cost | Measured/traceable with interface and life-cycle impacts |
| User outcome | No loss of required functionality or accessibility |

## 3. Engineering pillars and priority

The ten founder-prioritized pillars are:

1. **P0 — Safety-by-Design:** hazard analysis, safe operating envelope, independent safety mechanisms, emergency stop/safe-state design where applicable, interlocks and controlled recovery.
2. **P0 — Cybersecurity-by-Design:** threat modelling, least privilege, secure boot/update, signed artifacts, key protection, authenticated communication, vulnerability response and software/model supply-chain records.
3. **P1 — Resource & Energy Efficiency:** optimize energy/task, peak/idle power, compute, RAM, storage, thermal load, mass and BOM under the non-regression gate.
4. **P1 — Fault Tolerance:** detect faults, isolate affected functions, communicate uncertainty and degrade gracefully; never let an AI prediction override deterministic safety controls.
5. **P1 — Reliability & Durability:** environmental envelope, wear, vibration, ingress, thermal cycling, endurance and failure-rate evidence appropriate to the product.
6. **P1 — Privacy:** data minimization, local/offline processing where practical, explicit retention, access control and privacy-preserving sensing.
7. **P2 — Modular Repairability:** replaceable modules, diagnostics, service access, documented interfaces, repair instructions and spare-part strategy.
8. **P2 — Sustainable Engineering:** life-cycle impact, material selection, energy, repair, reuse and end-of-life handling.
9. **P2 — Interoperability:** documented interfaces, time synchronization, protocol boundaries, graceful loss of external connectivity and replaceable adapters.
10. **P2 — Affordability & Manufacturability:** design for assembly/test/service, traceable BOM, manufacturable tolerances and cost evidence without reducing required capability.

P0/P1/P2 are prioritization labels, not permission to omit lower-ranked pillars. Every pillar receives a proportionate review across the lifecycle.

## 4. SDR — Software-Defined Radio integration policy

Software-Defined Radio moves selected baseband functions (such as modulation, demodulation, filtering and decoding) into programmable signal processing. A typical chain includes an RF front end, ADC for reception, digital processing, and DAC/RF transmit stages where transmission is supported.

### 4.1 Decision: optional capability, not mandatory hardware

SDR is an optional, modular technology candidate. Do not install SDR in all six products by default. First establish a real product requirement that cannot be met more simply by a compliant fixed-function radio. Compare total system cost, power, heat, antenna/RF design, certification burden, software maintenance and attack surface.

Prefer receive-only spectrum observation for early research where suitable. Transmit capability must remain disabled by default and may be enabled only for explicitly authorized, compliant test conditions.

### 4.2 Candidate applications

- **PUI89 Sentinel:** field-link health monitoring, spectrum occupancy/interference observation and resilient telemetry; no autonomous frequency changes outside an approved channel plan.
- **AI HOME:** local wireless environment diagnostics and interference awareness; do not use SDR to identify people, intercept private communications or collect payload content.
- **PUI89 AI Global SUV:** investigate resilient, standards-compliant communications and link diagnostics; SDR is not a substitute for certified vehicle communication or safety systems.
- **AI Step-Through Scooter:** only if a justified telemetry/diagnostic requirement exists; no safety-critical dependence on an experimental SDR link.
- **Coconut Harvest AI / AI NOMAD:** no default SDR requirement. Consider only if a measured operational need justifies it and the integration passes all gates.

SDR may be used as a laboratory/research instrument for controlled RF measurements without becoming a product subsystem.

### 4.3 SDR safety, security and legal controls

- Follow applicable Thai NBTC frequency allocation, equipment approval, licensing and transmission-power requirements, and the rules of every deployment jurisdiction.
- No unauthorized transmission, jamming, spoofing, interception, decryption or interference with third-party systems.
- Use shielded/conducted RF test setups or otherwise authorized test arrangements; document frequency, bandwidth, power, antenna, location and authorization.
- Apply authenticated configuration, signed firmware/software, least privilege, secure update, rollback, input validation and audit logs.
- Keep RF/baseband processing isolated from safety-critical control paths. A radio or SDR failure must not cause unsafe actuation.
- Bound transmit power, frequency range, duty cycle and channel selection in independently enforced controls where transmission is authorized.
- Define fail-silent behaviour, watchdogs, thermal limits, RF fault detection and safe recovery.
- Do not treat successful packet delivery or spectrum classification as proof of secure or reliable end-to-end communication.

## 5. Shared verification protocol

Every candidate technology (including SDR) must pass these stages:

1. **Requirement traceability:** link to an existing product requirement and, if research-related, one or more existing canonical topic IDs.
2. **Baseline capture:** record pre-change quality, safety, reliability, latency and resource measurements.
3. **Threat/hazard review:** identify misuse, interference, fault propagation, privacy and supply-chain risks.
4. **Simulation and offline tests:** use deterministic synthetic scenarios, calibrated models and traceable ground truth; clearly label simulation-only evidence.
5. **Integration tests:** verify interfaces, timing, load, failure isolation, update/rollback and offline operation.
6. **Regression and stress tests:** repeat the baseline suite plus environmental, fault-injection, OOD, long-duration and boundary tests.
7. **Independent review:** review safety-critical claims and test design independently of the implementation author.
8. **Release gate:** approve only with complete evidence, known limitations, rollback plan and named owner.

For research, retain zero-human-annotation and zero-pseudo-label requirements. Automatic ground truth must come only from deterministic simulator state, geometry, physics, direct sensor measurements or traceable metadata. Predictions are not ground truth; unsupported labels remain UNKNOWN. Keep synthetic and physical ground truth separate.

## 6. Existing 12-topic experiment integration — no new topics

The table below adds engineering experiment dimensions to existing IDs only. It does not change canonical titles, scientific questions, ownership or topic count. SDR is not forced into topics where it does not support the scientific question.

| Existing ID | Product | Added experiment dimension under 360° Engineering |
|---|---|---|
| C01 | Coconut Harvest AI | Appearance-quality non-regression under lighting/viewpoint/occlusion; measure inference energy and latency without changing the four operational appearance groups or claiming biological maturity. |
| C02 | Coconut Harvest AI | 3D localization/reconstruction accuracy, calibration, uncertainty and geometric consistency under sensor/noise/compute changes; no reachability or harvesting-safety claim. |
| S01 | Sentinel | Traversability calibration and risk-coverage under terrain, sensor dropout and compute load; test safe abstention and robot-configuration boundaries. |
| S02 | Sentinel | Separate terrain-induced vibration from robot anomalies under RF/telemetry loss as a communication-fault confound; inject deterministic dynamics faults and link outages. |
| H01 | AI HOME | Occupancy accuracy and privacy utility under wireless interference and sensor loss; no identity recognition or persistent identifiers. |
| H02 | AI HOME | Hazard evidence quality, false-negative/false-positive behaviour and safe abstention under contradictory sensors, power/network loss and communication faults. |
| N01 | AI NOMAD | Handling-event reconstruction under timestamp drift, sensor dropout and optional wireless telemetry interruption; preserve contact-event ground truth. |
| N02 | AI NOMAD | Thermal-model residual detection and control under workload/network outages; measure thermal safety, energy and cooling performance independently of wireless connectivity. |
| V01 | AI Global SUV | Road/water-hazard perception quality under environmental and sensor variation; communication loss must not change perception labels or imply vehicle-control authority. |
| V02 | AI Global SUV | Asynchronous sensor timing, fault-aware abstention and communication-loss resilience; keep experimental radios outside steering/braking control paths. |
| M01 | Step-Through Scooter | Flood-depth/hazard estimation quality and uncertainty under sensor/environmental variation; no dangerous floodwater riding tests. |
| M02 | Step-Through Scooter | Stability-anomaly detection under sensor faults and telemetry interruption; no actuator-control or riding-safety certification claim. |

### Cross-topic engineering test families

Run only where applicable to the topic's declared scope:
- baseline-versus-change non-regression;
- sensor availability/dropout and timestamp drift;
- power/thermal/load envelope;
- fault injection, safe abstention and recovery;
- communication interruption and RF coexistence (where a wireless link exists);
- privacy/security misuse and access-control tests;
- reproducibility, grouped split/leakage checks and uncertainty calibration.

A cross-topic test does not create a new research topic or allow one topic to inherit another topic's ground truth.

## 7. Six-product design review checklist

| Product | Product-specific engineering emphasis |
|---|---|
| Coconut Harvest AI | arm/base stability, falling-object hazards, reach envelope, emergency stop, dust/weather, maintainability and safe service access. |
| PUI89 Sentinel | gait/contact stability, terrain envelope, fall/recovery behaviour, ingress/vibration, radio-link loss and separation of AI from safety control. |
| AI HOME | identity-free sensing, privacy, local operation, false alarm/missed hazard handling, sensor/power/network failure and secure updates. |
| AI NOMAD | thermal/battery/impact safety, portable mass, serviceability, data minimization and safe loss of connectivity. |
| PUI89 AI Global SUV | automotive functional-safety boundary, secure vehicle interfaces, environmental/thermal robustness and no unapproved control authority. |
| AI Step-Through Scooter | braking/rider safety boundary, electrical/battery safety, water exposure, stability warnings and no unapproved actuator authority. |

These are design-review prompts, not claims of compliance or certification.

## 8. Evidence and release status

Use the project evidence ladder: PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED. Record document states as DOCUMENTED / IMPLEMENTED / TESTED / NOT YET VERIFIED and decisions as PASS / CONDITIONAL-HOLD / REJECT.

A design specification is DOCUMENTED only. Code is IMPLEMENTED only after it exists in a named revision. TESTED requires actual retained test output. VALIDATED requires independent, task-appropriate evidence. Simulation does not establish physical performance, product safety certification or field reliability.

## 9. Zero-cost and supply-chain constraints

Use local/offline and free resources where possible. No paid API, paid cloud/GPU, subscription, purchase, metered CI/Actions/Codespaces or deployment without explicit Founder approval. Do not trigger unapproved GitHub Actions. Check licence, provenance, security maintenance and technology-origin/control constraints for every dependency and hardware candidate. Resource reduction does not waive rights, privacy, cybersecurity, safety or quality requirements.

## 10. Adoption decision

This standard is a proposed portfolio-wide engineering baseline for Founder review. The non-regression rule is mandatory for future design decisions once adopted. SDR remains an optional candidate subject to requirements, legal authorization, risk review and measured benefit. No hardware selection, purchase, radio transmission, repository-wide code refactor, experiment execution, test pass, product validation or certification is implied by this document.


## 11. Executable 12-topic non-regression gate

The executable comparison protocol is maintained in [PUI89 12-Topic Performance Non-Regression Benchmark Protocol](PUI89_12_TOPIC_NON_REGRESSION_BENCHMARK_PROTOCOL_V1.0_20261222.md). The dependency-free comparator is [pui89_non_regression_benchmark.py](../../research_tools/pui89_non_regression_benchmark.py), with [unit tests](../../research_tools/test_pui89_non_regression_benchmark.py).

The comparator checks the twelve canonical topic IDs independently, requires paired evaluation/split manifests and a fixed hardware profile, rejects any declared quality regression or failed safety gate, and holds if no measured resource improvement is demonstrated. It compares supplied point estimates only; repeated paired runs, statistical uncertainty, independent review and physical validation remain mandatory where applicable. The unit tests have been authored but are not reported as executed until actual test output is retained.
