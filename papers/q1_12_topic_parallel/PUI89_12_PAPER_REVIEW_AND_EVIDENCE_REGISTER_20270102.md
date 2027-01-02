# PUI89 — 12-Paper Reviewer and Evidence Register

**Revision:** 2027-01-02 reviewer refinement pass  
**Canonical source:** `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`  
**Branch:** `gpt/q1-first-H02-N01-full-execution-20270102`  
**Evidence status:** development manuscripts; not submission-ready; no Q1 acceptance or independent scientific validation implied.

## Scope-control decision
The canonical registry remains authoritative. N02 is exclusively **Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage** under AI NOMAD. The alternate Human-Aware Navigation wording in a later execution prompt is not adopted. A scope change requires explicit Founder approval, claim-level impact review, a versioned registry update and synchronized downstream changes. The other eleven topics proceed without waiting for N02.

## Verified manuscript word counts after reviewer refinement
Counts were computed from the actual Markdown files at the branch head after the reviewer-round additions. They are raw whitespace-token counts and may differ from journal word-count rules.

| ID | Words | Evidence status | Reviewer outcome |
|---|---:|---|---|
| C01 | 5,094 | Synthetic image/structured benchmark; real orchard NOT YET EVALUATED | Major revision |
| C02 | 6,147 | Synthetic triangulation; no detector/matcher or physical orchard validation | Major revision |
| S01 | 3,895 | Synthetic baseline below majority in all ten seeds | Major revision; predictive advantage unsupported |
| S02 | 5,133 | Synthetic signal classification below majority in seven of ten seeds | Major revision; source separation unproven |
| H01 | 4,337 | Synthetic occupancy utility; no privacy attack or real-home validation | Major revision; privacy guarantee unsubstantiated |
| H02 | 6,006 | Ten-seed synthetic hazard/fault evidence; high UNKNOWN burden; coupling audit pending | Major revision; safety HOLD |
| N01 | 4,343 | Synthetic event-conditioned classification/regression; continuous reconstruction not tested | Major revision |
| N02 | 4,172 | PROPOSED / DOCUMENTED ONLY; no implementation or experiment | Not ready for empirical review; novelty HOLD |
| V01 | 3,485 | Synthetic scenario-state baseline below majority; no real camera validation | Major revision |
| V02 | 3,756 | Synthetic eligibility baseline; no learned asynchronous fusion validation | Major revision; novelty HOLD |
| M01 | 3,843 | Synthetic scalar scenario baseline below majority; no rider-view image test | Major revision |
| M02 | 3,920 | Simplified synthetic yaw/fault baseline; no validated vehicle dynamics | Major revision; novelty/safety HOLD |

## Verified experiment highlights and interpretation
- **C01:** image benchmark approximately 68.9% accuracy and 68.2% macro-F1; unseen-background and occlusion performance materially lower. Synthetic only.
- **C02:** ten-seed synthetic triangulation mean 3D error approximately 7.08 cm; P95 approximately 22.02 cm. Group-bootstrap nominal lower-bound coverage achieved in only 3/10 seeds.
- **S01:** approximately 81.88% accuracy and 61.77% macro-F1; majority approximately 95.02%, with the learner below majority in all ten seeds.
- **S02:** approximately 63.6% accuracy and 62.2% macro-F1; below majority in seven of ten seeds. Classification is not source reconstruction.
- **H01:** approximately 93.95% mean accuracy and 93.80% macro-F1 on synthetic data; no attack-based privacy evidence.
- **H02:** 36,000 deterministic synthetic records across ten seeds; mean KNOWN coverage approximately 27.41%, UNKNOWN approximately 72.59%; conditional latent-outcome sensitivity approximately 99.65%, specificity approximately 98.46%. Coverage burden and target/input coupling remain material limitations.
- **N01:** five-seed synthetic event-conditioned experiment; one observation per sequence does not establish continuous temporal reconstruction.
- **N02:** no measured results; thermal network remains proposed/documented only.
- **V01:** approximately 84.00% accuracy and 72.46% macro-F1 versus majority approximately 89.51%.
- **V02:** approximately 96.83% accuracy and 96.80% macro-F1 but only approximately 28.06% KNOWN coverage; simulator eligibility is not learned calibrated abstention.
- **M01:** approximately 82.02% accuracy and 64.43% macro-F1 versus majority approximately 93.99%; scalar synthetic data only.
- **M02:** approximately 66.27% accuracy and 65.92% macro-F1; below majority in two of ten seeds.

These results must not be described as real-world performance, physical validation, safety certification or independent replication. Deterministic seed sweeps are not independent field replications.

## Reviewer reports
Individual topic-specific reports are stored in `reviewer_reports/{ID}_REVIEW.md`. The reviewer-round refinements are appended to each manuscript as a topic-specific section. These are internal reviewer-style assessments, not external peer reviews.

## Document production status
- 12 canonical Markdown manuscript files: PRESENT and branch-verified.
- 12 standalone DOCX files: NOT GENERATED / NOT VERIFIED.
- 12 readable PDF files: NOT GENERATED / NOT VERIFIED.
- 12 complete supplementary packages: NOT YET ASSEMBLED.
- Per-paper reviewer reports: PRESENT in Markdown.
- Master register: PRESENT.
- Consolidated ZIP and SHA-256 release manifest: NOT GENERATED.
- Automated citation/bibliography audit and journal-specific formatting: PENDING.

## Portfolio-wide blockers
1. Systematic literature search logs, inclusion/exclusion screening and complete claim-level prior-art review are not complete for all topics.
2. Patent-family and freedom-to-operate review is not complete; novelty remains HOLD where recorded.
3. Several models remain weaker than majority baselines or have limited coverage; these negative results must remain visible.
4. Real-world datasets, external-domain evaluation, independent ground truth and physical validation are absent or incomplete.
5. H02 target/input coupling and fusion-baseline questions remain unresolved.
6. N01 temporal reconstruction, V02 asynchronous fusion and M01 rider-view image depth are not yet demonstrated by their current synthetic scalar/eligibility experiments.
7. N02 remains a proposal only.
8. No manuscript is certified as Q1-ready, accepted, or independently validated.

## Next admissible work
Prioritize correcting task/evidence mismatch; improve or explicitly narrow weak predictive claims; complete systematic literature and patent searches; build independent ground-truth protocols; and only then prepare journal-specific DOCX/PDF versions. Do not pad word counts. Preserve the canonical 12 IDs and evidence-state progression.