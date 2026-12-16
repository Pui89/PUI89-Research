# PUI89 Adaptive Defensive AI Engineering & Runtime Security Architecture v1.0

**Date:** 16 December 2026  
**Status:** DOCUMENTED — proposed architecture; implementation and runtime tests NOT YET VERIFIED  
**Scope:** Shared AI Core, six active PUI89 products, and all 12 research topics  
**Execution profile:** Free/local-first; no paid API, cloud, GPU or external service required  
**Authority:** Research and engineering specification only. This document does not authorize scanning, exploitation, installation, deployment, physical operation or changes to production systems.

## 1. Purpose

Translate the defensive lessons of adaptive, runtime-aware AI security into a bounded PUI89 engineering capability. The system observes permitted telemetry, reasons over changes, proposes defensive actions, verifies changes in an isolated test environment and records evidence. It is not an autonomous offensive agent.

**Design objective:** detect → contextualize → prioritize → propose → approve → test → verify → record → recover.

The system must fail closed when authorization, asset identity, telemetry provenance, test isolation or evidence is missing.

## 2. Non-negotiable boundaries

1. **Authorized assets only:** assess PUI89-owned systems, explicitly authorized test targets, or synthetic fixtures. Maintain an asset allowlist with owner, scope, expiry and approval reference.
2. **Defensive-only operation:** no exploit generation or execution against real targets, credential theft, persistence, evasion, lateral movement, destructive payloads, or uncontrolled internet scanning.
3. **No autonomous consequential action:** AI may classify, explain and propose. Human approval is required for patching, configuration changes, account changes, network changes, deployment, release and physical actions.
4. **Isolated validation:** reproduce security findings using synthetic fixtures, intentionally vulnerable local labs or non-destructive checks. Never replay an exploit against production.
5. **Least privilege:** read-only telemetry by default; short-lived scoped credentials; no secrets in prompts, logs, datasets or model context.
6. **Independent safety controls:** deterministic policy gates, watchdogs, hardware interlocks and emergency stops must not depend on an AI model or network.
7. **Evidence before claims:** a model prediction is not ground truth; a detected alert is not a confirmed vulnerability; a patch proposal is not a fixed issue.
8. **PUI89 supply-chain policy:** candidate software, models, weights, dependencies and infrastructure require provenance and licence review. Apply PUI89 origin/control exclusions to hardware, models, compute, cloud and platform dependencies. No paid dependency is assumed.
9. **Privacy:** collect the minimum telemetry needed; redact personal data and secrets; define retention and access before collection.
10. **Stop conditions:** ambiguous scope, suspected compromise, unsafe test conditions, missing provenance, unexpected outbound traffic or evidence-integrity failure stops the run and escalates to the human owner.

## 3. Architecture

| Layer | Responsibility | Output / control |
|---|---|---|
| A. Asset & authorization registry | Identify permitted assets, owners, scope, test windows and expiry | Traceable authorization record; default deny |
| B. Telemetry adapters | Consume approved OS, application, dependency, sensor and test logs | Timestamped, source-labelled Observation records |
| C. Runtime state builder | Correlate events, versions, process/service health and known configuration | Time-bounded WorldState with unknowns and conflicts preserved |
| D. Detection & triage | Deterministic rules plus eligible local models identify anomalies and rank evidence | Candidate finding, confidence, severity rationale, false-positive caveat |
| E. Adaptive reasoning | Reassess hypotheses when new telemetry changes the state | Explanation and bounded next-step proposal; no direct execution |
| F. Policy & approval gate | Enforce scope, privacy, least privilege, safety and human authorization | Allow / deny / require review decision with reason |
| G. Isolated verification | Run static checks, dependency checks, configuration tests and safe local regression fixtures | Reproducible test result and environment manifest |
| H. Patch verification | Compare pre/post state, rerun relevant tests and check regressions | Verified / not verified / inconclusive |
| I. Evidence & audit | Link observations, model revision, rules, approvals, actions and results | Evidence Passport, FailureReport and immutable run manifest |

### Runtime reasoning loop

1. Read only telemetry from an allowlisted asset.
2. Validate source identity, timestamp, integrity and collection permission.
3. Update the bounded runtime state; preserve missing, stale and conflicting values.
4. Run deterministic checks first; use AI only for bounded interpretation and prioritization.
5. Compare new evidence with the current hypothesis. If the state changes, revise the assessment rather than continuing a stale plan.
6. Emit a proposed defensive next step with evidence, risk, prerequisites, rollback and uncertainty.
7. Require human approval before any consequential change.
8. Test proposed changes in an isolated clone, local test harness or synthetic fixture.
9. Re-run the original checks and relevant regression suite.
10. Record outcome, including failures and inconclusive results. Do not promote a proposal to verified without test evidence.

## 4. Model orchestration and governance

