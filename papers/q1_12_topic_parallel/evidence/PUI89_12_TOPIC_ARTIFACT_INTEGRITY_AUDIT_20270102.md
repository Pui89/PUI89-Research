# PUI89 Q1 — Independent 12-Topic Artifact Integrity Audit
Date: 2027-01-02
Repository branch: gpt/h02-n01-full-execution-20270102
Source commit: 7907c3e63f57295cf308321397b4c92bc02348fb
Execution: GitHub Actions run 53157554240 (run 463)
Artifact ID: 18408502665
Artifact ZIP SHA-256: bc1dc197ef4d585fa412ac69da07972377d4588aa973398c92b06186bdd685f1

## Scope of this audit

This read-only audit independently inspects the downloaded run-463 artifact. It checks file hashes against the workflow execution report, JSONL parseability, row counts, record-ID uniqueness, scenario-group split separation, deterministic ground-truth policy fields, test KNOWN coverage, and the negative-control statuses already stored in the topic reports. It does not rerun model fitting or independently reproduce the reported model metrics.

## Integrity results

| Check | Result |
|---|---:|
| Expected / inspected JSONL files | 60 / 60 |
| Expected / inspected records | 72,000 / 72,000 |
| SHA-256 matches to execution report | 60 / 60 |
| Duplicate record IDs | 0 |
| Scenario groups crossing partitions | 0 |
| Invalid GT policy / provenance rows | 0 |
| Existing topic-seed negative-control reports marked PASS | 60 / 60 |
| KNOWN records | 54,781 |
| UNKNOWN records | 17,219 |
| Audit issues | 0 |

The bundle therefore passes the file-integrity and structural checks performed here. This is an artifact-integrity PASS only.

## Five-seed synthetic baseline summary

Metrics below are unweighted means across the five existing seed reports. Coverage means the proportion of test records marked KNOWN; it is not model selective-risk coverage.

| Topic | Mean metric (sample SD) | Mean KNOWN test coverage | Minimum test groups | Negative controls |
|---|---:|---:|---:|---|
| C01 | Accuracy 0.760 (0.031); macro-F1 0.625 (0.047) | 90.7% | 79 | 5/5 PASS |
| C02 | Mean 3D position error 0.0708 m (0.0040) | 89.2% | 36 | 5/5 PASS |
| H01 | Accuracy 0.939 (0.011); macro-F1 0.937 (0.011) | 100.0% | 128 | 5/5 PASS |
| H02 | Accuracy 0.819 (0.023); macro-F1 0.795 (0.020) | 39.9% | 25 | 5/5 PASS |
| M01 | Accuracy 0.838 (0.020); macro-F1 0.647 (0.041) | 72.7% | 54 | 5/5 PASS |
| M02 | Accuracy 0.684 (0.054); macro-F1 0.681 (0.053) | 74.8% | 55 | 5/5 PASS |
| N01 | Accuracy 0.743 (0.021); macro-F1 0.684 (0.059) | 96.0% | 120 | 5/5 PASS |
| N02 | Accuracy 0.727 (0.040); macro-F1 0.733 (0.029) | 84.4% | 49 | 5/5 PASS |
| S01 | Accuracy 0.812 (0.032); macro-F1 0.618 (0.038) | 96.0% | 62 | 5/5 PASS |
| S02 | Accuracy 0.636 (0.025); macro-F1 0.622 (0.024) | 67.5% | 176 | 5/5 PASS |
| V01 | Accuracy 0.846 (0.022); macro-F1 0.722 (0.030) | 68.3% | 63 | 5/5 PASS |
| V02 | Accuracy 0.974 (0.018); macro-F1 0.974 (0.018) | 27.5% | 29 | 5/5 PASS |

Important interpretation: conditional accuracy cannot be read without coverage. H02 and V02 have low KNOWN test coverage; V02's high conditional accuracy does not establish reliable performance across the full test population. S02 has weak classification performance relative to its intended anomaly-attribution task. These values are synthetic-only and inherit the generator's assumptions.

## Canonical-scope blockers observed

### H02
All 6,000 H02 rows across five seeds set cross_sensor_conflict to false. The existing evidence therefore does not exercise contradictory sensor observations of the same physical hazard. The classifier is evaluated on KNOWN cases; UNKNOWN is assigned as a ground-truth eligibility condition, not predicted as a learned/selective output. Mean KNOWN test coverage is 39.9%. The canonical three-state hazard-evidence question remains untested.

### N01
Each JSONL item carries one event-conditioned feature vector. The records do not include a within-episode waveform/sequence payload or multiple annotated event boundaries. The current five-seed result is static event-type discrimination, not temporal handling-event reconstruction. Event-boundary and clock-drift/jitter sequence evaluation remain outstanding.

### Other topics
The five-seed synthetic results establish repeatability only within the current generators and evaluation protocols. They do not establish real-world robustness, physical validation, product safety, novelty, rights clearance, or superiority over strong external baselines. In particular, the low KNOWN coverage for V02 and H02, low macro-F1 for C01/M01/S01/S02, and C02's limited synthetic camera model require explicit treatment in the relevant manuscripts.

## A–F gate interpretation

| Gate | Portfolio assessment from currently inspected evidence |
|---|---|
| A — Design | Topic dossiers exist, but practical effect thresholds and complete topic-specific acceptance protocols are not fully resolved. |
| B — Implementation | Synthetic generators and baseline code exist for the 12-topic pipeline; canonical implementation gaps remain, including H02 conflict/three-state logic and N01 temporal sequence generation. |
| C — Verified experiments | Five-seed synthetic baseline evidence exists for all 12 topics. It is not complete evidence for every canonical question; H02 and N01 are clear examples. |
| D — Full manuscript | Results-bearing working drafts exist, but no manuscript was found to meet the complete G6 submission package standard. |
| E — Scientific/reproducibility audit | This audit passes only data-bundle integrity. Novelty, model rerun, reference-by-reference verification, independent scientific audit and external validation remain open. |
| F — G6 Professor Review Ready | NOT PASSED for all 12 topics on evidence inspected in this run. |

## Execution decision

1. Preserve the existing five-seed bundle; do not rerun it unnecessarily.
2. Treat C02 as a comparatively mature quantitative working draft, but do not promote it: G1 novelty remains HOLD, its camera/correspondence model is synthetic and group-level coverage remains uncertain.
3. Implement the missing canonical experiments for H02 and N01 before writing stronger claims for those topics.
4. Continue all other topics independently; prioritize by canonical-scope closure, novelty defensibility and experiment completeness, not raw accuracy alone.
5. Do not add any topic to the Professor Review Queue until its own G6 evidence package passes.

No new GitHub Actions run was started for this audit. Local CPU execution was used. No canonical registry file was modified.
