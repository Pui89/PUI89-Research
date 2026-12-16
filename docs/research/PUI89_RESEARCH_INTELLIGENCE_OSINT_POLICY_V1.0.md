# PUI89 Research Intelligence and OSINT Policy v1.0

**Status:** PROPOSED — documentation committed on an isolated branch; not yet approved, installed, or operationally tested.  
**Date:** 2026-12-16  
**Owner:** PUI89  
**Scope:** Research support for the six PUI89 product programmes and the 12-topic research portfolio.

## 1. Purpose

Establish a low-cost, local-first workflow for discovering and verifying public technical information, datasets, model documentation, standards, public corporate disclosures, and geospatial/environmental evidence.

OSINT is a research-support capability. It is not a seventh PUI89 product, a new Shared AI Core, a people-search service, or an autonomous decision-maker.

## 2. Initial use cases

| Workstream | Permitted research use |
|---|---|
| AI/model intelligence | Discover public model cards, papers, licenses, benchmarks, release notes, and repository provenance. |
| Dataset intelligence | Discover dataset landing pages and documentation; record access terms, commercial-use rights, AI-training rights, privacy constraints, and provenance. |
| Robotics and engineering | Track public standards, component documentation, simulation tools, sensor specifications, and safety advisories. |
| GEOINT | Analyze public environmental, terrain, land-cover, weather, and infrastructure datasets relevant to product environments. |
| Public FININT | Review public company filings, published procurement notices, grants, market reports, and institutional financial disclosures. No personal financial profiling. |
| Evidence management | Preserve source URL, publisher, retrieval date, license snapshot, SHA-256 for downloaded artifacts, and independent corroboration. |

## 3. Tool status and selection

### Candidate A — OsintHunter

Repository: https://github.com/letox4/OsintHunter

A third-party directory describes a local desktop application with 49 modules and 400+ sites, with several workflows that do not require API keys. These are third-party claims, not PUI89 verification. The separate claim of 3,000+ sources and the complete advertised forensic/GEOINT/FININT feature set are **NOT YET VERIFIED**.

**Decision: SCREENING / HOLD.** Do not install or execute a downloaded binary until source, release integrity, dependency licenses, security posture, network behavior, data storage, and module-level permissions have been reviewed.

### Candidate B — OpenOSINT

Repository: https://github.com/OpenOSINT/OpenOSINT

The public repository documents passive-by-default tools for DNS, RDAP/WHOIS, public-source searches, and related checks. Some optional tools require API keys or external services; some commands can touch target systems or disclose queries to third parties.

**Decision: SCREENING.** If evaluated, keep passive functions only; disable active scanning, scraping, breach lookups, and paid/API-dependent integrations by default.

Neither candidate is approved as a PUI89 dependency at this stage.

## 4. Zero-cost and local-first requirements

1. Prefer open-source software with a clear OSI-approved license and reproducible source.
2. No paid API, paid cloud, paid database, subscription, or purchase.
3. No account or API key may be assumed unnecessary merely because the application advertises a no-key mode.
4. Prefer local processing and local evidence storage. Document every outbound network request.
5. No background agents, scheduled scans, telemetry, or automatic uploads without explicit approval.
6. Do not add a new runtime dependency to Shared AI Core merely to perform research discovery.
7. No China-origin or China-controlled hardware, model/weight, cloud/compute, infrastructure, or platform dependency under the existing PUI89 restrictions.
8. No unapproved GitHub Actions, workflow runs, deployments, merges, or changes to protected/default branches.

## 5. Collection boundaries

Allowed:
- Public technical documentation, public datasets, public model repositories, academic publications, public standards, public environmental/geospatial datasets, and public institutional/company disclosures.
- Passive queries to public registries and documentation sites where permitted by their terms.
- Research about organizations, products, technologies, and infrastructure within a documented legitimate research scope.

Prohibited:
- Doxxing, stalking, harassment, identity resolution of private persons, or tracking a person's movements.
- Credential theft, account access attempts, bypassing access controls, exploiting vulnerabilities, or unauthorized active scanning.
- Collecting, purchasing, or processing leaked credentials, private messages, non-public financial records, or breach dumps.
- Inferring sensitive personal traits or building personal dossiers.
- Circumventing robots.txt, paywalls, rate limits, authentication, or platform restrictions.
- Treating public availability as permission for unrestricted reuse.

## 6. Dataset and evidence rights gate

A discovered dataset or media item is not approved for training until the existing PUI89 intake policy is satisfied.

