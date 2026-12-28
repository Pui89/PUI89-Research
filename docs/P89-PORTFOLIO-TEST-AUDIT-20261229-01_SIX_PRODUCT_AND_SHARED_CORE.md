# PUI89 Six-Product Software Test, Validation and Engineering Readiness Audit

**Report ID:** P89-PORTFOLIO-TEST-AUDIT-20261229-01  
**Date:** 29 December 2026  
**Scope:** Six active products, Shared AI Core, latest available CI evidence, source-level review and targeted remediation branches  
**Portfolio rule:** Exactly six active products. Shared AI Core is infrastructure, not a seventh product.  
**Overall disposition:** SOFTWARE EVIDENCE PARTIAL / PORTFOLIO VALIDATION NOT COMPLETE / PHYSICAL BUILD GATES HOLD

## 1. Executive summary

All six product repositories and the Shared AI Core repository were inspected through current repository trees, workflow histories, selected test sources and available job logs.

- Four products have recent passing product-specific software test evidence: AI NOMAD, Sentinel, PUI89 AI Global SUV and AI Step-Through Scooter.
- AI HOME has passing repository hygiene/security checks and selected local checks executed by GPT in the preceding work session, but no current full product unit-suite run was found.
- Coconut Harvest AI's full-test workflow failed during dependency installation before the full suite started. A separate targeted inspection regression workflow subsequently passed 13 tests on Python 3.11 and 13 tests on Python 3.12 after dependency constraints were corrected on a GPT branch.
- Shared AI Core has historical unit-test and security-monitor workflow failures. The failed job logs could not be retrieved, so their precise failure causes remain unconfirmed. A source-level timezone-validation defect was found and a regression fix was committed to a separate branch; it has not been rerun.
- None of these software results establishes physical safety, field performance, regulatory conformity, commercial readiness or safe unattended operation.

**Execution distinction:** The counts below are from retrieved GitHub Actions logs, not a claim that GPT re-executed every repository's full suite locally in this turn. GPT did execute selected AI HOME local checks in the preceding work session: 14 dashboard decision-logic checks, 1 CAD envelope STEP round-trip check and 6 safety-gate checks. GPT also ran 8 post-change static consistency assertions across the remediation branches; all 8 passed, but these are not product unit tests. A local clone attempt failed because the execution environment could not resolve github.com, so a full local portfolio rerun was not possible. No new full-suite Actions runs were intentionally dispatched.

## 2. Six active product results

| Product | Retrieved CI evidence | Result | Coverage / limitations |
|---|---|---|---|
| AI HOME — AI-Home-Safety-Robot | Quality audit 52373479349; security audit 52373479426 | Repository audit PASS with 2 warnings; security PASS | Hygiene/security audit only, not the full unit suite. Tests exist for indoor perception, invalid action boundaries, safety gate, HF adapter and Shared Core mapping. Prior GPT local checks: 14 + 1 + 6 passed. Physical safety and assembly remain unverified. |
| AI NOMAD — AI-Mobile-Assistant-Robot | HOMEGUARD CI 52373516151; job 161995539665 | 81 tests + 13 subtests PASS | Seed-89 synthetic side-by-side simulation produced an artifact. The simulator explicitly is not a physics simulator and does not test perception, owner identification, localization, mapping or route planning. |
| Sentinel — PUI89-All-Terrain-Inspection-Robot | Python test run 52373924977; jobs 161996980132 (3.11), 161996980453 (3.10), 161996980542 (3.12) | 453 tests PASS on each Python version | Software suite only. Distribution metadata and benchmark fixture had an unrelated narcotics-screening identity; corrected on a separate GPT branch, not yet fully rerun. |
| PUI89 AI Global SUV — PUI89-AI-Global-SUV | Quality/Shared Core run 52334841092; job 161862885041 | 78 tests PASS | Includes synthetic HEV energy, thermal, safety and vehicle-intelligence logic. No vehicle, road, braking, flood or wading validation. |
| AI Step-Through Scooter — AI-Step-Through-Scooter | Quality/Shared Core run 52334855128; job 161862935509 | 17 tests PASS | Unknown surface fails degraded; outputs are advisory-only and contain no vehicle control fields. No physical scooter, rider, road or flood validation. |
| Coconut Harvest AI — Coconut-Harvest-AI | Full test job 52373182979; targeted runs 52375059906 and 52375059992 | Full suite BLOCKED at dependency installation. Targeted regression: 13 tests PASS on Python 3.11 and 13 tests PASS on Python 3.12 | Full suite was not reached. Targeted tests do not replace the full Coconut suite, harvesting simulation, reach/stability validation or hardware tests. |

