# PUI89 Master Execution Registry — 2 January 2027

**Registry ID:** PUI89-MER-20270102  
**Revision:** 0.1 — verified baseline snapshot  
**Authority:** Founder — PUI89  
**Portfolio:** Five flagship products + canonical 12-topic research portfolio  
**Control status:** ACTIVE EXECUTION REGISTER — NOT A RELEASE OR COMPLETION CERTIFICATE

> This registry is the cross-portfolio execution control plane. Product-specific specifications, the AI HOME function master, and the canonical research registry remain authoritative for their respective requirements. This file does not supersede them. A state changes only when its evidence is added and independently checked.

## 1. Evidence and state rules

Every task uses exactly one current state:

- **PASS** — implementation and acceptance test actually passed with traceable evidence.
- **CLOSED** — task is complete and closure evidence is recorded; not necessarily a product release.
- **EXTERNAL DEPENDENCY** — requires a supplier, laboratory, authority, physical prototype, rights-holder, journal or other external party.
- **FOUNDER ACTION REQUIRED** — requires an explicit Founder decision, approval or source material only the Founder can authorize.
- **BLOCKED** — authorized internal work remains blocked by missing source, tool access, dependency, or unresolved technical input.

Do not infer PASS from a document existing, a workflow being defined, a test file existing, a synthetic smoke test, or a third-party result. Synthetic results are not physical evidence. Do not mark EVT, DVT, PVT, certification, manufacturing release, journal acceptance, or product readiness without the corresponding evidence.

## 2. Verified repository baseline

