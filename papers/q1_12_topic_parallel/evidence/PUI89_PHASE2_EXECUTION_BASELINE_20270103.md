# PUI89 Phase 2 — Execution Baseline, Verified Build and Scientific Blocker Register
## Canonical 12 Papers | 2027-01-03

**Repository:** `Pui89/PUI89-Research`  
**Branch:** `gpt/q1-first-H02-N01-full-execution-20270102`  
**PR:** [#451](https://github.com/Pui89/PUI89-Research/pull/451) — OPEN / DRAFT / UNMERGED  
**Exact reviewed commit:** `cb290727cf9ffc34e4b27505d19dcd0525d8ac86`  
**Canonical scope:** `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`  
**External AI:** Not used. No Valency, Claude or Gemini processing.

## 1. Exact-commit workflow evidence

Two successful GitHub Actions workflows were found on the exact reviewed HEAD `cb290727...`:

### A. Manuscript document build
- Run: [#53328974245](https://github.com/Pui89/PUI89-Research/actions/runs/53328974245)
- Workflow: PUI89 Build 12 Manuscript Documents
- Job: `build-documents` — SUCCESS
- Exact checkout SHA: `cb290727cf9ffc34e4b27505d19dcd0525d8ac86`
- Python: 3.11.18
- Artifact: `PUI89-12-Paper-Release-Candidate`
- Artifact ID: `18477644746`
- Artifact size: 12,184,319 bytes
- GitHub artifact ZIP digest: `sha256:36d512cd7b40313ee9f7bc17530913d96318a71324db92d2833673dc79871cd1`
- Internal ZIP SHA-256 recorded by the build script: `aceed33db6f0e4aa589c1f64aa0ecf0e8b54bc7d2efe5cd3b74230e29d64002c`
- Build report artifact: `PUI89-12-Paper-Build-Report`, ID `18477378342`
- All 12 DOCX and PDF outputs were generated; all 12 had reviewer reports present.
- All 12 PDFs were reported within the internal 8-page ceiling (12/12, 0 over limit).

| ID | PDF pages | DOCX/PDF generated | Main figures embedded | Supplementary figures |
|---|---:|---|---:|---:|
| C01 | 7 | Yes | 1 | 0 |
| C02 | 8 | Yes | 1 | 5 |
| S01 | 6 | Yes | 3 | 0 |
| S02 | 7 | Yes | 2 | 0 |
| H01 | 6 | Yes | 3 | 0 |
| H02 | 7 | Yes | 1 | 3 |
| N01 | 6 | Yes | 1 | 2 |
| N02 | 6 | Yes | 3 | 0 |
| V01 | 6 | Yes | 3 | 0 |
| V02 | 6 | Yes | 3 | 0 |
| M01 | 6 | Yes | 3 | 0 |
| M02 | 6 | Yes | 3 | 0 |

**Important limitations:** This proves the automated document builder generated the files and its page-count audit passed. It does not prove visual inspection of every page, journal-specific compliance, citation validity, scientific validity, or submission readiness. Several manuscripts have no supplementary figures embedded (see table); check whether that is intentional and whether evidence figures are correctly represented before journal submission.

### B. H02 ten-seed priority pipeline
- Run: [#53328974244](https://github.com/Pui89/PUI89-Research/actions/runs/53328974244)
- Job: H02-only ten-seed integrity and synthetic baseline pipeline — SUCCESS
- Exact checkout SHA: `cb290727cf9ffc34e4b27505d19dcd0525d8ac86`
- Governance guard, Python compile, generator/semantic tests, dossier validation, governance alignment, 72-workstream contracts, statistical utilities, orchestration contracts and all-topic scenario-group split contracts passed.
- H02 runner command: `python research_tools/run_h02_priority.py --output-dir "$RUNNER_TEMP/pui89_h02_priority" --count 3600 --authorize-synthetic-baseline`
- Ten seeds completed; 36,000 synthetic records generated.
- Runner status: `PASS_SYNTHETIC_EXECUTION_ONLY`
- Scientific gate: `HOLD`
- Journal readiness: `NOT_ESTABLISHED`
- Artifact: `pui89-h02-ten-seed-priority-evidence`, ID `18478696232`, 4,571,108 bytes, GitHub digest `sha256:b94716506f60bc20dfe909c3b66d40f8a94b0757e058feae24bed10961d50f12`.

A successful synthetic execution and green tests do not resolve the scientific HOLD. Preserve the low KNOWN coverage, UNKNOWN burden, generator-reconstructibility concern and physical-source evidence gaps in H02 reporting.

## 2. Existing portfolio evidence — do not rerun or misattribute

The existing all-12 ten-seed synthetic evidence audit is tied to source commit `adfd3bffb35166e81a0a020f443222622f009276` and workflow run [#53200873905](https://github.com/Pui89/PUI89-Research/actions/runs/53200873905), not the current reviewed HEAD. It reports 144,000 synthetic records across 12 topics and 10 seeds, with integrity and split checks. It explicitly records the integrated portfolio scientific gate as HOLD, with H02 missing the required number of known held-out groups and N02 excluded from accepted paper claims under the canonical registry. Do not treat this earlier run as a fresh all-12 execution on `cb290727...`.

N01 temporal evidence is also a prior local execution record, not a new execution performed in this phase. It reports 6,000 trajectories / 720,000 frames synthetic-only, a negative-control HOLD on seed 18901, perfect Gaussian Naive Bayes accuracy suggesting over-separable templates, and no physical luggage trials.

N02 remains PROPOSED / DOCUMENTED ONLY. The thermal simulator and software tests are prototypes; no parameter identification, physical thermal bench, validated energy-aware control experiment or novelty clearance is established. The canonical topic scope must not be reassigned.

## 3. Phase 2 scientific disposition by topic

| ID | Current disposition | Highest-priority unresolved gate |
|---|---|---|
| C01 | MAJOR REVISION / HOLD | Scene-family split and image-domain evidence; label/ontology review; external orchard validation. |
| C02 | MAJOR REVISION / HOLD | End-to-end detector/matcher and camera uncertainty; group-level coverage instability; physical orchard validation. |
| S01 | MAJOR REVISION / HOLD | Predictive learner below majority reference in all ten seeds; false-safe utility and physical contact validation. |
| S02 | MAJOR REVISION / HOLD | Source-reconstruction evidence, independent mixing/generation, unseen transfer functions and physical synchronized signals. |
| H01 | MAJOR REVISION / HOLD | Explicit threat model, linkage/attribute-inference attacks and privacy–utility evaluation; real-home evidence. |
| H02 | MAJOR REVISION / HOLD | Independent sensor baselines, coverage-risk/selective-risk, generator reconstructibility, sensor-source assumptions and bench trials. |
| N01 | MAJOR REVISION / HOLD | Negative-control failure, independent generator, asynchronous faults and physical event ground truth. |
| N02 | PROPOSED / DOCUMENTED ONLY | Novelty/patent clearance, parameter identification, independent thermal experiment and physical bench evidence. |
| V01 | MAJOR REVISION / HOLD | Real/calibrated imagery, metric road-water geometry and adverse-condition generalization. |
| V02 | MAJOR REVISION / HOLD | Explicit asynchronous learned fusion, timestamp/fault perturbations and operational risk–coverage. |
| M01 | MAJOR REVISION / HOLD | Rider-view imagery, calibrated metric depth and surveyed scene ground truth. |
| M02 | MAJOR REVISION / HOLD | Validated two-wheel/rider dynamics, independent fault injection and physical rig validation. |

## 4. Immediate execution order without unnecessary Actions spend

1. Treat the exact-HEAD document build and H02 workflow above as verified. Do not rerun these same jobs without a source change or identified defect.
2. Perform a focused visual review of the existing release-candidate PDFs and supplements; the automated page count is not a visual QA pass.
3. Prioritize C02, S01, S02, H02, N01, V02 and M01 scientific defects before copy-editing.
4. Inspect the actual generator, ground-truth and baseline code before implementing each proposed experiment. Avoid generating more records until the protocol and independent unit of analysis are frozen.
5. Reuse existing all-12 ten-seed evidence only with its exact source-commit provenance. Do not present it as a run on current HEAD.
6. Use local CPU/Python where the Founder has the repository checkout and execution environment. GitHub Actions remains a last resort because of the stated usage constraint.
7. Obtain independent human scientific review and physical/bench measurements where the research claim requires them.

## 5. Release and evidence gates

- Document generation: **PASS on exact HEAD** (automated generation and 8-page ceiling only).
- H02 synthetic execution: **PASS_SYNTHETIC_EXECUTION_ONLY**.
- H02 scientific gate: **HOLD**.
- All-12 exact-HEAD synthetic experiment: **NOT RUN / NOT VERIFIED in this phase**.
- Visual inspection of all rendered pages: **NOT VERIFIED**.
- Citation/DOI source-to-claim audit: **NOT COMPLETE**.
- Novelty/patent clearance: **NOT ESTABLISHED**.
- Independent external peer review: **NOT COMPLETE**.
- Physical validation: **NOT PERFORMED**.
- Evidence-Complete: **0/12**.
- G6: **0/12**.
- Q1 Submission-Ready: **0/12**.

**Portfolio status: DEVELOPMENT / MAJOR REVISION / HOLD.**  
PR #451 remains OPEN / DRAFT / UNMERGED. Do not merge or publish this package as a final release.