### Evidence links

- AI HOME quality audit: https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52373479349
- AI NOMAD CI: https://github.com/Pui89/AI-Mobile-Assistant-Robot/actions/runs/52373516151
- Sentinel Python matrix: https://github.com/Pui89/PUI89-All-Terrain-Inspection-Robot/actions/runs/52373924977
- SUV contract/quality: https://github.com/Pui89/PUI89-AI-Global-SUV/actions/runs/52334841092
- Scooter contract/quality: https://github.com/Pui89/AI-Step-Through-Scooter/actions/runs/52334855128
- Coconut full-test failure: https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52373182979
- Coconut targeted tests after dependency correction: https://github.com/Pui89/Coconut-Harvest-AI/actions/runs/52375059992

## 3. Shared AI Core status

Repository: Pui89/PUI89-Shared-AI-Core

Historical failures:
- Unit-test workflow 49878880677 — failed.
- Common contract checks 50047831629 — failed.
- Repository security monitor 50250572659 — failed.
- Multiple security-monitor runs on 17–18 December also concluded failure.

The job-log endpoint returned a storage 404 for inspected failed jobs. This report does not invent a cause or claim a successful rerun.

Source-level finding:
- tools/validate_common_contracts.py parsed date-time values but did not reject timezone-naive timestamps.
- The parallel tools/validate_contract.py implementation already required timezone information, so the two validators had inconsistent strictness.

Remediation on a separate branch:
- Added timezone-offset enforcement to the common-contract validator.
- Added a regression test for a timezone-naive Observation timestamp.
- Status: NOT YET RERUN.

## 4. GPT implementation and remediation branches

No changes were made to any product's main branch. Changes are isolated for review.

| Repository | Branch | Changes |
|---|---|---|
| AI HOME | gpt/ai-home-first-prototype-factory-pack-20261229 | Added the first-prototype factory RFQ draft and engineering/test audit report. |
| Coconut Harvest AI | gpt/fix-transformers-hub-constraint-20261229 | Aligned transformers minimum version and huggingface-hub range in pyproject.toml and requirements.txt to address the exact pip resolver conflict. |
| Sentinel | gpt/fix-sentinel-package-identity-20261229 | Corrected distribution identity/description and benchmark fixture project identity. |
| AI NOMAD | gpt/align-shield-matrix-six-active-products-20261229 | Replaced obsolete SHIELD product matrix rows with the six active products and changed the regression test to assert the exact portfolio and reject obsolete products. |
| Shared AI Core | gpt/fix-contract-validator-timezone-20261229 | Required timezone offsets for date-time fields and added a regression test. |

Targeted workflows observed after branch pushes:
- Coconut 52375059906 — standard-library syntax/preflight PASS.
- Coconut 52375059992 — inspection regression 13 tests PASS on Python 3.11 and 13 tests PASS on Python 3.12.
- Sentinel 52375078314 — standard-library preflight PASS; not a rerun of the 453-test suite.
- Sentinel 52375077963 — repository hygiene PASS; not a product test suite.
- NOMAD 52375256717 — repository hygiene/security baseline PASS; not a rerun of the 81-test suite.

The branch changes have not been merged. Hygiene/preflight success is not a full product test pass.

## 5. Cross-product findings and gaps

### AI HOME
- Available Rev X1 STEP is an outer-envelope reference solid, not a complete assembly.
- Historical R05 native source assembly was not present in the inspected default-branch tree.
- Master BOM contains ten subsystem placeholders marked HOLD, not a verified component BOM.
- Payload, drive, battery, exact sensors/compute, stopping distance and numeric acceptance limits remain open.
- Physical privacy shutter/capture inhibit and hardware E-stop/motor inhibit remain unverified.

### AI NOMAD
- Side-by-side scenarios are deterministic policy tests, not physics or dynamics.
- Owner tracking, localization, mapping, route planning, perception accuracy and real luggage-handling performance are not established by the 81 + 13 test result.
- SHIELD portfolio matrix was stale and included inactive Flood Rescue, screening, generic car and generic motorcycle entries. The correction branch now maps exactly six active products.

### Sentinel
- 453 tests passed in each of Python 3.10, 3.11 and 3.12.
- Distribution metadata previously identified the product as a narcotics-screening robot. Corrected in the GPT branch; correction still needs a normal full CI review.
- Sensor quality and software navigation boundaries are not physical terrain, slope, ingress, stability or field tests.

