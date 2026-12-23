# PUI89 12-Topic Gate Remediation and Evidence Log

**Date:** 21 December 2026  
**Branch:** `research/12topic-gates-remediation-20261221`  
**Scope:** Remediation of canonical scope consistency, novelty evidence, test execution status and dataset rights/intake evidence.  
**Evidence policy:** A search result or written procedure is not a downloaded dataset, a passing test, novelty clearance or physical validation.

## Executive status

| Gate | Current status | Evidence-based conclusion |
|---|---|---|
| Canonical scope consistency | IMPLEMENTED on this branch for the all-topic Novelty Screening Register | Register titles, IDs, products and boundaries aligned to the canonical registry; broader repository-wide scan remains open. |
| G1 literature/patent novelty | PRELIMINARY SCREEN ONLY; 12/12 HOLD | Initial collision leads recorded; claim-level family review is incomplete. No PASS and no REJECT. |
| Software diagnostics / regression tests | NOT YET TESTED | Test commands and source are documented, but no test process was executed in this environment. |
| Dataset discovery | PARTIAL DISCOVERY | Candidate dataset records and visible license metadata screened at source-page level. |
| File-level rights/provenance/hash | NOT YET VERIFIED | No dataset file was downloaded, hashed, quarantined or approved. |
| Training | NOT AUTHORIZED | No topic is cleared by G1/G2/G3 and diagnostics have not run. |

## 1. Scope consistency remediation

The active canonical authority is `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`, Version 1.2. The Novelty Screening Register has been updated to reproduce all 12 canonical IDs, owners, titles and scope boundaries.

Specific stale-scope corrections:
- S02 now means **Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies**. Older balance-loss/recovery-state wording is not authoritative.
- H02 now means **Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment**. Older human-aware navigation/safe-hold wording is not authoritative.
- N02 remains **Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage**, PROPOSED / DOCUMENTED and novelty HOLD. Structural-fatigue N02 is not active.
- All remaining topic names are aligned to the canonical registry.

**Limit:** only the Novelty Screening Register was updated in this remediation tranche. The repository-wide scan across Markdown, CSV, JSON, YAML, Python constants/tests, website and linked product repositories is still open. No claim of complete consistency is made.

## 2. Preliminary literature and patent collision review

The corrected register records source-linked retrieval leads for C01, C02, S01, S02, H01, N01 and V02, including:
- published coconut image sorting and coconut-cluster occlusion studies;
- quadruped traversability and proprioceptive slip detection research;
- US12044789B2 for device-free Wi-Fi CSI occupancy detection;
- CN120597025A for baggage conveyor equipment fault diagnosis;
- vehicle risk/perception-quality and multisensor fusion patent leads.

These are collision leads, not completed claim charts. H02, N02, V01, M01 and M02 still lack adequate topic-specific source sets in this pass. Patent families, individual independent/dependent claims, legal status, dates, jurisdictional equivalents and closest-paper comparisons remain to be inspected. Search result snippets and abstracts do not establish claim disclosure.

**G1 decision:** 12/12 HOLD / NOT CLEARED. Do not infer novelty from the absence of a retrieved match.

## 3. Testing execution record

The documented Section 1 validation commands are:

```bash
pip install -e .
pui89-section1-validate --samples 100 --seed 8901 --max-workers 12 --output section1_validation
pytest -q
pui89-section1-sensors --samples 100 --seed 8901 --noise-scale 1.0 --dropout-rate 0.05 --max-workers 12 --output section1_sensor_experiments
```

**Execution result in this remediation:** NOT RUN. The available GitHub connector can read and write repository content but does not provide a local Python runtime for this checkout. The earlier direct clone attempt was blocked by DNS resolution. GitHub Actions must not be used as a workaround because the project has exhausted its Actions quota and no new workflow run is authorized.

Consequently:
- no PASS/FAIL result is asserted;
- no generated experiment files, reports or test logs are claimed;
- no training is authorized;
- the next executable path is a zero-cost local Python 3.10+ environment or Colab Free, with outputs committed only after actual execution and review.

## 4. Dataset discovery and rights screening

The project admission rule remains: file-level provenance, privacy, SHA-256, commercial-use rights and AI-training rights must all pass. A repository or landing-page license is not automatically sufficient for every underlying image/video or third-party source.

