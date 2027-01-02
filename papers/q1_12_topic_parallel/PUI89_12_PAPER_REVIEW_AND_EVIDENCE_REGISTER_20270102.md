# PUI89 — 12-Paper Reviewer and Evidence Register

**Revision:** 2027-01-02 reviewer refinement pass  
**Canonical source:** `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`  
**Branch:** `gpt/canonical12-synthetic-visual-evidence-20270102`  
**Evidence status:** development manuscripts; not submission-ready; no Q1 acceptance or independent scientific validation implied.

## Scope-control decision
The canonical registry remains authoritative. N02 is exclusively **Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage** under AI NOMAD. The alternate Human-Aware Navigation wording in a later execution prompt is not adopted. A scope change requires explicit Founder approval, claim-level impact review, a versioned registry update and synchronized downstream changes. The other eleven topics proceed without waiting for N02.

## Verified manuscript word counts and current document status

Counts below are raw whitespace-token counts from the current branch-head Markdown Main Papers after page-limit editing; journal-specific counting rules may differ.

| ID | Main Paper words | Internal PDF pages | Main-paper figures | Scientific evidence status | Internal reviewer outcome |
|---|---:|---:|---:|---|---|
| C01 | 5,140 | 8 | 2 | Synthetic image/structured benchmark; real orchard NOT YET EVALUATED | Major revision |
| C02 | 5,262 | 8 | 2 | Synthetic triangulation; no detector/matcher or physical orchard validation | Major revision |
| S01 | 3,917 | 6 | 2 | Synthetic baseline below majority in all ten seeds | Major revision |
| S02 | 5,192 | 8 | 3 | Synthetic signal classification below majority in seven of ten seeds; source separation unproven | Major revision |
| H01 | 4,359 | 6 | 2 | Synthetic occupancy utility; no privacy attack or real-home validation | Major revision |
| H02 | 5,105 | 7 | 2 | Ten-seed synthetic hazard/fault evidence; high UNKNOWN burden; coupling audit pending | Major revision; safety HOLD |
| N01 | 3,949 | 6 | 2 | Synthetic event-conditioned classification/regression; continuous reconstruction not tested | Major revision |
| N02 | 4,194 | 6 | 2 | PROPOSED / DOCUMENTED ONLY; no implementation or experiment | Not ready for empirical review; novelty HOLD |
| V01 | 3,507 | 5 | 2 | Synthetic scenario-state baseline below majority; no real camera validation | Major revision |
| V02 | 3,778 | 6 | 2 | Synthetic eligibility baseline; no learned asynchronous fusion validation | Major revision; novelty HOLD |
| M01 | 3,863 | 6 | 2 | Synthetic scalar scenario baseline below majority; no rider-view image test | Major revision |
| M02 | 3,942 | 6 | 2 | Simplified synthetic yaw/fault baseline; no validated vehicle dynamics | Major revision; novelty/safety HOLD |

The 12 internal PDFs use generic single-column A4 ReportLab layout. These page counts verify the requested internal eight-page ceiling only; they are not journal-template page counts and do not establish compliance with any selected journal.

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
Individual topic-specific reports are stored in `reviewer_reports/{ID}_REVIEW.md`. The C02, H02 and N01 extended reviewer-round material and detailed tables are preserved in their separate supplementary files. These are internal reviewer-style assessments, not external peer reviews.

## Document production and package verification status
- Canonical Markdown Main Papers: 12/12 PRESENT.
- Editable DOCX: 12/12 GENERATED and opened by the QA validator.
- Rendered PDF: 12/12 GENERATED; extracted text and file-size checks passed.
- Internal eight-page ceiling: 12/12 PASS (C01 7; C02 8; S01 6; S02 7; H01 6; H02 7; N01 6; N02 7; V01 6; V02 6; M01 6; M02 6).
- Supplementary folders: 12/12 PRESENT; detailed material, topic figures, configs, evidence and reviewer reports packaged where available.
- Main-paper figures: 25 embedded across the 12 DOCX files after replacing redundant portfolio-level diagrams with 12 topic-specific synthetic panels; C01 and S02 now include topic-specific figures.
- SHA-256 manifest: 298 entries; independent local re-hash found zero mismatches.
- Consolidated ZIP: integrity test PASS.
- GitHub Actions build workflow: SUCCESS; H02 priority ten-seed integrity/synthetic pipeline: SUCCESS.
- Citation/bibliography audit, journal-specific template formatting, Q1 indexing/year verification and official fee confirmation: PENDING / HOLD.
- Scientific validity, novelty clearance, real-world transfer and physical validation: NOT ESTABLISHED; see portfolio-wide blockers below..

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

## Synthetic visual completion update — 2027-01-02

A topic-specific editable SVG schematic has now been added to the Figures section of each of the 12 canonical manuscripts. Each is explicitly captioned as a synthetic schematic and not empirical data, a dataset sample, a measured observation or model-performance evidence. The complete mapping and evidence boundary are documented in `evidence/PUI89_SYNTHETIC_VISUAL_ASSET_REGISTER_20270102.md`.

The repeated portfolio-wide generic experimental-design and simulator/ground-truth illustrations were removed from the main-paper figure sequence where redundant; topic-specific architecture and results figures were retained. The rebuilt internal PDF page counts are: C01 8, C02 8, S01 6, S02 8, H01 6, H02 7, N01 6, N02 6, V01 5, V02 6, M01 6, M02 6. All 12 remain within the internal eight-page ceiling. These are generic A4 render counts, not journal-template compliance.

**Important:** The new panels improve visual explanation only. They do not resolve the scientific blockers in this register, do not convert proposed work into experiments, and do not establish Q1 submission readiness. All prior evidence caveats remain in force.
