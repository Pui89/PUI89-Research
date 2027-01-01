# 12-Topic International Journal Manuscript Portfolio — Current Evidence Status

**Last updated:** 2027-01-02  
**Repository:** `Pui89/PUI89-Research`  
**Working branch:** `gpt/q1-first-H02-N01-full-execution-20270102`  
**Current PR:** [#451](https://github.com/Pui89/PUI89-Research/pull/451) — Draft / not merged  
**Current PR HEAD:** `9a2a8545d865b36d7c892e894f46be3e82e04ea6`  
**Latest completed CI:** [Run #53204539588](https://github.com/Pui89/PUI89-Research/actions/runs/53204539588) — success on commit `3c5e0776d3c499377ea29a66387696c60dafd3ca`. **Latest manuscript CI:** [Run #53205809056](https://github.com/Pui89/PUI89-Research/actions/runs/53205809056) — success on manuscript commit `9ffc85f1b7867bc6776eda6e874d1a6eb257d827`; H02 priority lane and configured tests passed. The subsequent `9a2a854` commit only updates portfolio status/register text and was not separately rerun.  
**Portfolio disposition:** 12 manuscripts in development; no evidence-complete or G6 paper confirmed.

## 1. Latest verified execution

### All-12 portfolio run

- Workflow [#53200873905](https://github.com/Pui89/PUI89-Research/actions/runs/53200873905), source commit `adfd3bffb35166e81a0a020f443222622f009276`.
- Ten deterministic seeds × 1,200 records × 12 topic IDs = **144,000 synthetic records** across 120 datasets.
- Independent post-download verification: **173/173** artifact file hashes and byte counts matched; all 120 JSONL datasets had 1,200 rows; no duplicate record IDs; no scenario-group split leakage.
- All 12 negative-control statuses passed 10/10 in the artifact. The integrated metrics gate nevertheless returned HOLD because H02 had fewer than 20 KNOWN-label-bearing test groups in every seed; 11/12 topics had complete synthetic metrics per seed.
- The orchestrator's `completed_seed_count=0` is its fail-closed portfolio gate result; it does not mean datasets and metrics were not generated.
- **N02 is excluded from accepted research evidence.** The canonical registry and scope policy retain N02 as PROPOSED / DOCUMENTED ONLY and Novelty HOLD. The artifact contains N02 outputs, but they must not be used as N02 results or used to advance its evidence stage without approved scope/governance change control.

See [All-12 Ten-Seed Synthetic Evidence Audit](evidence/ALL12_TEN_SEED_SYNTHETIC_EVIDENCE_AUDIT_20270102.md). Three vector figures were added: all-topic baseline vs majority, C02 group-bootstrap coverage, and H02 KNOWN/UNKNOWN plus conditional diagnostic metrics.

### H02 dedicated priority run

- Workflow [#53201938955](https://github.com/Pui89/PUI89-Research/actions/runs/53201938955); 10 seeds × 3,600 records = **36,000 H02 synthetic records**.
- All 10 seeds had 20–29 KNOWN-label-bearing held-out groups; group-bootstrap intervals were estimable in 10/10.
- Artifact ID `18426795696`; 31/31 internal SHA-256 entries verified.
- Mean KNOWN coverage 27.41%; UNKNOWN 72.59%; conditional latent-outcome sensitivity 99.65%, specificity 98.46%; fault-diagnostic sensitivity/specificity 88.96%/89.12%; nearest-centroid accuracy 93.09% ±3.32 pp; Gaussian NB 100% in all seeds.
- Scientific gate remains HOLD: per-sensor/naive-fusion comparators, end-to-end three-state prediction, complete risk–coverage, independent physical ground truth, novelty and physical validation remain incomplete.
- The 3,600-record run is an exploratory sample-size adjustment using the same deterministic seeds after smaller runs failed the group-count criterion. It is not an independent confirmatory replication.

See [H02 Ten-Seed 3,600-Record Evidence](evidence/H02_TEN_SEED_3600_RECORD_EVIDENCE_20270102.md).

### Deterministic CI rechecks

- Run [#53203202383](https://github.com/Pui89/PUI89-Research/actions/runs/53203202383) passed the mandatory repository governance guard and configured tests. Its ten H02 dataset hashes and ten per-seed report hashes matched run #53201938955.
- Latest run [#53203819803](https://github.com/Pui89/PUI89-Research/actions/runs/53203819803) also passed the mandatory repository governance guard, compile/test suites, dossier and portfolio structural validators, and H02 priority pipeline after the manuscript expansions.
- These are CI/reproducibility rechecks, not independent scientific replications. The latest recheck #53204362072 also passed after the three SVG figures and manuscript links were added. The latest workflow still runs the H02 priority lane only; it does not re-run the full All-12 scientific portfolio.

## 2. Topic-by-topic manuscript status

Raw Markdown word counts are approximate and include headings, references and figure captions; they are not final main-text counts. Total is approximately **40,088 raw words** across the 12 manuscripts. The requested 15,000–20,000 main-text words per paper are **not yet reached**. The latest writing pass expanded prior-art analysis and cleaned DOI metadata across the 12 topic files; this does not constitute completed systematic reviews or novelty clearance.

| Topic | Raw words | Latest manuscript work and evidence boundary | Completion level |
|---|---:|---|---|
| C01 | 3,848 | 6,000-image synthetic benchmark plus separate ten-seed structured-feature baseline; no expert-validated biological maturity or real-image validation | Level 1 — FULL PAPER DRAFT |
| C02 | 4,764 | Ten-seed geometric triangulation; position-coverage group-bootstrap lower bound ≥95% in only 3/10 seeds; no RGB detector or physical orchard validation | Level 1 — FULL PAPER DRAFT |
| H01 | 3,083 | Expanded PIR/thermal privacy-related work, nuisance-source model and ten-seed synthetic occupancy baseline; no real-home privacy attack or non-linkability test | Level 1 — FULL PAPER DRAFT |
| H02 | 4,882 | 36,000-record ten-seed run; group CIs estimable; 72.59% UNKNOWN and generator-target reconstructibility remain material | Level 1 — FULL PAPER DRAFT |
| N01 | 3,195 | Expanded luggage-impact prior art and event-conditioned formulation; no continuous temporal episode reconstruction or boundary metrics | Level 1 — FULL PAPER DRAFT |
| N02 | 2,908 | Expanded thermal-observer literature and proposed RC-network/control formulation; no results accepted under canonical PROPOSED / DOCUMENTED ONLY scope | Below Level 1 — scope-locked working draft |
| M01 | 2,669 | Expanded flood-depth prior art and scalar noise model; baseline below majority reference in 10/10 seeds; no rider-view imagery or physical flood trial | Level 1 — FULL PAPER DRAFT |
| M02 | 2,780 | Expanded two-wheel roll/fault prior art and simplified yaw-residual formulation; no validated vehicle dynamics or physical riding trial | Level 1 — FULL PAPER DRAFT |
| S01 | 2,716 | Expanded quadruped traversability prior art and robot-conditioned threshold formulation; baseline below majority reference in 10/10 seeds; no physical robot validation | Level 1 — FULL PAPER DRAFT |
| S02 | 4,050 | Expanded vibration-source literature and signal decomposition formulation; baseline below majority reference in 7/10 seeds; inverse-crime risk remains | Level 1 — FULL PAPER DRAFT |
| V01 | 2,545 | Expanded vehicle-as-flood-gauge literature and scenario hazard formulation; baseline below majority reference in 10/10 seeds; no synchronized trajectories | Level 1 — FULL PAPER DRAFT |
| V02 | 2,648 | Expanded asynchronous fusion literature and explicit quality/timestamp abstention formulation; 28.06% mean coverage remains low | Level 1 — FULL PAPER DRAFT |

## 3. Completion levels

| Level | Current count |
|---|---:|
| Level 1 — FULL PAPER DRAFT | 11/12 |
| Below Level 1 — scope-locked/incomplete working draft | 1/12 (N02) |
| Level 2 — EVIDENCE-COMPLETE PAPER | **0/12** |
| Level 3 — G6-QUALIFIED | **0/12** |
| Level 4 — PROFESSOR REVIEW READY | **0/12** |

Level 1 means substantive manuscript structure and academic content exist; it does not mean the 15,000–20,000-word target is met, novelty is cleared, or the paper is submission ready. No word padding is permitted.

## 4. Cross-topic findings requiring explicit treatment

- C01's ten-seed portfolio result is a structured-parameter baseline and must not be conflated with its separate 6,000-image benchmark.
- C02's nominal point coverage is not consistently supported by group-bootstrap lower bounds.
- M01, S01 and V01 are below their majority-class references in all ten seeds.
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
| H02 synthetic priority execution and integrity | PASS; scientific gate HOLD |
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
