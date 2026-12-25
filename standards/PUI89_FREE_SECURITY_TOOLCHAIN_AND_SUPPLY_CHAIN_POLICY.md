# PUI89 360° Engineering — Free Security Toolchain & Supply-Chain Policy

**Document ID:** PUI89-360-SEC-001  
**Status:** PROPOSED. Tools listed are candidates, not approved dependencies or evidence of a completed scan.  
**Cost rule:** $0 licence, $0 API, $0 hosted runner, $0 paid cloud/GPU and no metered CI. A free tool that requires paid infrastructure is not an approved default.

## 1. Safest operating model

1. Prefer local/offline, read-only inspection and reproducible reports.
2. Do not install a scanner or package directly into a product runtime. Run tools in an isolated analysis environment.
3. Verify official project source, release provenance, version, checksum/signature where published, license and known vulnerabilities before use.
4. Pin exact versions for repeatability; review updates deliberately rather than blindly auto-upgrading.
5. Generate an SBOM before release and whenever dependencies materially change.
6. Scan source, dependencies, containers and configuration as applicable; triage findings rather than treating scanner output as proof.
7. Never upload private source, secrets, personal data, proprietary datasets or model weights to a third-party scanner without explicit rights and approval.
8. No GitHub Actions, hosted CI, Codespaces, paid API or external compute is authorised by this policy. Run manually/local-first; record when a check was not run.
9. Keep a tool register: name, official source, version, license, checksum/signature, date acquired, purpose, data sent, result and reviewer.
10. If a tool cannot run within the free/local resource budget, mark NOT RUN; do not substitute a weaker check and call it equivalent.

## 2. Candidate zero-cost tool layers

| Layer | Candidate | Intended use | Guardrail |
|---|---|---|---|
| Threat modelling | OWASP Threat Dragon | Draw data flows, trust boundaries and threat scenarios. | Human review still required; a diagram is not a completed threat analysis. |
| SBOM generation | Syft or cdxgen; CycloneDX output | Inventory software components and versions. | Check ecosystem coverage and generated SBOM completeness. |
| Vulnerability scanning | OSV-Scanner; Trivy; Grype | Identify known vulnerable dependencies/images/filesystems. | Findings require reachability/context triage; clean scan is not proof of safety. |
| Secret detection | Gitleaks | Detect likely secrets in repository history/current tree. | Rotate exposed credentials; scan cannot guarantee all secrets are found. |
| Static analysis | Semgrep Community Edition and language-native linters | Find selected source-code patterns and defects. | Ruleset coverage is limited; document enabled rules and false negatives. |
| Dependency monitoring | OWASP Dependency-Track (optional self-hosted) | Track SBOMs and vulnerability changes across releases. | Defer if local hosting cost/maintenance is not justified; never assume free hosting. |
| Supply-chain posture | OpenSSF Scorecard | Review public repository security practices. | Score is a signal, not certification; public repo visibility may be required. |

Official project/documentation starting points:
- OWASP Threat Dragon: https://owasp.org/www-project-threat-dragon/
- Syft: https://github.com/anchore/syft
- cdxgen: https://github.com/CycloneDX/cdxgen
- OSV-Scanner: https://github.com/google/osv-scanner
- Trivy: https://github.com/aquasecurity/trivy
- Grype: https://github.com/anchore/grype
- Gitleaks: https://github.com/gitleaks/gitleaks
- Semgrep: https://github.com/semgrep/semgrep
- OWASP Dependency-Track: https://owasp.org/projects/dependency-track
- OpenSSF Scorecard: https://github.com/ossf/scorecard

## 3. Minimum manual release review

Before any code, model, firmware, dataset or hardware dependency is accepted:

- [ ] Source is the official upstream or a documented, trusted mirror.
- [ ] Exact version, release date and maintainer/repository identity recorded.
- [ ] License permits intended use, including commercial use where relevant.
- [ ] Dataset/model rights separately permit AI training and intended commercial use.
- [ ] Hash/signature verified where upstream provides a trustworthy reference.
- [ ] SBOM generated or a documented reason explains why not applicable.
- [ ] Vulnerability scan run and findings triaged; critical/high findings have a disposition and owner.
- [ ] Secret scan run; any exposed credential rotated and exposure assessed.
- [ ] Threat model and data-flow impact reviewed.
- [ ] Privacy, retention, deletion and outbound-data behaviour checked.
- [ ] No prohibited China-origin/China-controlled hardware, sensors, robotics, compute, AI models/weights, cloud, infrastructure or platform dependencies are introduced under PUI89 policy.
- [ ] No unapproved Actions/CI, paid API, hosted runner, metered compute or external data upload occurred.
- [ ] Raw reports, versions, timestamps and SHA-256 are retained.

Any unknown provenance, unclear rights, prohibited dependency, unresolved critical vulnerability, exposed secret, unsafe data flow or privacy breach = QUARANTINE / HOLD.

## 4. Vulnerability response

- Record affected component, version, advisory/CVE/OSV identifier, severity, exploitability context, exposure, fix availability and affected PUI89 artifacts.
- Prioritise actively exploited vulnerabilities and reachable critical attack paths; severity score alone is insufficient.
- Do not auto-merge dependency updates. Review release notes, license, provenance, compatibility and regression evidence.
- If no safe fix exists, isolate/disable the affected feature, document compensating controls and obtain explicit risk-owner approval. If the risk is safety-critical or cannot be contained, do not release.
- Re-scan after remediation and preserve before/after reports.

## 5. Data and model supply-chain boundary

- Public availability does not equal permission to train or commercialise.
- Approve data at file level: provenance, rights, privacy, SHA-256 and transformation history.
- Treat model weights, tokenizers, adapters, code, datasets and inference services as separate components with separate origins and licenses.
- No AI-generated pseudo-labels, human annotation or manual correction for PUI89 research ground truth.
- Predictions from a model are not ground truth and must not be used to validate that same model.
- Quarantine unknown or disputed items; do not train first and investigate rights later.

## 6. Evidence language

Use exactly:
- **DISCOVERED:** candidate identified; no approval implied.
- **SCREENED:** source/license/security review performed; record the scope.
- **APPROVED:** authorised for a named use and version.
- **IMPLEMENTED:** integrated into a branch or controlled environment.
- **SCANNED:** named tool/version completed on named artifact/date.
- **TESTED:** a defined test procedure executed with retained results.
- **VERIFIED:** approved acceptance criteria passed.
- **NOT RUN / NOT VERIFIED:** no evidence of execution or pass.

A tool name in this policy does not mean it has been installed, executed or passed.

## 7. Reference basis

- NIST SP 800-204D recommends trusted OSS sources, source/signature verification, vulnerability scanning and SBOM/dependency scanning as supply-chain controls: https://csrc.nist.gov/pubs/sp/800/204/d/final
- OWASP Dependency-Track describes SBOM-based component inventory, vulnerability analysis and policy governance: https://owasp.org/projects/dependency-track
- OWASP DevSecOps SCA guidance lists open-source options including cdxgen, Grype, OSV-Scanner, Dependency-Check and Trivy: https://owasp.github.io/DevSecOpsGuideline/2-Process/2-3-Build/2-3-2-Software-Composition-Analysis/2-3-2-1-Software-Composition-Analysis/

References guide the process; they do not constitute certification or a security guarantee.

**Current state:** PROPOSED. No tools have been installed or run as part of authoring this document.
