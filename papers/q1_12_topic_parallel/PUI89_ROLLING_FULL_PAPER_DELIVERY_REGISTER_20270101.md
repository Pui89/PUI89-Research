# PUI89 — Rolling Full-Paper Delivery Register

**Last updated:** 2027-01-01  
**Repository:** `Pui89/PUI89-Research`  
**Working branch:** `gpt/q1-statistics-evidence-remediation-20270101-clean`  
**Evidence workflow:** [Run 53113553129](https://github.com/Pui89/PUI89-Research/actions/runs/53113553129)  
**Evidence commit:** `70de17572b98f8442ed4ab84b2572e2c69580de9`  
**Portfolio status:** 12 separate working manuscripts; no G6 paper confirmed.

## Consolidated topic register

| Topic | Synthetic baseline / 5 seeds | Integrity and split audit | Statistics | Results figures | Full Paper | G1 novelty | G2 evidence | G3 statistics | G4 Full Paper | G5 academic audit | G6 Professor review | Professor queue | Journal package | G9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | 5/5 complete | PASS | In run report; manuscript integration pending | Design only | Working draft | HOLD | HOLD | HOLD | HOLD | HOLD | NO | Not queued | Not prepared | Not authorized |
| C02 | 5/5 complete | PASS | 5-seed metrics, group bootstrap; corrected local coverage analysis above 95% pointwise, group CI below 95% in 3/5; integrated rerun pending | Figures 4–5 added | Results-bearing working draft; not submission-ready | HOLD | HOLD — corrected selector not yet integrated-run verified | Partial/HOLD | HOLD | HOLD | NO | Not queued | Preliminary Q1/Q2 journal screen completed; see C02_JOURNAL_TARGET_SCREEN_20270101.md; no package/G8 | Not authorized |
| H01 | 5/5 baseline computed; negative control HOLD 5/5 | PASS | In run report; gate unresolved | Design only | Working draft | HOLD | HOLD | HOLD | HOLD | HOLD | NO | Not queued | Not prepared | Not authorized |
| H02 | 5/5 complete | PASS | In run report; manuscript integration pending | Design only | Working draft | HOLD | HOLD | HOLD | HOLD | HOLD | NO | Not queued | Not prepared | Not authorized |
| M01 | 5/5 complete | PASS | In run report; manuscript integration pending | Design only | Working draft | HOLD | HOLD | HOLD | HOLD | HOLD | NO | Not queued | Not prepared | Not authorized |
| M02 | 5/5 complete | PASS | In run report; manuscript integration pending | Design only | Working draft | HOLD | HOLD | HOLD | HOLD | HOLD | NO | Not queued | Not prepared | Not authorized |
| N01 | 5/5 complete | PASS | In run report; manuscript integration pending | Design only | Working draft | HOLD | HOLD | HOLD | HOLD | HOLD | NO | Not queued | Not prepared | Not authorized |
| N02 | 4/5 negative controls PASS; 1/5 HOLD (seed 8901) | PASS | In run report; one seed unresolved | Design only | Working draft | HOLD | HOLD | HOLD | HOLD | HOLD | NO | Not queued | Not prepared | Not authorized |
| S01 | 5/5 complete | PASS | In run report; manuscript integration pending | Design only | Working draft | HOLD | HOLD | HOLD | HOLD | HOLD | NO | Not queued | Not prepared | Not authorized |
| S02 | 5/5 complete | PASS | In run report; manuscript integration pending | Design only | Working draft | HOLD | HOLD | HOLD | HOLD | HOLD | NO | Not queued | Not prepared | Not authorized |
| V01 | 5/5 complete | PASS | In run report; manuscript integration pending | Design only | Working draft | HOLD | HOLD | HOLD | HOLD | HOLD | NO | Not queued | Not prepared | Not authorized |
| V02 | 5/5 baseline computed; negative control HOLD 5/5 | PASS | In run report; gate unresolved | Design only | Working draft | HOLD | HOLD | HOLD | HOLD | HOLD | NO | Not queued | Not prepared | Not authorized |

**Interpretation:** “5/5 complete” means the integrated synthetic classical-baseline computation completed and its negative control passed for that topic in all five seeds. It does not mean the complete research programme, G2, physical validation or Full Paper has passed. For H01 and V02 the baseline metrics exist, but the negative-control gate remains HOLD. N02 has one unresolved seed.

## Evidence-wide audit

- 5 generator seeds × 12 topics = **60 topic datasets**.
- 72,000 structured synthetic records across all topics.
- Independently recomputed SHA-256 for all 60 topic JSONL files; all matched their manifests.
- All 60 JSONL line counts matched manifest record counts.
- All five manifest hashes matched their integrated baseline reports.
- Generator audit reports: 14,400 records audited per seed; zero reported problems.
- Independently checked record-ID uniqueness and `scenario_group_id` split isolation across all 60 datasets; no split leakage found.
- Workflow outcome remains **HOLD/failure**, not portfolio PASS: H01 and V02 negative controls failed in every seed; N02 failed in one seed.

## C02 rolling release record

- Preliminary Q1/Q2 journal screen saved in [C02 journal target screen](evidence/C02_JOURNAL_TARGET_SCREEN_20270101.md). No G8 package is ready; zero-cost subscription options identified, but novelty and physical evidence remain blockers.

- Manuscript updated with actual five-seed synthetic results, group-bootstrap intervals, negative control, ablation, projection stress, uncertainty coverage and explicit limitations.
- Added editable SVG Figures 4 and 5.
- Added [C02 five-seed evidence record](evidence/C02_SYNTHETIC_5SEED_EVIDENCE_20270101.md).
- Added [C02 preliminary novelty screen](evidence/C02_NOVELTY_SCREENING_20270101.md).
- C02 mean 3D position error across seeds: 0.0708 m; mean range MAE: 0.0706 m. The original nearest-target selector produced 94.01% mean position coverage; after correcting it to choose the smallest validation scale reaching at least 95%, local re-analysis yielded 97.20% mean test position coverage and 97.67% mean range coverage. Group-bootstrap lower bounds remain below 95% in 3/5 seeds; integrated rerun and full tests are pending.
- C02 remains G1 HOLD because existing work already covers multi-camera fruit triangulation, occlusion-aware localization and multi-view fusion. Its potential benchmark/uncertainty contribution is not yet established.
- C02 is **not G6**. No professor package has been sent or placed in the review queue.

## Current blockers and next executable work

1. **G1, all topics:** canonical novelty clearance is not yet established. Build topic-specific claim-level comparison against primary papers and relevant patent families; do not replace topic scope.
2. **H01 and V02:** negative-control gate HOLD across all five seeds. Diagnose the permutation null and classifier behaviour without relaxing thresholds or marking PASS by assertion.
3. **N02:** investigate the seed-8901 negative-control failure and preserve the other four seed results.
4. **C02:** conservative selector correction committed; local re-analysis exceeds 95% point coverage, but group-bootstrap lower bounds remain below 95% in 3/5 seeds. Run the integrated pipeline and full tests before upgrading evidence status; do not claim robust calibration yet. Continue full prior-art review.
5. **Remaining ten manuscripts:** integrate only verified topic-specific outputs, then complete the missing experiments and academic review independently.
6. **Journal research:** current scope, article type, indexing/quartile by category/year, mandatory fees/APCs and zero-cost route are not yet verified for any topic.
7. **Professor review:** queue remains empty until a topic passes G6. No paper has been sent, received or approved.
8. **G9:** no journal submission is authorized.

## Authorship and release controls

International-journal versions: Nuanmanee Phromnil as first author; Olarik Surinta as second author only if genuine scholarly contribution, agreement and the journal's authorship criteria are satisfied. Career-promotion versions remain separate and exclude Olarik Surinta. No payment or journal submission without explicit Founder authorization.

## Evidence and version history

- Evidence workflow: run `53113553129`; artifact SHA-256 `9294818979b254f099fe6d1bdf7da53bfe2da9c86dcab30fb2decfaa9d3237a9`.
- C02 results manuscript update: `40bce3e64c1bd50c771339968bee3a4d4b32a629`.
- C02 evidence record: `d6c6dc4a57070b86a24aa0aa4381ac7a8a7152cc`.
- C02 Figures 4–5: `e13d2b3697d02bd97e5acea6daeae39ffce40106`, `a46bd3af3cdafd4d29a7853bfa1b1b367ccf3a0c`.
- C02 corrected evidence/figures: `dfb966b9c5eeb9f3c3ff9212d86724db52dc7207`, `accc1014ffed8f06f73d5331a7a153683242439a`, `174fb6beb7308f41914bc5be1b47d03f0b1d9df2`.
- C02 preliminary related-work update: `b74823f69ac7a6fd55bfb4ec8b8c919ea9028a8b`.
- C02 novelty screen: `75eba662aa20b9514bbc19d342bd5dc430f45308`.

**Release principle:** any topic that independently reaches G6 must be added to the Professor Review Queue immediately; it must not wait for the other 11 topics. No topic currently meets that release condition.