| Candidate | Potential fit | Publicly visible license evidence | Decision now | Reason / next action |
|---|---|---|---|---|
| Tender Coconut Dataset, Mendeley Data DOI 10.17632/7gsnxrrfkr.1 | C01 appearance variation; possibly C02 visual geometry | Landing page states CC BY 4.0 | CONDITIONAL / DISCOVERED | Verify individual file contents, provenance, people/privacy, image rights and exact version; no file downloaded. |
| THUD++ RGB-D, Zenodo DOI 10.5281/zenodo.18459791 | H01/H02 indoor RGB-D context and dynamic-scene evaluation | Zenodo record states CC BY 4.0; 34.6 GB total | CONDITIONAL / DISCOVERED | Large download may exceed free storage; inspect README and source/provenance, human-person privacy, modality coverage and file checksums before any download. |
| TUM RGB-D benchmark | H01/H02 geometry and RGB-D plumbing; not home-hazard labels | Dataset documentation / converted dataset reports CC BY 4.0 | CONDITIONAL / DISCOVERED | Dynamic sequences contain people; assess privacy and intended use. It does not supply PUI89 hazard GT. Verify official source and file manifest. |
| ScooterDet / Object Detection for E-scooters, Zenodo DOI 10.5281/zenodo.10578641 | M01 road-scene context | Zenodo record found; license field not visibly specified in retrieved record | HOLD — RIGHTS UNKNOWN | Do not download or train until explicit commercial and AI-training permission is confirmed. |
| COCONut (ByteDance CVPR 2024) | Generic segmentation / C02 method comparison | Repository terms explicitly say images follow COCO terms and dataset cannot be used commercially | REJECT for PUI89 commercial-training pipeline | Non-commercial restriction conflicts with PUI89 admission policy. |
| COCONUT natural-products database | Not a visual coconut image dataset; not a fit for C01/C02 | Site states CC0 for curated database, but source records may carry upstream restrictions | REJECT for current visual tasks | Modality/task mismatch; source-level license caveat also exists. |

No candidate in this table has been admitted. No files were downloaded, extracted, quarantined, hashed or rights-approved. The Tender Coconut and THUD++ records are candidates for further review, not authorization to train. ScooterDet remains blocked pending explicit license evidence. The project must not treat a CC BY record as a substitute for privacy/provenance checks.

### Mandatory file-level intake record

For every downloaded file, create a manifest row containing:
- dataset/version, exact source URL, publisher/creator, retrieval date and file name;
- file size, SHA-256, archive member list and file count;
- license text/version and evidence URL; explicit commercial-use and AI-training basis;
- source/third-party provenance and any excluded upstream assets;
- personal-data/face/license-plate/voice/location review and minimization decision;
- quarantine path, extraction status, duplicate check and admission decision;
- approving evidence reference and reviewer/date.

Until these fields are complete, status remains DISCOVERED or RIGHTS_PENDING, never RIGHTS_APPROVED.

## 5. Training release rule

A topic may enter training only after all are true:
1. G1 claim-level novelty screen is complete and the contribution is defensible;
2. G2 file-level commercial/AI-training rights and privacy review passes;
3. G3 automatic GT source and schema are verified, with unsupported cases UNKNOWN;
4. the corresponding diagnostics and regression tests have actually run and passed;
5. dataset splits, leakage controls, baselines, metrics and experiment plan are frozen.

No topic currently satisfies this release rule based on evidence in this remediation.

## 6. External source references reviewed

- Tender Coconut Dataset: https://data.mendeley.com/datasets/7gsnxrrfkr/1
- THUD++ Zenodo record: https://zenodo.org/records/18459791
- TUM RGB-D dataset card: https://docs.voxel51.com/dataset_zoo/datasets/tum_rgbd.html
- ScooterDet Zenodo record: https://zenodo.org/records/10578641
- COCONut terms: https://github.com/bytedance/coconut_cvpr2024
- Patent-landscape methodology lead: https://www.mdpi.com/2411-5134/11/5/97
- Claim-level patent analysis methodology lead: https://www.mdpi.com/2073-4360/18/23/2941

## 7. Final status

**DOCUMENTATION REMEDIATION:** implemented for Novelty Register.  
**REPOSITORY-WIDE CONSISTENCY:** NOT YET VERIFIED.  
**NOVELTY:** 12/12 HOLD.  
**TESTING:** NOT YET RUN.  
**DATA RIGHTS:** no dataset approved; no data downloaded.  
**TRAINING / PHYSICAL VALIDATION:** NOT AUTHORIZED / NOT PERFORMED.


## 8. Governance lifecycle correction added in this remediation branch

