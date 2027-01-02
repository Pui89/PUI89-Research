# PUI89 Phase 5 — Advisor Review Release Register

**As-of HEAD:** `5c6e38b3f962532e13fa30d6246cf27d4edb036b` (register commit will advance HEAD)  
**PR:** #451 — keep OPEN / DRAFT / UNMERGED  
**Authority:** Canonical 12-Topic Registry v1.3  
**Release rule:** An advisor-review classification is not journal-submission readiness. N02 remains proposed-only. A paper marked MAJOR REVISION is not included as a completed advisor-ready paper.

## Portfolio disposition

| Rank | Topic | Evidence-backed assessment | Classification | Send now? |
|---:|---|---|---|---|
| 1 | C01 | Complete substantive draft; 6,000-image synthetic benchmark; group-disjoint splits; five seeds; nuisance-specific holdouts; bootstrap and ablation. Construct validity, real-world transfer, novelty and full reference audit remain open. | **ADVISOR-READY WITH DISCLOSED LIMITATIONS** | **YES — advisor critique only** |
| 2 | C02 | Five-seed synthetic triangulation; mean 3D error 7.08 cm, P95 22.02 cm; corrected point coverage averages 97.20%, but group-bootstrap lower bound misses 95% in 3/5 seeds; known correspondences and fixed calibration. | MAJOR REVISION | Optional early methods discussion only; not a completed release |
| 3 | N01 | Ten-seed temporal synthetic trajectories (6,000 sequences / 720,000 frames); onset/offset metrics exist, but one negative-control gate failed; perfect Gaussian NB and very high scores indicate generator separability; independent generator and async fault tests absent. | MAJOR REVISION | No as completed paper |
| 4 | H02 | 36,000 synthetic records; conditional sensitivity/specificity high but KNOWN coverage 27.41% and UNKNOWN 72.59%; target/input coupling and matched fusion/risk-coverage baselines unresolved. | MAJOR REVISION | No as completed paper |
| 5 | H01 | Ten-seed synthetic occupancy baseline; no linkage/attribute-inference attack, privacy–utility frontier or demonstrated privacy guarantee. | MAJOR REVISION | No |
| 6 | S01 | Ten-seed synthetic learner below majority reference in all ten seeds. | MAJOR REVISION | No |
| 7 | S02 | Synthetic source-mixture classifier below majority in 7/10 seeds; inverse-crime risk and no independent mixture/physical source signals. | MAJOR REVISION | No |
| 8 | V02 | High synthetic accuracy but only 28.06% mean KNOWN coverage; UNKNOWN is a fixed eligibility rule, not calibrated learned abstention. | MAJOR REVISION | No |
| 9 | V01 | Ten-seed synthetic scenario classifier below majority in all ten seeds; no raw road imagery or calibrated road/water geometry. | MAJOR REVISION | No |
| 10 | M01 | Ten-seed scalar synthetic baseline below majority; no rider-view imagery or metric-depth GT. | MAJOR REVISION | No |
| 11 | M02 | Simplified yaw/fault synthetic baseline; no validated two-wheel/rider dynamics or physical fault injection. | MAJOR REVISION | No |
| 12 | N02 | Proposed thermal model only; no accepted implementation, parameter identification, experiments or numerical results; novelty HOLD. | PROPOSED | No |

## First release

Only C01 is classified as advisor-ready in this pass. Its complete manuscript remains at `papers/q1_12_topic_parallel/C01.md`. Its detailed review is `papers/q1_12_topic_parallel/reviewer_reports/C01_REVIEW.md`; the one-page brief is `docs/q1-publication/advisor-review/C01_ADVISOR_BRIEF.md`.

C02 and N01 are the next work priorities because they have topic-specific evidence packages and substantive manuscripts, but their scientific gates are not passed. H02 remains a separate high-priority repair lane; workflow success does not clear its evidence limitations.

## Cross-portfolio status

- Full manuscript sections: present in 12/12 source drafts; this is not equivalent to 12 completed scientific papers.
- Advisor-ready papers: **1/12** (C01, with disclosed limitations).
- Major revision: **10/12** (C02, S01, S02, H01, H02, N01, V01, V02, M01, M02).
- Proposed: **1/12** (N02).
- G1 novelty clearance: **0/12 established**.
- Q1 journal-specific submission-ready: **0/12 established**.
- Current Q1 candidate matrix is preliminary SJR 2025 screening only; indexing/year, article type, official author template, page limits and fee routes are not fully verified.
- No author identity, affiliation, CRediT contribution, funding, conflict, ethics or approval declaration is invented; author confirmation remains required.

## Release integrity

This register does not replace or overwrite the existing 12-paper Release Candidate. It is an additive Phase 5 status record. The next release must contain only files that pass their individual advisor-review gates, with source manuscript, review PDF, editable source, brief, evidence and SHA-256 manifest tied to one exact commit.