Required fields:
- Source URL and publisher/creator.
- Retrieval date and exact version/release.
- License text or written permission evidence.
- Explicit commercial-use permission.
- Explicit AI-training permission.
- Privacy/consent and personal-data review.
- Provenance and any redistribution restrictions.
- SHA-256 for each downloaded file.
- Quarantine and security scan result.
- Decision: APPROVED, CONDITIONAL/HOLD, or REJECT.

Unknown or ambiguous rights mean **HOLD**. Do not infer training rights from free access, public visibility, or an open-source code license.

## 7. Evidence record

Use one record per source or downloaded artifact:

| Field | Required value |
|---|---|
| Evidence ID | Stable unique identifier |
| Research question | Product/topic and intended use |
| Source | Canonical URL and publisher |
| Retrieved | UTC timestamp |
| Artifact | Filename/version or NOT DOWNLOADED |
| SHA-256 | Hash or NOT GENERATED |
| License | Exact license/permission reference or UNKNOWN |
| Commercial use | PASS / HOLD / REJECT |
| AI training | PASS / HOLD / REJECT |
| Privacy | PASS / HOLD / REJECT |
| Corroboration | Independent source(s) or NOT CHECKED |
| Decision | DISCOVERED / SCREENED / APPROVED / REJECTED |
| Notes | Limitations, query footprint, and reviewer |

A search result is not a downloaded dataset. A download is not rights approval. A rights approval is not model training. Never mark an unperformed stage complete.

## 8. Operational workflow

1. Define a product-linked research question and permitted scope.
2. Discover candidate sources using ordinary public search or an approved local tool.
3. Screen publisher, relevance, date, provenance, and source reliability.
4. Review tool license, dependencies, release signatures/hashes, permissions, and network behavior before installation.
5. Download only where lawful and permitted; quarantine files.
6. Verify SHA-256 and file safety.
7. Complete commercial-use, AI-training, privacy, and provenance gates.
8. Record independent corroboration and known uncertainty.
9. Pass approved datasets to the existing PUI89 intake pipeline; do not create a parallel training pipeline.
10. Archive the evidence record and stop searching when the documented coverage threshold is met.

## 9. Acceptance tests before any tool approval

- [ ] License and all bundled dependency licenses reviewed.
- [ ] Release provenance and SHA-256 verified.
- [ ] Static security/dependency review completed.
- [ ] Local storage location and data-retention behavior documented.
- [ ] Outbound network destinations and request behavior documented.
- [ ] API-key, paid-service, telemetry, and account requirements documented.
- [ ] Passive-only configuration verified.
- [ ] No private-person targeting or breach-data workflows enabled.
- [ ] Small test performed only against owned or explicitly authorized research assets.
- [ ] Evidence export reviewed for provenance and reproducibility.
- [ ] Zero-cost operation confirmed.
- [ ] Independent review completed.

Until all required checks pass, status remains **SCREENED / HOLD** or **NOT YET VERIFIED**.

## 10. Integration boundary

This capability sits beside PUI89 Research Operations as a discovery and evidence-management workflow.

It may provide verified source records to:
- the global dataset candidate register;
- the existing dataset/media intake and rights-verification pipeline;
- AI model and engineering technology evaluation;
- the six-product, 12-topic research planning process.

It does not supply ground-truth labels. AI-generated findings are not ground truth. It does not alter the no-human-annotation/no-pseudo-label policy. Any labels used in PUI89 experiments must continue to come from approved deterministic, synthetic, simulator, physics, geometry, sensor-measurement, or metadata sources under the existing research policy.

## 11. Current implementation state

| Item | State |
|---|---|
| Policy document | DOCUMENTED on feature branch |
| OsintHunter source/release audit | NOT YET VERIFIED |
| OpenOSINT source/release audit | NOT YET VERIFIED |
| Tool installed | NO |
| Tool executed | NO |
| Security tests | NOT RUN |
| Dataset downloaded through OSINT | NO |
| Training or product integration | NO |
| Default branch updated | NO |
| Pull request / merge | NOT CREATED |

## 12. References

- OsintHunter: https://github.com/letox4/OsintHunter
- OpenOSINT: https://github.com/OpenOSINT/OpenOSINT
- PUI89 dataset/media rights and intake policy: `docs/GLOBAL_REAL_WORLD_MEDIA_INTAKE_AND_AI_TRAINING_POLICY_V2.0.md`
- PUI89 research readiness and data standard: `docs/PUI89_Q1_RESEARCH_READINESS_AND_DATA_STANDARD_v1.0.md`

---
**Governance note:** This document records a proposed research workflow. It does not constitute legal advice, tool approval, security certification, dataset approval, or evidence that any software has been installed or tested.