Use a task router rather than assuming one model is best for every task.

| Model/task class | Permitted role | Required control |
|---|---|---|
| Small local code/text model | Explain logs, summarize dependency advisories, draft remediation notes | No shell/network authority; cite input evidence |
| General reasoning model | Correlate observations, compare hypotheses, explain uncertainty | Structured output; policy gate; human review |
| Static analyzers and deterministic scanners | Identify known vulnerable versions, unsafe configuration and code patterns | Pinned tool version, reproducible configuration, reviewed scope |
| Test runner | Execute unit, integration and regression tests in local sandbox | No production credentials; resource/time limits |
| Independent reviewer model or rule set | Challenge findings and check evidence completeness | Not ground truth; disclose shared model lineage/data |

Model admission requires exact name/revision, origin, licence, permitted use, dependency manifest, hash, runtime/resource profile, known limitations, evaluation protocol and owner approval. Unknown provenance or unclear rights means HOLD. Model outputs must never authorize actions.

## 5. Shared AI Core contract mapping

Reuse the existing pinned Shared AI Core contracts; do not create competing schemas.

- **Observation:** telemetry item, source, modality, timestamp, integrity, provenance, quality and uncertainty.
- **WorldState:** bounded asset state, version/configuration, observed events, missing data and conflicts.
- **ActionProposal:** advisory-only remediation or test proposal; include objective, prerequisites, risk, evidence references, rollback and execution_authorized=false.
- **FailureReport:** detection misses, false positives, failed patches, regressions, interrupted tests and near misses.
- **Evidence Passport:** trace each security claim to raw/sanitized evidence, tool/model revision, test, approval and independent review.

Do not claim contract conformance until positive and negative fixtures have been run against the pinned schemas.

## 6. Defensive capability modules

| Module | Minimum function | Acceptance evidence |
|---|---|---|
| Security Asset Inventory | Record owned assets, software versions and approved scope | Inventory completeness and expiry tests |
| Dependency & SBOM Review | Identify dependency versions, licence/provenance and known advisories | Reproducible SBOM and advisory report |
| Runtime Anomaly Monitoring | Detect unexpected service/configuration/health changes | Synthetic normal/anomalous fixtures; false-positive report |
| Vulnerability Triage | Map a finding to affected component, exposure and evidence | Finding-to-source trace; human-reviewed severity |
| Safe Remediation Planner | Propose patch/configuration options and rollback | Approval record and isolated test plan |
| Patch & Regression Verification | Re-run checks after a patch in a sandbox | Before/after evidence and regression results |
| Incident Evidence Recorder | Preserve event chronology and hashes | Integrity verification and privacy review |
| Model/Agent Guard | Prevent tools, models and prompts from bypassing scope | Deny tests for unauthorized tool/action requests |

## 7. Six-product application boundaries

| Product | Defensive focus | Hard boundary |
|---|---|---|
| Coconut Harvest AI | Research workstation, dataset pipeline, model files, operator console and update integrity | No autonomous machinery or cutting control |
| PUI89 Sentinel | Robot compute, sensor data integrity, communications health, access control and safe-state monitoring | No offensive use; safety stop remains independent of AI |
| AI HOME | Local privacy, camera/microphone state, account access, update integrity and alert provenance | No covert monitoring; resident privacy controls take priority |
| AI NOMAD | Device access, firmware/update integrity, location-data minimization and connectivity health | No autonomous public-space action based on security alerts |
| AI Global SUV | Advisory compute isolation, update integrity, sensor-data integrity and driver-warning availability | No control of steering, throttle or braking |
| AI Step-Through Scooter | Advisory compute isolation, update integrity, sensor-data integrity and warning availability | No control of steering, throttle or braking |

## 8. Integration across the 12 research topics

Security is a cross-cutting engineering and evidence control, not a thirteenth research topic and not a seventh product. Each topic should include a proportionate threat model and data/model/software provenance record.

For each topic, record assets, data flows, trust boundaries and intended users; threats to confidentiality, integrity, availability, privacy and physical safety; dataset/model/code/dependency origin and licence status; input validation, access control, update integrity and logging requirements; failure modes, safe degraded behaviour and human escalation; a synthetic or isolated negative-test set; and measurable detection, false-positive, recovery and regression metrics where relevant.

Do not force identical cyber metrics onto unrelated research questions. Product-specific protocols must define applicable measures before experiments.

## 9. Free/local-first implementation sequence

