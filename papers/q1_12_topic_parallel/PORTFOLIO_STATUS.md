# 12 Q1 Manuscript Portfolio — Current Evidence Status

**Status:** 12 independent working manuscripts; no topic has passed G6.  
**Last updated:** 2027-01-01.

## Current verified evidence

- Five synthetic seeds × 12 topics = 72,000 structured synthetic records.
- All 60 topic JSONL files independently passed SHA-256, record-count, unique-record-ID and scenario-group split-isolation checks.
- Generator audit reports 14,400 records audited per seed with zero reported problems.
- Synthetic classical baseline plus negative control passed 5/5 seeds for C01, C02, H02, M01, M02, N01, S01, S02 and V01.
- H01 and V02 negative-control gates remain HOLD in all five seeds.
- N02 negative-control gate remains HOLD in seed 8901; four other seeds passed.
- C02 has a results-bearing working-draft update and two SVG result figures. A selector defect was corrected in source; local re-analysis yields test position/range point coverage above 95% in all five seeds, but group-bootstrap lower bounds remain below 95% in three seeds. Integrated rerun and full suite are pending.
- The integrated all-topic workflow remains HOLD/failure. Synthetic software evidence is not physical validation or journal-ready research.

## Gate status

| Gate | Current portfolio status |
|---|---|
| G0 — existing work inspected | Manuscript inventory and current evidence inspected; topic-level code/protocol review continues |
| G1 — research design and novelty clearance | HOLD — all 12 topics |
| G2 — experimental evidence generated and verified | Partial; topic-specific holds remain; C02 calibration selector correction awaits integrated rerun |
| G3 — statistical analysis completed | Partial; synthetic metrics exist, full topic-wise audit/integration remains |
| G4 — Full Paper completed | HOLD — all 12 |
| G5 — independent scientific and academic audit | HOLD — all 12 |
| G6 — ready for Professor review | **0 topics** |
| G7 — professor feedback incorporated | Not started |
| G8 — journal-specific package ready | Not started |
| G9 — Founder-authorized journal submission | Not authorized |

## Current detailed register

See [PUI89 Rolling Full-Paper Delivery Register](PUI89_ROLLING_FULL_PAPER_DELIVERY_REGISTER_20270101.md) for topic-by-topic experiment, evidence, statistics, figures, manuscript, academic audit, G6, professor queue, journal and G9 statuses.

## C02 evidence and novelty

- [C02 five-seed synthetic evidence record](evidence/C02_SYNTHETIC_5SEED_EVIDENCE_20270101.md)
- [C02 preliminary novelty screening](evidence/C02_NOVELTY_SCREENING_20270101.md)

C02's current implementation is structured synthetic projection triangulation with known correspondences; it does not evaluate image detection, RGB-D fusion or physical orchard localization. Prior work already covers multi-camera fruit triangulation and occlusion-aware multi-view localization. Novelty remains HOLD pending claim-level review.

## Publication release rule

A paper enters the Professor Review Queue immediately after that topic independently passes G6. No paper is held for portfolio-wide completion. No paper is sent, approved, or submitted without evidence and the required authorization. No paid APIs or external AI services are introduced.