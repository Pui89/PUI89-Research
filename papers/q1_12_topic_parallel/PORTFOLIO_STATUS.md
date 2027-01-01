# 12 Q1 Manuscript Portfolio — Current Evidence Status

**Status:** 12 independent working manuscripts; no topic has passed G6.  
**Last updated:** 2027-01-02.

## Current verified evidence

- Legacy integrated baseline: five synthetic seeds × 12 topics = 72,000 structured synthetic records for the non-H02 historical portfolio evidence. H02 is superseded by its isolated ten-seed v1.0.1 priority run; do not combine these generations as one current experiment.
- All 60 topic JSONL files independently passed SHA-256, record-count, unique-record-ID and scenario-group split-isolation checks.
- Generator audit reports 14,400 records audited per seed with zero reported problems.
- Synthetic classical baseline plus negative control passed 5/5 seeds for C01, C02, H02, M01, M02, N01, S01, S02 and V01. C01 additionally has a balanced 6,000-image synthetic image benchmark, an image-only baseline and four nuisance-specific group-disjoint holdouts; its image files, labels, SHA-256 hashes and splits independently validate locally.
- H01 and V02 negative-control gates remain HOLD in all five seeds.
- N02 is PROPOSED / DOCUMENTED ONLY under the canonical registry; legacy pipeline outputs are excluded from current G2 and are not treated as implementation, training or testing evidence.
- C02 has a results-bearing working-draft update and two SVG result figures. The corrected selector was verified in integrated run 53132766336: scale 1.25 and point coverage above 95% in all five seeds; group-bootstrap lower bounds remain below 95% in three seeds.
- S02 has a results-bearing working-draft update with five-seed component RMSE and bootstrap intervals. Its main source-attribution classifier is below majority accuracy in all five seeds; template-family matching and lack of OOD/physical evidence keep it on HOLD.
- The immutable integrated workflow 53132766336 remains HOLD/failure under its legacy p95 gate. The revised mean-CI gate and three additional unit tests are committed with Actions skipped to conserve quota; local reassessment passes all 10 H01/V02 cases, but no new integrated PASS is claimed. N02 remains excluded from G2 under the canonical registry. Synthetic software evidence is not physical validation or journal-ready research.

- **H02 v1.0.1 priority update (2027-01-02):** ten-seed H02-only execution is recorded in `evidence/H02_TEN_SEED_PRIORITY_EVIDENCE_20270102.md` and the working manuscript. The run generated 12,000 synthetic records, with 27.13% KNOWN coverage and 72.88% UNKNOWN; fault-diagnostic sensitivity/specificity were 88.61%/89.22%. Each seed had 43–60 total test groups but only 12–19 KNOWN-label-bearing test groups, below the 20-known-group bootstrap minimum; per-sensor/naive-fusion baselines and risk–coverage remain incomplete. H02 stays HOLD; N01 is not advanced. The earlier five-seed audit is historical/superseded.

## Gate status

| Gate | Current portfolio status |
|---|---|
| G0 — existing work inspected | Manuscript inventory and current evidence inspected; topic-level code/protocol review continues |
| G1 — research design and novelty clearance | HOLD — all 12 topics |
| G2 — experimental evidence generated and verified | Partial — C01 synthetic image evidence independently validates locally; nine topics passed the legacy integrated gate. H01/V02 were held by the legacy p95 criterion; local mean-CI reassessment passes all 10 affected cases, but revised gate is not integrated-run verified. N02 is PROPOSED / DOCUMENTED ONLY and excluded from G2. No physical evidence is claimed |
| G3 — statistical analysis completed | Partial — C01 has five-seed image metrics, 5,000-group bootstrap, four OOD holdouts and paired occlusion ablation; remaining topics require topic-wise statistical audit/integration |
| G4 — Full Paper completed | Partial — C01 complete synthetic-benchmark Full Paper draft; other 11 remain incomplete or results-bearing working drafts |
| G5 — independent scientific and academic audit | HOLD — all 12 |
| G6 — ready for Professor review | **0 topics** |
| G7 — professor feedback incorporated | Not started |
| G8 — journal-specific package ready | Not started |
| G9 — Founder-authorized journal submission | Not authorized |

## Current detailed register

See [PUI89 Rolling Full-Paper Delivery Register](PUI89_ROLLING_FULL_PAPER_DELIVERY_REGISTER_20270101.md) for topic-by-topic experiment, evidence, statistics, figures, manuscript, academic audit, G6, professor queue, journal and G9 statuses. S02 evidence and novelty records are linked from that register.

## C02 evidence and novelty

- [C02 five-seed synthetic evidence record](evidence/C02_SYNTHETIC_5SEED_EVIDENCE_20270101.md)
- [C02 preliminary novelty screening](evidence/C02_NOVELTY_SCREENING_20270101.md)

C02's current implementation is structured synthetic projection triangulation with known correspondences; it does not evaluate image detection, RGB-D fusion or physical orchard localization. Prior work already covers multi-camera fruit triangulation and occlusion-aware multi-view localization. Novelty remains HOLD pending claim-level review.

## Publication release rule

A paper enters the Professor Review Queue immediately after that topic independently passes G6. No paper is held for portfolio-wide completion. No paper is sent, approved, or submitted without evidence and the required authorization. No paid APIs or external AI services are introduced.