### PUI89 AI Global SUV
- HEV and thermal outputs are explicitly synthetic.
- Unknown water is treated as do-not-enter / human-driver-only; no water-wading or passability certificate follows from simulation.
- No road, braking, crash, flood or vehicle integration tests were performed.

### AI Step-Through Scooter
- Software risk logic rejects unknown surfaces and avoids throttle/brake/steering/ignition outputs.
- This does not establish mild-hybrid powertrain performance, braking, stability, water protection or rider safety.

### Coconut Harvest AI
- Dependency resolver conflict blocked the full test job before tests started.
- Corrected dependency constraints are on a separate branch; targeted inspection tests pass on two Python versions.
- No evidence yet establishes boom reach, load chart, stability, cutter guarding, exclusion-zone integrity, wind limits or orchard operation.

## 6. Required next test plan — zero omissions

1. Re-run all six full software suites from exact branch commits after remediation; capture commit SHA, runtime, dependency resolution, full test count, skipped/xfail count, logs and artifacts.
2. Shared AI Core: run complete python3 -m unittest discover -s tests -v and compileall; investigate every failure before product integrations are marked conformant.
3. AI HOME: run the full listed test set, not only repository audit; verify camera shutter state, capture-inhibit, stale sensor, privacy, power-fault and recovery contract tests. Do not claim hardware coverage.
4. AI NOMAD: verify separate luggage handling, travel/side-by-side, thermal, navigation and recovery suites. Do not label synthetic policy tests as physics.
5. Sentinel: rerun 453-test suite after package identity correction; review sensor quality, terrain simulation, mobility and report validator; retain per-version results.
6. SUV: run all 78 tests on the approved branch; add coverage mapping for petrol-primary Full HEV, electric assist, RWD + E-AWD, flood battery protection and 700 mm wading as requirements, not assumed capabilities.
7. Scooter: rerun all 17 tests; add explicit mild-hybrid petrol-primary, braking, rider-control, stability and 20 cm water-exposure test plans.
8. Coconut: rerun full test suite after dependency correction; add reach/load/stability, wind, exclusion-zone, cutter and manual-recovery simulation/bench test gates.
9. Cross-product contracts: verify all six adapters against one pinned Shared AI Core contract version/schema set; check provenance, origin, uncertainty, fail-closed behaviour, authority and recovery.
10. Physical verification: separately plan and approve component, bench, assembled prototype, environmental and supervised field tests. Software PASS never substitutes for these gates.

## 7. AI HOME factory document status

The existing factory package was extended rather than replaced. The current RFQ is a draft request for a technical/commercial proposal for one integrated prototype from one accountable prime contractor.

- AI HOME First Prototype Factory RFQ — Draft V0.1: https://github.com/Pui89/AI-Home-Safety-Robot/blob/gpt/ai-home-first-prototype-factory-pack-20261229/docs/P89-HOME-RFQ-EVT-001_FACTORY_REQUEST_FOR_QUOTATION_DRAFT_V0.1.md
- AI HOME Engineering Audit and Test Report: https://github.com/Pui89/AI-Home-Safety-Robot/blob/gpt/ai-home-first-prototype-factory-pack-20261229/docs/P89-HOME-AUDIT-20261229-01_ENGINEERING_AND_TEST_REPORT.md

The RFQ requires process-based cost optimisation without reducing production-intent material, component quality, structural integrity or safety. It requires complete Non-China ownership and supply-chain evidence, itemised BOM and quotations, measurable test limits, and explicit PUI89 gate approvals.

No factory has been contacted. No RFQ has been issued. No purchasing, deposit, fabrication, assembly, energisation or movement testing is authorised.

## 8. Final disposition

- Six product repositories inspected: 6/6.
- Shared AI Core inspected: 1/1.
- Four products have recent passing product-specific CI suites.
- AI HOME full suite remains unverified.
- Coconut full suite was blocked by dependency resolution; targeted subset passed after the fix branch.
- Shared AI Core historical unit/security failures remain unresolved pending a retrievable run.
- Five remediation branches created/updated; none merged to main.
- No physical prototype or product safety validation is claimed.

**Portfolio status: SOFTWARE TEST EVIDENCE PARTIAL; FULL PORTFOLIO VALIDATION NOT COMPLETE; AI HOME FACTORY BUILD READINESS HOLD.**
