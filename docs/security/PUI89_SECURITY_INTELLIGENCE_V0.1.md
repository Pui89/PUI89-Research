# PUI89 Security Intelligence
**Status:** DOCUMENTED / PROPOSED — NOT YET IMPLEMENTED OR TESTED  
**Version:** 0.1  
**Date:** 2026-12-16  
**Scope:** Shared security capability for the six PUI89 product workstreams

## 1. Purpose
Establish a low-cost, evidence-driven vulnerability-management capability for PUI89 research repositories, development environments, container images, Linux hosts and future product infrastructure. This is a security support capability, not a seventh PUI89 product and not part of the AI model-training ground-truth pipeline.

## 2. Design principles
- Free/open-source first; no paid API, cloud scanner, hosted runner or subscription is required by this design.
- Read-only discovery by default. Scanning must be explicitly authorized and scoped to systems PUI89 owns or administers.
- No automatic patching, package upgrades, service restarts, firewall changes or production deployment.
- Preserve evidence: tool version, scan time, target scope, OS/package inventory, database freshness, raw report, normalized findings and SHA-256 hashes.
- A scanner finding is an indicator requiring triage, not proof of exploitability. Absence of findings is not proof of security.
- Do not place secrets, private keys, access tokens, personal data or sensitive host details in public reports.
- Never scan third-party systems or public IP ranges without written authorization.

## 3. Proposed module architecture
| Layer | Component | Responsibility |
|---|---|---|
| Host assessment | Vuls | Agentless OS/package vulnerability assessment where supported; commonly uses SSH and package inventory |
| Container assessment | Trivy | Local/container image and filesystem vulnerability and configuration scanning |
| Source dependencies | GitHub Dependabot / dependency review | Dependency alerts and pull-request review where repository features are available |
| Advisory intelligence | NVD and vendor advisories | CVE metadata, severity context, affected-version and fix verification |
| Evidence registry | Version-controlled private reports | Scan metadata, findings, remediation decisions and retest evidence |
| Risk triage | PUI89 policy | Prioritize verified exposure, exploitability, impact and available fixes |

Tools are complementary. Do not assume Vuls alone covers every container, cloud control plane, application dependency, firmware or embedded device. Confirm current upstream support and database requirements before each deployment.

## 4. PUI89 product mapping
| Workstream | Initial security scope | Status |
|---|---|---|
| Coconut Harvest AI | Research/development hosts, Linux services and container images if used | PROPOSED |
| PUI89 Sentinel | Development hosts and future robot compute OS images; no live robot scan until authorized test bench exists | PROPOSED |
| AI HOME | Backend, local gateway OS and container images if used; protect resident data | PROPOSED |
| AI NOMAD | Backend and device companion software; do not infer hardware security coverage | PROPOSED |
| PUI89 AI Global SUV | Development infrastructure and future software build artifacts; vehicle ECUs require a separate automotive security process | PROPOSED |
| AI Step-Through Scooter | Development infrastructure and future controller firmware review; Vuls does not replace firmware/vehicle security testing | PROPOSED |
| Shared AI Core | Research hosts, build environments, dependencies and container images | PROPOSED |

## 5. Finding lifecycle
1. DISCOVERED — scanner reports a potential CVE or security issue.
2. SCREENED — confirm asset identity, installed package/version, OS support and advisory applicability.
3. PRIORITIZED — record CVSS (when available), known exploitation status, exposure, impact, compensating controls and fix availability.
4. APPROVED — owner approves a remediation plan and maintenance window.
5. IMPLEMENTED — apply a documented change; preserve rollback instructions.
6. RETESTED — rerun relevant scan and verify package/version or configuration.
7. CLOSED — close only with evidence; otherwise keep OPEN, ACCEPTED-RISK (with expiry) or FALSE-POSITIVE (with rationale).

Never auto-close findings solely because a scanner output changed or a CVE database entry disappeared.

## 6. Risk prioritization
Use the following triage bands as an operational guide, not as a replacement for CVSS or vendor guidance:
- P0 / CRITICAL: confirmed active exploitation or severe exposure of a critical asset. Escalate immediately; isolate only under an approved incident procedure.
- P1 / HIGH: remotely reachable high-impact vulnerability, sensitive data exposure, or critical service with an available fix. Prioritize urgent remediation.
- P2 / MEDIUM: limited exposure or impact; schedule a fix and document compensating controls.
- P3 / LOW: low-impact or difficult-to-reach issue; track and address in normal maintenance.
- REVIEW: applicability, asset version or evidence is uncertain. Do not present as confirmed vulnerable.