| Workstream | Repository / controlled ref | Snapshot |
|---|---|---|
| AI HOME | [AI-Home-Safety-Robot](https://github.com/Pui89/AI-Home-Safety-Robot/tree/engineering/ai-home-master-execution-20270102) | Branch `engineering/ai-home-master-execution-20270102`, HEAD `3908534d4a15c0410d8dc587d2bf7f7810c751cf` |
| NOMAD | [AI-Mobile-Assistant-Robot](https://github.com/Pui89/AI-Mobile-Assistant-Robot) | `main` HEAD `8f7a1892665fc48097c0ae9b21d283fcc2ea3204` |
| Sentinel | [PUI89-All-Terrain-Inspection-Robot](https://github.com/Pui89/PUI89-All-Terrain-Inspection-Robot) | `main` HEAD `7d2b4f5f74870f8d13fc13f766d836aed8cbfdf7` |
| Global SUV | [PUI89-AI-Global-SUV](https://github.com/Pui89/PUI89-AI-Global-SUV) | `main` HEAD `787a8494176ac90f39b33ada9a9441d38282e93f` |
| Scooter | [AI-Step-Through-Scooter](https://github.com/Pui89/AI-Step-Through-Scooter) | `main` HEAD `69805c65485312631421c953c4083265ccae0df3` |
| Research | [PUI89-Research](https://github.com/Pui89/PUI89-Research) | `main` HEAD `eea453544e828f90f5f1ff255e0811da2e31003b` |
| Coconut (separate DOA-related project) | [Coconut-Harvest-AI](https://github.com/Pui89/Coconut-Harvest-AI) | Separate from the five flagship factory-led products; no product-scope merge is authorized. |

## 3. Five flagship product execution status

| Product | Verified repository evidence | Current state | Principal blockers / closure evidence |
|---|---|---|---|
| **AI HOME — AIH-X1-001** | [95-function coverage register](https://github.com/Pui89/AI-Home-Safety-Robot/blob/engineering/ai-home-master-execution-20270102/engineering/one-person-build/AI_HOME_MASTER_95_FUNCTION_COVERAGE_REGISTER.csv); [13-gate matrix](https://github.com/Pui89/AI-Home-Safety-Robot/blob/engineering/ai-home-master-execution-20270102/engineering/one-person-build/AI_HOME_INTEGRATED_RELEASE_GATE_MATRIX.csv); [BOM](https://github.com/Pui89/AI-Home-Safety-Robot/blob/engineering/ai-home-master-execution-20270102/engineering/one-person-build/MASTER_BOM.csv) | **BLOCKED** | Exact 135-function reconciliation is not possible until Legacy 40 is recovered. All 95 New rows are unique, but all 95 are `NOT_VERIFIED`, all 95 tests are `NOT_RUN`, with zero test-procedure references and zero evidence references. No function is verified implemented. Gate states: G01/G02 `PARTIAL_REFERENCE_ONLY`; G03/G12 `NOT_RUN`; G04/G05/G06/G07/G13 `HOLD`; G08 `PARTIAL_PUBLIC_CANDIDATE_ONLY`; G09/G11 `PARTIAL_REQUIREMENTS_ONLY`; G10 `PARTIAL_PLAN_ONLY`. No gate is PASS. Architecture A remains the development candidate: two powered fixed wheels + two passive casters; Architecture B remains comparison/backup. Four wheel positions remain mandatory. Native master assembly, exact component inputs, approved BOM/COO, clearance, electrical safety and physical EVT evidence remain open. |
| **NOMAD** | [CAD input closure register](https://github.com/Pui89/AI-Mobile-Assistant-Robot/blob/main/cad/production-input-closure/CAD_INPUT_CLOSURE_REGISTER.csv); [README](https://github.com/Pui89/AI-Mobile-Assistant-Robot/blob/main/README.md) | **BLOCKED** | 9/9 CAD input rows are `HOLD`. Product README explicitly says gate evidence and physical implementation are not yet verified. Exact dimensions, four-wheel drive/steering interfaces, motor/brake, battery/BMS, compute/sensor, enclosure, wiring and manufacturing inputs need controlled evidence. |
| **Sentinel** | [CAD input closure register](https://github.com/Pui89/PUI89-All-Terrain-Inspection-Robot/blob/main/cad/production-input-closure/CAD_INPUT_CLOSURE_REGISTER.csv); [README](https://github.com/Pui89/PUI89-All-Terrain-Inspection-Robot/blob/main/README.md) | **BLOCKED** | 9/9 CAD input rows are `HOLD`. README says requirements are documented, but no physical robot, validated gait, sensor suite, terrain traversal or field validation is established. Mission envelope, joint/actuator data, mass/CG, contact model, power, sensors, E-stop and materials remain open. |
| **Global SUV** | [CAD input closure register](https://github.com/Pui89/PUI89-AI-Global-SUV/blob/main/cad/production-input-closure/CAD_INPUT_CLOSURE_REGISTER.csv); [master design specification](https://github.com/Pui89/PUI89-AI-Global-SUV/blob/main/docs/MASTER_ENGINEERING_SPEC_V2.md) | **BLOCKED** | 8/8 CAD input rows are `HOLD`. Vehicle make/model/trim and permitted interfaces, compute/sensor exact models, isolated power, harness, driver interface, cybersecurity and environmental qualification require evidence. No road/wading/vehicle validation is claimed. |
| **Scooter** | [CAD input closure register](https://github.com/Pui89/AI-Step-Through-Scooter/blob/main/cad/production-input-closure/CAD_INPUT_CLOSURE_REGISTER.csv); [README](https://github.com/Pui89/AI-Step-Through-Scooter/blob/main/README.md) | **BLOCKED** | 9/9 CAD input rows are `HOLD`. Vehicle category/markets, frame geometry, engine/transmission, mild-hybrid assist, battery/BMS, braking/stability, fuel/thermal safety, materials and road validation require controlled evidence. No roadworthiness or flood capability is claimed. |

## 4. AI HOME — exact 135-function scope

**Scope invariant:** 95 New + 40 Legacy = 135 unique functions.

- The current development branch contains the authoritative MFR-001 through MFR-095 New-function register and a matching 95-row coverage CSV.
- Static CSV audit: 95 data rows; 95 unique IDs; 95 `NOT_VERIFIED`; 95 `NOT_RUN`; 0 non-empty test-procedure references; 0 non-empty evidence references.
- The Legacy 40 register has not been located in the inspected AI HOME branch tree, GitHub code-search results, or Library search results. A saved execution prompt confirms the 95+40 scope but is not the 40-function source register.
- Existing blocker: [Issue #210 — recover and reconcile authoritative Legacy 40](https://github.com/Pui89/AI-Home-Safety-Robot/issues/210) remains OPEN.
- Do not create placeholder Legacy IDs or invent function names, acceptance criteria, or tests. Preserve all 95 MFR source fields.
- Closure requires original source/provenance for all 40, then a one-to-one 135-row register and evidence-linked implementation/test status for every row.

**Current state:** **BLOCKED** — exact 135 scope cannot be certified until Legacy 40 source recovery is complete.

## 5. Research — canonical 12 topics

The controlling source is [PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md](https://github.com/Pui89/PUI89-Research/blob/main/docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md). The IDs and titles below are copied from that registry; no legacy paper title supersedes it.

| ID | Canonical working title | Product owner in canonical registry | Current execution state |
|---|---|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations | Coconut Harvest AI | **BLOCKED** — working draft exists; canonical experiment not verified |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | Coconut Harvest AI | **BLOCKED** — working draft exists; canonical experiment not verified |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | Sentinel | **BLOCKED** — working draft exists; simulator, dataset and experiment not verified |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | Sentinel | **BLOCKED** — canonical experiment not verified |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation | AI HOME | **BLOCKED** — canonical experiment not verified |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | AI HOME | **BLOCKED** — canonical experiment not verified |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | AI NOMAD | **BLOCKED** — canonical experiment not verified; patent-overlap review remains HOLD |
| N02 | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | AI NOMAD | **BLOCKED** — canonical experiment not verified; novelty remains HOLD |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | Global SUV | **BLOCKED** — canonical experiment not verified |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | Global SUV | **BLOCKED** — canonical experiment not verified |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | Step-Through Scooter | **BLOCKED** — canonical experiment not verified |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | Step-Through Scooter | **BLOCKED** — canonical experiment not verified |

### Research evidence and controls

- The repository contains the canonical 12-topic registry, 12 experiment YAML specifications, research dossiers, generator/baseline tools, a leakage audit, a five-seed orchestrator and an all-12 GitHub workflow.
- The workflow is configured to validate configurations/dossiers, run selected unit-test groups, and generate five-seed synthetic evidence. The workflow definition is not proof that it has run or passed. No new workflow was dispatched for this audit.
- The repository contains three visible full-paper working drafts: C01, C02 and S01. Each explicitly says it is a working draft and that canonical experiments are not verified. No paper is certified submission-ready.
- A 2 January 2027 Library review package reports 11 REVIEW DRAFT and 1 HOLD, and explicitly says no paper is READY FOR JOURNAL SUBMISSION. Its older `MASTER_STATUS_REGISTER.csv` and `MASTER_TABLE_OF_CONTENTS.pdf` use an obsolete N02 title (“Human-Aware Navigation for a Mobile Luggage Platform”). The current canonical registry, N02 YAML, N02 dossier and N02 manuscript use the thermal-model residual title. Refresh those Library review artifacts from the canonical registry before circulation; do not alter the canonical title to match the obsolete copy.
- Archived legacy synthetic metrics must not be relabelled as canonical results. All 12 canonical experiments remain NOT YET EVALUATED until the current generator, GT, group-disjoint split, leakage audit, SHA-256, baselines, five seeds, ablations, robustness and statistical analysis are actually run and verified.
- Preserve PSP-C03 and all three Founder-designated promotion research projects. They are protected workstreams, not disposable legacy files.
- Coconut Harvest AI remains a separate DOA-related project and is not one of the five flagship factory-led products.

## 6. Cross-portfolio priority and dependency register

| ID | Priority | Work item | State | Closure evidence / next executable action |
|---|---|---|---|---|
| P0-01 | P0 | Recover authoritative AI HOME Legacy 40 | **BLOCKED** | Search repository history, original approved source files and dated backups; record provenance for each of 40. Issue #210 tracks this. If source material exists only outside accessible repositories/Library, Founder must supply or identify that original source. |
| P0-02 | P0 | Preserve and verify MFR-001…095 | **BLOCKED** | Existing 95-row CSV is structurally present; add no PASS until actual implementation, test procedure and evidence exist for each function. |
| P0-03 | P0 | AI HOME drive, E-stop, restart interlock, camera shutter and hardware capture inhibit | **EXTERNAL DEPENDENCY** | Requires approved circuit/mechanical designs, exact parts, independent design review and controlled physical fault-injection tests. |
| P0-04 | P0 | Five product CAD/component input closure | **EXTERNAL DEPENDENCY** | Obtain approved manufacturer datasheets, exact MPNs, controlled CAD, materials, mass, interfaces, COO, manufacturing site, ownership/control and sub-tier provenance. ZCOR-6 applies; unresolved origin/control remains HOLD or exclude. |
| P0-05 | P0 | Dataset rights and provenance | **EXTERNAL DEPENDENCY** | Rights-holder/source evidence, licence scope for commercial AI training, privacy review, source manifest and SHA-256 before ingestion/training. |
| P1-01 | P1 | Local software/config/test execution across repositories | **BLOCKED** | Current connector session provides repository read/write operations but no checked-out local workspace or command runner. Do not claim tests were run. Use an authorized local CPU environment when available; avoid unnecessary Actions due the previously exhausted quota. |
| P1-02 | P1 | Canonical 12-topic synthetic experiments | **BLOCKED** | Execute existing config validator, generator contracts, deterministic Auto-GT, group-disjoint leakage checks, SHA-256, five seeds, baselines, ablations, robustness and statistics; archive exact commands, environment, logs and hashes. |
| P1-03 | P1 | Full manuscripts and journal fit | **BLOCKED** | Align every title to canonical registry; complete real literature/prior-art review; select target journals and verify current scope, page/word limits, quartile, fees and author rules; write results only from verified experiments. |
| P2-01 | P2 | Physical EVT/DVT/PVT and safety verification | **EXTERNAL DEPENDENCY** | Requires authorized prototypes, calibrated fixtures, competent test personnel, approved procedures, actual logs and defect closure. No physical test can be simulated by this registry. |
| P2-02 | P2 | Nine-market compliance preparation | **EXTERNAL DEPENDENCY** | Prepare evidence-backed market assessments for EU, US, UK, Canada, Australia, Japan, South Korea, Singapore and Thailand; confirm applicable standards, test labs, radio/battery/product rules and country-specific approvals. No certification is claimed. |
| P2-03 | P2 | Manufacturing Release and supplier qualification | **EXTERNAL DEPENDENCY** | Factory capability audit, approved drawings/CAD/BOM, supplier quality controls, inspection plans, process validation, traceability and signed release approvals. No RFQ, purchase, supplier contact or fabrication is authorized by this registry. |
| P3-01 | P3 | Single consolidated release package | **BLOCKED** | Assemble only after internal and external gates close; validate manifests, file hashes, editable CAD, drawings, BOM, software, test reports, research outputs and change history. Do not call an interim snapshot the final package. |

## 7. Execution performed for this snapshot

1. Read the current AI HOME branch and the five product/research repository trees and key registers.
2. Parsed the AI HOME 95-function coverage CSV: 95 rows, 95 unique IDs, 95 NOT_VERIFIED, 95 NOT_RUN, no test-procedure refs, no evidence refs.
3. Read all five product CAD input/release-gate registers: NOMAD 9/9 HOLD; Sentinel 9/9 HOLD; SUV 8/8 HOLD; Scooter 9/9 HOLD; AI HOME 13 release gates with no PASS.
4. Checked the canonical 12-topic registry, N02 configuration/dossier/manuscript alignment, current research tooling and workflow definition.
5. Confirmed that Issue #210 is still OPEN.
6. Did not dispatch GitHub Actions, merge branches, delete files, contact suppliers, spend money, purchase parts, initiate fabrication or claim physical verification.

**Execution limitation:** This is a source/repository audit and control-register update. It is not a local code/test run, CAD build, physical test, external compliance review or final engineering release. Test execution remains NOT RUN unless supported by a separate result artifact.

## 8. Existing CI evidence inspected (read-only; no workflow dispatched)

These are existing runs tied to the repository HEAD commits listed in Section 2. They are valid software-test evidence only for the named test suites and commit; they do not close CAD, hardware, product, safety, physical EVT or manufacturing gates.

| Product | Existing run | Observed result | Evidence boundary |
|---|---|---|---|
| NOMAD | [HOMEGUARD CI — 28 Dec 2026](https://github.com/Pui89/AI-Mobile-Assistant-Robot/actions/runs/52373516151) | `81 passed, 13 subtests passed`; the same job also completed the seeded HOMEGUARD simulation command and artifact upload. | Software tests and simulation only; not a physical luggage robot or mobility validation. |
| Sentinel | [Python tests — 28 Dec 2026](https://github.com/Pui89/PUI89-All-Terrain-Inspection-Robot/actions/runs/52373924977) | `453 passed` independently on Python 3.10, 3.11 and 3.12. [Agent unit tests — 30 Dec 2026](https://github.com/Pui89/PUI89-All-Terrain-Inspection-Robot/actions/runs/52725506070): 9 passed on each of Python 3.10, 3.11 and 3.12. | The named repository suites pass; this is not gait, terrain, actuator, E-stop or physical robot validation. |
| Global SUV | [Quality and Shared Core Contract Checks — 26 Dec 2026](https://github.com/Pui89/PUI89-AI-Global-SUV/actions/runs/51985586541) | `Ran 78 tests`; dependency-free unit tests, Python compile and whitespace checks succeeded. | Software/contracts only; not vehicle installation, road testing, HEV validation or vehicle certification. |
| Scooter | [Motorcycle Quality and Shared Core Contract Checks — 26 Dec 2026](https://github.com/Pui89/AI-Step-Through-Scooter/actions/runs/51985595314) | `Ran 17 tests`; scenario JSON validation, dependency-free regression/contract tests and whitespace checks succeeded. | Software/contracts only; not engine/hybrid integration, road testing, flood testing or roadworthiness. |
| AI HOME | [Workflow runs for current development HEAD](https://github.com/Pui89/AI-Home-Safety-Robot/actions) | No workflow runs found for inspected HEAD `3908534d4a15c0410d8dc587d2bf7f7810c751cf`. | No CI pass may be inferred for this branch. |
| Research | [Workflow runs for inspected main HEAD](https://github.com/Pui89/PUI89-Research/actions) | No workflow runs found for inspected HEAD `eea453544e828f90f5f1ff255e0811da2e31003b`. | The all-12 five-seed workflow definition exists, but no run/pass evidence was found for this HEAD. |

Separate read-only project-intelligence reports on 1 January 2027 completed successfully for NOMAD, Sentinel, SUV and Scooter. Those are repository-report jobs, not test suites, and are not counted as test passes.

## 9. Phase 2 implementation log — 2 January 2027

### Research leakage-audit fail-closed correction

- **Repository:** `Pui89/PUI89-Research`
- **Branch:** `execution/phase2-leakage-audit-20270102`
- **Change:** `research_tools/leakage_audit.py` now emits an `empty_dataset` error when `audit_rows([])` is called. An empty manifest can no longer return `passed: true`.
- **Regression test:** `research_tools/test_leakage_audit.py` now includes `test_empty_dataset_fails_closed`, asserting that an empty dataset fails and reports the expected error type.
- **Source blob:** `d4c3312c227fc6742e9e756f751ed4e02cad0b23`
- **Test blob:** `d612a8c99688f726550ef0607e0a0fea8559a653`
- **Diff against main:** 2 files changed; 7 additions; 0 deletions; branch is 2 commits ahead and 0 behind.
- **Read-back verification:** both updated files were fetched from the execution branch and the guard/test assertions were confirmed present.
- **Execution state:** **BLOCKED** for test closure. The new regression test has **NOT RUN** because this session has no repository checkout or local Python command runner. No GitHub Actions run was dispatched, preserving the user's preference to avoid consuming Actions minutes. Do not mark this correction PASS until the test and the existing leakage-audit regression suite run in a real Python environment.

This correction is a software implementation change only. It does not establish that any PUI89 canonical dataset is leakage-free or that any research experiment has passed.

## 10. Change control

- This registry is maintained on branch `execution/master-registry-20270102`; it has not been merged to `main`.
- Append evidence-backed updates; preserve the prior state and reference the commit containing each change.
- Do not delete legacy research or Coconut publication artifacts except the two exact items explicitly authorized by the Founder, after their identities are unambiguously established and the preserved C03/promotion workstreams are verified.
- Do not modify a product requirement, canonical topic ID/title, safety boundary, supplier status or release gate without the relevant source evidence and required approval.

**North Star:** Globally Trusted Industrial AI & Physical Intelligence Platform Company.  
**Build. Prove. Deliver.**


## Phase 2 parallel implementation log — 3 January 2027

### Changes created on isolated execution branches

| Workstream | Branch | Implemented change | Review |
|---|---|---|---|
| Research | `execution/phase2-leakage-audit-20270102` | Empty leakage-audit input now fails closed with `empty_dataset`; regression test added. | [Draft PR #453](https://github.com/Pui89/PUI89-Research/pull/453) |
| NOMAD | `execution/phase2-nomad-20270103` | SHIELD classifier rejects invalid object types, non-boolean flags, malformed severity/evidence references; severity whitespace normalized; tests added. | [Draft PR #217](https://github.com/Pui89/AI-Mobile-Assistant-Robot/pull/217) |
| Sentinel | `execution/phase2-sentinel-20270103` | Same fail-closed SHIELD input-boundary correction and regression tests. | [Draft PR #323](https://github.com/Pui89/PUI89-All-Terrain-Inspection-Robot/pull/323) |
| Global SUV | `execution/phase2-suv-20270103` | Freshness validator rejects non-string timestamps, invalid/negative/boolean age limits and invalid `now`; observation/proposal validators reject wrong object types; tests added. | [Draft PR #199](https://github.com/Pui89/PUI89-AI-Global-SUV/pull/199) |
| Scooter | `execution/phase2-scooter-20270103` | Added extreme-integer overflow regression coverage for all numeric risk fields; existing implementation catches conversion overflow and degrades safely. | [Draft PR #184](https://github.com/Pui89/AI-Step-Through-Scooter/pull/184) |
| AI HOME | `engineering/ai-home-master-execution-20270102` | Added per-camera privacy evidence tests for invalid IDs, enum/state mismatches, absent independent inhibit evidence and absent owner physical confirmation. | Kept on existing development branch; no PR opened because it is 394 commits ahead of main and would bundle unrelated existing work. |

### Verification state and limits

- All listed changed source/test files were fetched back from their target branches after writes; returned blob IDs match the saved updates.
- Four isolated draft PRs are open for NOMAD, Sentinel, Global SUV and Scooter, plus the Research draft PR.
- **No Python test suite was executed in this session.** The GitHub connector provides repository file operations but no local checkout/command runner. No Actions workflows were dispatched to conserve the user's Actions quota.
- Therefore all new regression tests are **ADDED / NOT RUN**, not PASS.
- No physical hardware tests, FreeCAD execution, CAD generation, FEA, supplier/COO verification, road tests, EVT, or manufacturing validation were performed.
- Scooter's existing numeric-overflow guard was confirmed by source inspection; only a regression test was added, not a source-code correction.
- AI HOME's privacy test addition is saved on the existing development branch; it is not isolated from that branch's 394-commit history and must not be merged as a whole without separate reconciliation.
- No branch was merged; no main branch was changed; no existing files were deleted.

### Immediate execution blockers

1. Provide a local Python execution environment / repository checkout to run the new and existing tests without Actions minutes.
2. Recover and reconcile the authoritative AI HOME Legacy 40 functions; existing MFR-001…095 coverage rows remain unverified until evidence-backed tests are run.
3. CAD work still requires an actual FreeCAD-capable runtime and source/native model verification; this session cannot truthfully claim a native master assembly or production CAD.
4. Physical safety, privacy shutter, hardware capture inhibit, E-stop, motor-disable, and restart interlock remain physical verification gates.
5. Canonical 12-topic research experiments remain unexecuted; the leakage-audit correction does not certify any dataset or manuscript.



### Follow-on hardening — 3 January 2027 (same execution branches)

- **Global SUV:** `pui89_car/safety.py` now rejects malformed runtime field types for observations and proposals, requires exact boolean integrity and human-review flags, validates evidence references as non-empty strings, and rejects boolean/non-numeric/non-finite confidence values. Regression tests were added in `tests/test_safety.py`. Commits: source `9150a9a28aede1efb14902e1612a98196270a694`; tests `0da93bc53ef1d1f0dca6db4ef59968c54fd42f43`.
- **NOMAD and Sentinel:** `proposal_requires_human_review` now treats only the literal boolean `False` as a non-physical proposal; malformed values (including `None`, numbers and strings) require human review. Regression tests added in both projects. NOMAD commits: source `528a1983c97eb533033ca429a70c3a57eff98076`, tests `ef4172650dd44c147f7c6174642d96a0ffb13efa`. Sentinel commits: source `72476b31f6bc8f2efb089b414c58ad061c30cb0a`, tests `94c42c86a1bdfa13d7fe17d869c5694a2f9f4aa8`.
- **Verification:** the updated files were committed to the same isolated branches. These additions have **NOT RUN** status; no Python runner was available and no Actions workflow was dispatched. Existing draft PRs now include these additional commits. No merge or physical validation is implied.


## Phase 3 implementation log — 3 January 2027

### Research 12-topic manifest audit hardening

- **Branch:** `execution/phase2-leakage-audit-20270102` (continued; no duplicate branch).
- **Source:** `research_tools/generate_audit_12topic_dataset.py`
- **Change:** Added fail-closed portfolio manifest-envelope validation for canonical 12-topic membership, manifest/pipeline versions, strict integer seed/count fields, total record arithmetic, explicit label policy, training/physical-validation boundaries, per-topic canonical paths, SHA-256 hexadecimal syntax, split-count metadata, and structural/semantic audit evidence.
- **Change:** Per-topic audit now verifies manifest split-record counts and split-group counts against counts recomputed from the actual JSONL rows; malformed hashes and non-integer record-count claims are rejected.
- **Source commit:** `1b6083cf384f5ac68920133318a36ceddb4abd17`
- **Regression tests:** Added `research_tools/test_generate_audit_12topic_dataset.py` with seven fail-closed manifest-envelope tests.
- **Test commit:** `5eaca353995679f5b2293e1f21a8a2b6549a1d6b`
- **Execution state:** **IMPLEMENTED / NOT RUN**. GitHub file read/write is available, but no local repository checkout or Python command runner is available in this session. No Actions workflow was dispatched because the user's Actions quota is constrained. Do not report tests PASS.
- **Scientific boundary:** This validates manifest consistency and dataset artifact bookkeeping only. It does not establish scientific validity, novelty, external rights, model performance, simulator fidelity, physical validity or Q1 readiness.

### Phase 3 execution boundary

- Phase 3 work continues on existing isolated branches and draft PRs. No branch has been merged and no default branch changed.
- AI HOME remains blocked pending authoritative Legacy 40 source recovery; software privacy prechecks still deny capture/frame-path authority and cannot verify physical shutter or hardware inhibit.
- Product CAD/BOM/MPN/COO and physical validation gates remain external/evidence dependencies. No FreeCAD runtime, supplier verification or hardware test was available in this session.


- **Additional generator protection:** `generate_all()` now refuses to write into a non-empty output directory and rejects boolean/non-integer seed, count and worker arguments. This prevents accidental overwrite of prior run evidence and Python's bool-as-int edge case.
- **Source commit:** `de1366b42c98e9e41976fe06d0c5506905e1ba79`
- **Regression tests:** Added checks that a non-empty run directory remains unchanged and boolean seed/worker values are rejected.
- **Test commit:** `1cc85a1519eb19b640b090d7bebbaaa8591a220c`
- **Execution state:** IMPLEMENTED / NOT RUN; no local runner and no Actions dispatch.


- **Test-count correction:** The Research manifest/generator regression file now contains nine test methods in total: seven manifest-envelope cases plus two generator-preservation/type-boundary cases. All nine remain NOT RUN in this session.
- **PR state read-back:** Draft PR #453 remains open against `main`, unmerged; latest head is `1cc85a1519eb19b640b090d7bebbaaa8591a220c` and the PR reports four changed files.


### AI HOME camera-identifier boundary hardening

- **Branch:** `engineering/ai-home-master-execution-20270102` (continued in place; not proposed as a whole-branch PR).
- **Source:** `src/pui89_home/camera_privacy_interlock.py` now rejects camera IDs with leading/trailing whitespace or non-printable characters; the result remains HOLD with capture and frame-path authority denied.
- **Source commit:** `c77ee70a47dda0ef9da58b2bad1297fea5885055`
- **Regression tests:** Added noncanonical-ID cases to `tests/test_safety_privacy_state_models.py`.
- **Test commit:** `91c35f425184cb5d33e6f749e68a61bd1bdcf9d3`
- **Execution state:** IMPLEMENTED / NOT RUN. This is a software input-boundary test only; it does not verify physical shutter closure, hardware capture inhibit or actual camera frame-path isolation.
