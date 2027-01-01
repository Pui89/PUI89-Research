# 12-Topic International Journal Manuscript Portfolio — Current Evidence Status

**Last updated:** 2027-01-02  
**Repository:** `Pui89/PUI89-Research`  
**Working branch:** `gpt/q1-first-H02-N01-full-execution-20270102`  
**Current PR:** [#451](https://github.com/Pui89/PUI89-Research/pull/451) — Draft / not merged  
**Latest CI recheck:** [Run #53203202383](https://github.com/Pui89/PUI89-Research/actions/runs/53203202383) — success  
**Portfolio disposition:** 12 manuscripts in development; no G6 paper confirmed.

## 1. Latest verified execution

### All-12 portfolio run

- Workflow [#53200873905](https://github.com/Pui89/PUI89-Research/actions/runs/53200873905), source commit `adfd3bffb35166e81a0a020f443222622f009276`.
- Ten deterministic seeds × 1,200 records × 12 topic IDs = **144,000 synthetic records** across 120 datasets.
- Independent post-download verification: **173/173** artifact file hashes and byte counts matched; all 120 JSONL datasets had 1,200 rows; no duplicate record IDs; no scenario-group split leakage.
- All 12 negative-control statuses passed 10/10 in the artifact. The integrated metrics gate nevertheless returned HOLD because H02 had fewer than 20 KNOWN-label-bearing test groups in every seed; 11/12 topics had complete synthetic metrics per seed.
- The orchestrator's `completed_seed_count=0` is its fail-closed portfolio gate result; it does not mean datasets and metrics were not generated.
- **N02 is excluded from accepted research evidence.** The canonical registry and scope policy retain N02 as PROPOSED / DOCUMENTED ONLY and Novelty HOLD. The artifact contains N02 outputs, but they must not be used as N02 results or used to advance its evidence stage without approved scope/governance change control.

See [All-12 Ten-Seed Synthetic Evidence Audit](evidence/ALL12_TEN_SEED_SYNTHETIC_EVIDENCE_AUDIT_20270102.md).

### H02 dedicated priority run

- Workflow [#53201938955](https://github.com/Pui89/PUI89-Research/actions/runs/53201938955); 10 seeds × 3,600 records = **36,000 H02 synthetic records**.
- All 10 seeds had 20–29 KNOWN-label-bearing held-out groups; group-bootstrap intervals were estimable in 10/10.
- Artifact ID `18426795696`; 31/31 internal SHA-256 entries verified.
- Mean KNOWN coverage 27.41%; UNKNOWN 72.59%; conditional latent-outcome sensitivity 99.65%, specificity 98.46%; fault-diagnostic sensitivity/specificity 88.96%/89.12%; nearest-centroid accuracy 93.09% ±3.32 pp; Gaussian NB 100% in all seeds.
- Scientific gate remains HOLD: per-sensor/naive-fusion comparators, end-to-end three-state prediction, complete risk–coverage, independent physical ground truth, novelty and physical validation remain incomplete.
- The 3,600-record run is an exploratory sample-size adjustment using the same deterministic seeds after smaller runs failed the group-count criterion. It is not an independent confirmatory replication.

See [H02 Ten-Seed 3,600-Record Evidence](evidence/H02_TEN_SEED_3600_RECORD_EVIDENCE_20270102.md).

### Latest CI recheck

Workflow [#53203202383](https://github.com/Pui89/PUI89-Research/actions/runs/53203202383) passed the mandatory repository governance guard, compile/test suites, dossier and portfolio structural validators, and the H02 3,600-record priority execution. Its H02 dataset and per-seed report hashes were identical to run #53201938955. This is a deterministic CI recheck on the updated PR, **not an independent scientific replication**. The PR remains Draft and has not been merged.

## 2. Topic-by-topic manuscript status

Raw Markdown word counts are approximate and include headings, references and figure captions; they are not the final main-text count. The 15,000–20,000-word target is not met. Current total is approximately **31,106 raw words** across the 12 manuscripts.

| Topic | Raw words | Latest evidence / key limitation | Current completion level |
|---|---:|---|---|
| C01 | 3,841 | 6,000-image synthetic benchmark plus separate ten-seed structured-feature baseline; no expert-validated biological maturity or real-image validation | **Level 1 — FULL PAPER DRAFT** |
| C02 | 4,588 | Ten-seed geometric triangulation; position-coverage group-bootstrap lower bound ≥95% in only 3/10 seeds; no RGB detector or physical orchard validation | **Level 1 — FULL PAPER DRAFT** |
| H01 | 1,802 | Ten-seed synthetic occupancy baseline; no real-home privacy attack, non-linkability test or measured privacy–utility frontier | Below Level 1 — incomplete working draft |
| H02 | 4,242 | Dedicated 36,000-record ten-seed run; group CIs estimable; 72.59% UNKNOWN and generator-target reconstructibility remain material | **Level 1 — FULL PAPER DRAFT** |
| N01 | 2,453 | Ten-seed static event-feature classification; no continuous temporal episode reconstruction or boundary metrics | Below Level 1 — incomplete working draft |
| N02 | 1,953 | Canonical status PROPOSED / DOCUMENTED ONLY; novelty HOLD; no experiment results accepted | Below Level 1 — scope-locked working draft |
| M01 | 1,770 | Ten-seed accuracy below majority baseline in 10/10 seeds; no rider-view imagery or physical flood trial | Below Level 1 — incomplete working draft |
| M02 | 1,789 | Ten-seed synthetic stability classification; no validated two-wheel/rider/tire dynamics or physical riding trial | Below Level 1 — incomplete working draft |
| S01 | 1,799 | Ten-seed accuracy below majority baseline in 10/10 seeds; no physical quadruped/gait/terrain validation | Below Level 1 — incomplete working draft |
| S02 | 3,395 | Ten-seed accuracy below majority baseline in 7/10 seeds; inverse-crime risk and no physical robot evidence | **Level 1 — FULL PAPER DRAFT** |
| V01 | 1,711 | Ten-seed accuracy below majority baseline in 10/10 seeds; no continuous synchronized vehicle trajectories or road tests | Below Level 1 — incomplete working draft |
| V02 | 1,763 | Ten-seed high conditional score but only 28.06% mean coverage; no validated physical fault-aware abstention | Below Level 1 — incomplete working draft |

## 3. Portfolio completion levels

| Level | Current count |
|---|---:|
| Level 1 — FULL PAPER DRAFT | 4/12 |
| Below Level 1 — incomplete working draft | 8/12 |
| Level 2 — EVIDENCE-COMPLETE PAPER | **0/12** |
| Level 3 — G6-QUALIFIED | **0/12** |
| Level 4 — PROFESSOR REVIEW READY | **0/12** |

No manuscript is submission-ready. The current word count is substantially below the requested 15,000–20,000 main-text target. Do not inflate word counts with repeated prose or unsupported results.

## 4. Cross-topic findings requiring explicit treatment

- C01's ten-seed portfolio result is a structured-parameter baseline and must not be conflated with its separate 6,000-image benchmark.
- C02's nominal point coverage is not consistently supported by group-bootstrap lower bounds.
- M01, S01 and V01 fail to beat their majority-class references in all ten seeds.
- S02 is below its majority reference in seven of ten seeds.
- H02's conditional accuracy cannot be reported without its 72.59% UNKNOWN burden.
- N01's current event-conditioned records do not demonstrate temporal reconstruction.
- N02 outputs from the All-12 artifact are not admissible under the current canonical scope.
- The 60 cross-product entries are screening records, not executed transfer experiments.

## 5. Governance and publication gates

| Gate | Current status |
|---|---|
| Canonical scope and structural governance | PASS on latest CI |
| All-12 artifact integrity and split isolation | PASS in independent artifact audit |
| Synthetic baseline completeness | PARTIAL — H02 blocked the All-12 gate; N02 outputs excluded |
| Independent ground truth / real-world validation | NOT PERFORMED |
| Physical validation | NOT PERFORMED |
| Claim-level novelty and patent review | HOLD — all 12 |
| Evidence-complete papers | 0 |
| Independent scientific G6 audit | 0 passed |
| Professor review queue | Empty |
| Journal-specific packages | Not prepared |
| Founder-authorized submissions | None; no submission or APC authorized |

## 6. Execution policy

Continue the 12 workstreams independently. H02 or N02 must not block progress on the other topics. Preserve the current Canonical Registry and scope lock. Use the best verified baseline, preserve historical results, and do not claim PASS, evidence completion, G6 or Professor Review Ready without the corresponding evidence. No merge, journal submission, APC or external commitment is authorized.

The previous H02 evidence note's recommendation to defer other topics is superseded by the Founder's 2027-01-02 explicit order to continue all 12 workstreams in parallel.