Record CVE ID, advisory source/date, affected asset, installed and fixed versions, CVSS vector/score if provided, exploit status source, exposure, business impact, decision owner, due date and retest result.

## 7. Safe initial pilot — Windows 11 workstation
The user's Windows 11 machine is not scanned by Vuls as a native Windows host. A safe learning pilot may use a locally installed WSL2 Linux distribution:
1. Confirm WSL2 and a supported Linux distribution are available; do not change Windows security settings to enable scanning.
2. Install Vuls only from its official documentation/release channel and verify the release/checksum where published.
3. Start with the local WSL distribution or a disposable Linux VM that the operator owns. Do not point SSH scanning at unknown hosts.
4. Configure the required vulnerability database/advisory sources according to the current Vuls documentation. Database freshness and source configuration must be recorded.
5. Run inventory and scan commands exactly as documented for the installed Vuls version. CLI syntax and configuration keys can change; do not copy unverified commands.
6. Export results to a local, access-controlled directory. Redact hostnames, IPs, usernames and package details before sharing publicly.
7. Review each finding manually and record disposition. Do not run automatic remediation.

Vuls is primarily designed for supported Unix-like host/package assessment; WSL is a test environment and does not represent a full Windows endpoint security assessment. Use Microsoft Defender and supported Windows security tooling for Windows-specific coverage.

## 8. Container and repository checks
- Run Trivy locally against an explicitly selected image, filesystem or repository; pin tool version and record database update time.
- Enable Dependabot/security alerts only where available and review proposed upgrades before merging.
- Do not add GitHub Actions workflows or consume hosted CI minutes as part of this initial rollout. Local execution is the default.
- Do not upload proprietary images, source code, SBOMs or reports to third-party services without approval.

## 9. Evidence record template
For every scan, retain:
- scan_id; date/time with timezone; operator; authorization reference
- tool name/version; scanner configuration version; advisory database timestamp
- target identifier (use a sanitized alias in shareable reports); target type; OS/image digest
- command or procedure; exit status; raw report path; SHA-256
- normalized findings; triage decision; remediation ticket/reference; retest evidence
- limitations, skipped checks and errors

Suggested directory layout:
```
security/
  scans/YYYY-MM-DD/<scan-id>/
    metadata.json
    raw-report.json
    findings.csv
    SHA256SUMS
    remediation-log.md
```
Keep raw reports private by default. Commit only sanitized templates, aggregate status and non-sensitive evidence to public repositories.

## 10. Acceptance criteria
The module may advance from DOCUMENTED to IMPLEMENTED only when:
- a supported test host is explicitly authorized;
- pinned Vuls and/or Trivy versions are recorded;
- a scan completes and its exit status and raw output are preserved;
- advisory database freshness and scan limitations are documented;
- at least one finding is manually checked or a clean scan's coverage limitations are reviewed;
- evidence hashes are verified;
- no unauthorized target, secret or personal data is exposed.

A successful installation alone is not a successful security assessment. No scan has been run as part of this documentation commit.

## 11. Current decision
**Decision:** APPROVE DOCUMENTATION / HOLD OPERATIONAL ROLLOUT.  
**Implementation status:** DOCUMENTED. Vuls/Trivy installation, host scan, container scan, repository alert configuration and remediation are NOT YET VERIFIED.  
**Next safe step:** conduct a local, read-only pilot on an owned disposable Linux environment, then record evidence before expanding scope.

## 12. Upstream references
- Vuls: https://vuls.io/
- Vuls source: https://github.com/future-architect/vuls
- Vuls documentation: https://vuls.io/docs/en/
- Trivy: https://github.com/aquasecurity/trivy
- GitHub Dependabot: https://docs.github.com/code-security/dependabot
- NVD: https://nvd.nist.gov/

---
This document defines a proposed process. It does not assert that PUI89 products, production infrastructure, robots, vehicles or endpoints have been scanned or secured.