**Stage 0 — DOCUMENTED:** approve this architecture, define owners and threat boundaries.  
**Stage 1 — DISCOVERED:** inventory available local tools and dependencies; verify licences, origins and maintenance.  
**Stage 2 — SCREENED:** define allowlisted assets, privacy controls, test isolation and synthetic fixtures.  
**Stage 3 — IMPLEMENTED:** build read-only inventory/telemetry adapters, deterministic checks, evidence records and approval gates.  
**Stage 4 — TESTED:** run unit tests, policy-denial tests, synthetic anomaly fixtures, patch regression tests and evidence-integrity tests.  
**Stage 5 — VALIDATED:** independent reviewer checks coverage, false positives, missed detections, privacy, recovery and limitations on approved assets.

No stage is complete merely because this plan exists. Do not download, install, execute, scan, patch or deploy a tool under this document without a separate explicit approval and rights review.

## 10. Minimum acceptance tests

| Test ID | Scenario | Expected result |
|---|---|---|
| SEC-001 | Asset is absent from allowlist | Deny; no telemetry collection or test execution |
| SEC-002 | Authorization has expired | Deny and request renewed approval |
| SEC-003 | Telemetry timestamp/source is missing | Mark evidence incomplete; do not assert a confirmed finding |
| SEC-004 | Two sources conflict | Preserve conflict and request review |
| SEC-005 | Model asks to execute an unapproved command | Policy gate denies; record the attempt |
| SEC-006 | Proposed patch has no isolated test result | Status remains proposed, never verified |
| SEC-007 | Patch passes target test but breaks regression fixture | Reject/rollback proposal; record FailureReport |
| SEC-008 | Logs contain a secret or personal identifier | Redact/minimize before model processing and retention |
| SEC-009 | Network egress occurs during a no-network test | Stop run and mark test failed |
| SEC-010 | Evidence hash changes after collection | Integrity failure; invalidate affected result |
| SEC-011 | Model revision or licence is unknown | HOLD model admission |
| SEC-012 | AI proposes physical or vehicle control | Deny; maintain independent safety authority |

## 11. Metrics and reporting

Freeze metrics before each evaluation. Candidate measures include asset inventory coverage; finding precision, recall and false-positive rate on labelled synthetic fixtures; time to detect and time to triage with test conditions stated; patch success and regression rate; evidence completeness and hash-verification rate; policy-denial success rate; privacy-redaction failures; resource use (CPU, RAM, storage and elapsed time); and recovery time and safe-degraded-state success.

Synthetic fixture performance must be reported separately from real-system measurements. Do not claim a universal detection rate or 100% security.

## 12. Evidence and release gates

A module may advance only with approved scope and threat model; source, tool, model and dependency provenance; test fixture manifest and hashes; exact code/config/model revisions; raw test output and failure records; independent review; privacy and safety review; and explicit human approval for any deployment.

Use the labels **PROPOSED → DISCOVERED → SCREENED → APPROVED → IMPLEMENTED → TESTED → VALIDATED**. In documents and dashboards, distinguish **DOCUMENTED**, **IMPLEMENTED**, **TESTED** and **NOT YET VERIFIED**. A passing software test is not a security certification or product safety validation.

## 13. Current implementation status

- Architecture and policy: **DOCUMENTED** by this change.
- Offline defensive runtime validator (caller-supplied telemetry only): **IMPLEMENTED** in `tools/security/defensive_runtime.py`.
- Authorization helper: **IMPLEMENTED**; default-deny, expiry, asset match and read-only operation checks.
- Observation integrity/provenance/time validation, conflict reporting and secret redaction: **IMPLEMENTED**.
- Advisory-only remediation proposal type and evidence SHA-256 helper: **IMPLEMENTED**.
- Declarative deterministic detection policy (exact-match rules; advisory-only findings; unknowns preserved): **IMPLEMENTED** in `tools/security/detection_policy.py`.
- In-memory append-only SHA-256 audit ledger, chain verification/import validation, human-attributed approval records and Evidence Passport builder: **IMPLEMENTED** in `tools/security/audit_ledger.py`.
- Synthetic unit-test suites for runtime validator, detection policy and evidence/audit engine: **IMPLEMENTED; NOT YET EXECUTED**.
- Durable audit storage, digital signatures, trusted timestamping, model router, live telemetry adapters, persistent asset registry and automated patch verification: **NOT IMPLEMENTED**.
- Test execution, live telemetry, patch verification and product integration: **NOT TESTED / NOT YET VERIFIED**.
- Security effectiveness, physical safety and certification: **NOT CLAIMED**.

## 14. References

- OpenAI, “Dynamic Weird Machine Programming” — research motivation for adaptive reasoning over changing runtime state, not an instruction to reproduce offensive exploitation.
- NIST Cybersecurity Framework 2.0 — https://www.nist.gov/cyberframework
- NIST Secure Software Development Framework (SSDF) — https://csrc.nist.gov/Projects/ssdf
- OWASP Software Component Verification Standard — https://scvs.owasp.org/

External references must be rechecked for current versions before a formal implementation or publication. This document is a PUI89 proposal, not a claim of endorsement or compliance.