A code-level inconsistency was found in the offline governance guard: its evidence-stage list used the older generic `APPROVED` label, while the canonical evidence lifecycle uses `RIGHTS_APPROVED` to distinguish legal/data admission from later implementation approval. The guard now uses the canonical ordered lifecycle:

`PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED`

For backward compatibility, legacy evidence records with `stage: APPROVED` are normalized to `RIGHTS_APPROVED`. The guard operator note was updated, and a regression test file was added at `tests/test_governance_evidence_stages.py`.

**Execution status:** the new regression tests and the full test suite have NOT RUN in this environment. This is an implemented code/documentation change, not a test PASS. The change does not approve any dataset or authorize training.


## 9. Claim-level patent inspection — targeted five-topic batch (23 December 2026)

The novelty register now contains inspected claim-text collision charts for H02, N02, V01, M01 and M02. Strongest overlaps found in this batch:
- H02: granted US smart-home sensor malfunction claims and a WO home energy/fault mitigation family.
- N02: CN116480535A/B claims a thermal-path prediction + residual threshold method for fan-component temperature faults; a thermal residual alone is not a novelty contribution.
- V01: US20260185864A1 claim 1/3 expressly covers vehicle road-water hazard sensing, water-depth estimation and passage alerts (Google Patents displays the application as abandoned; disclosure remains relevant prior art).
- M01: active CN116758134A/B claim 1 covers monocular + binocular point-cloud water-depth estimation using front-wheel dimensions/waterline.
- M02: pending CN122186126A claim 1 and dependent claims cover synchronized two-wheeler sensor/actuator/network anomaly detection, anomaly grading, degraded stability control and redundant-sensor checks.

**Decision:** all five remain HOLD / NOT CLEARED. The strongest immediate redesign pressure is N02, M01 and M02. This is a partial claim-text pass, not a complete family review: C01, C02, S01, S02, H01, N01 and V02 still need equivalent work, and all five reviewed families require official-record/prosecution/family confirmation. No novelty PASS, rejection, FTO conclusion or legal opinion is claimed.


## 10. Extended first-pass collision screen across all 12 topics

The novelty register now records additional claim-text and closest-literature collision leads for C01, C02, S01, S02, H01, N01 and V02. Combined with the five-topic claim-text batch in Section 9, all 12 canonical topics now have at least one documented prior-art collision lead. This closes the *discovery coverage gap* only; it does not close G1.

Most important overlaps in this extension:
- C01: coconut visual quality/maturity classification using GLCM/SVM, EfficientNet and colour/texture/shape features.
- C02: occlusion-aware coconut cluster detection, multi-class cluster/leaf detection, 3D fruit reconstruction and picking-point location.
- S01: quadruped RGB-D/IMU/point-cloud/foot-force reachability mapping and soft-terrain traversability maps.
- S02: legged-robot inertial sensor noise suppression for contact-induced vibration; source attribution remains a possible but unproven distinction.
- H01: active US12044789B2 claims device-free Wi-Fi CSI motion/occupancy estimation.
- N01: active US12748941B2 family claims luggage-tag inertial data/IMU/impact readings for luggage-mass estimation; adjacent to, but not identical with, event reconstruction.
- V02: pending US20220315052A1 claims hazard probability using operational information, perception-quality/error-rate and policy-error-rate.

**G1 status:** 12/12 HOLD / NOT CLEARED. Complete family consolidation, prosecution and official-register checks, closest-paper full-text review, exact limitation mapping and inventive-step analysis remain outstanding. No novelty PASS or FTO conclusion is asserted.


## 11. Static structural verification of the remediation branch

A read-back check was performed against the actual files on `fix/12topic-rights-stage-and-claim-review-20261223` using GitHub repository content retrieval (not a local Python test run):

- PASS — canonical registry contains exactly the ordered 12 IDs: C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01, M02.
- PASS — the first 12 topic rows in the Novelty Screening Register match the canonical registry product owner and full title for all 12/12 topics.
- PASS — the same 12 rows all retain Novelty HOLD (N02 also remains PROPOSED).
- PASS — governance guard source declares the canonical RIGHTS_APPROVED lifecycle and the legacy APPROVED → RIGHTS_APPROVED alias.
- PASS — the new evidence-stage regression test file is present on the branch.

**Scope of this check:** selected-file content and table alignment only. It does not scan all 711 repository paths, validate every linked product repository, execute Python, run pytest, verify patent families, approve datasets or authorize training. Full repository-wide consistency and runtime testing remain NOT YET VERIFIED.
