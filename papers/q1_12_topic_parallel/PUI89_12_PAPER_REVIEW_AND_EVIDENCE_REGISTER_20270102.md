# PUI89 — 12-Paper Reviewer and Evidence Register

**Revision:** 2027-01-02 reviewer refinement pass  
**Canonical source:** `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`  
**Branch:** `gpt/q1-first-H02-N01-full-execution-20270102`  
**Evidence status:** development manuscripts; not submission-ready; no Q1 acceptance or independent scientific validation implied.

## Scope-control decision
The canonical registry remains authoritative. N02 is exclusively **Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage** under AI NOMAD. The alternate Human-Aware Navigation wording in a later execution prompt is not adopted. A scope change requires explicit Founder approval, claim-level impact review, a versioned registry update and synchronized downstream changes. The other eleven topics proceed without waiting for N02.

## Verified manuscript word counts and current document status

Counts below are raw whitespace-token counts from the current branch-head Markdown Main Papers after page-limit editing; journal-specific counting rules may differ.

| ID | Main Paper words | Internal PDF pages | Main-paper figures | Scientific evidence status | Internal reviewer outcome |
|---|---:|---:|---:|---|---|
| C01 | 5,105 | 7 | 1 | Synthetic image/structured benchmark; real orchard NOT YET EVALUATED | Major revision |
| C02 | 5,225 | 8 | 1 | Synthetic triangulation; no detector/matcher or physical orchard validation | Major revision |
| S01 | 3,895 | 6 | 3 | Synthetic baseline below majority in all ten seeds | Major revision |
| S02 | 5,155 | 7 | 2 | Synthetic signal classification below majority in seven of ten seeds; source separation unproven | Major revision |
| H01 | 4,337 | 6 | 3 | Synthetic occupancy utility; no privacy attack or real-home validation | Major revision |
| H02 | 5,426 | REBUILD PENDING | 1 | 36,000-record synthetic run; latent-hazard target separated from deterministic evidence rule; 72.59% UNKNOWN; physical validation absent | Major revision; safety HOLD |
| N01 | 4,466 | REBUILD PENDING | 1 | 6,000 correlated synthetic trajectories; sequence/frame baselines; one negative-control seed HOLD; no physical luggage validation | Major revision; scientific HOLD |
| N02 | 4,172 | 7 | 3 | PROPOSED / DOCUMENTED ONLY; no implementation or experiment | Not ready for empirical review; novelty HOLD |
| V01 | 3,485 | 6 | 3 | Synthetic scenario-state baseline below majority; no real camera validation | Major revision |
| V02 | 3,756 | 6 | 3 | Synthetic eligibility baseline; no learned asynchronous fusion validation | Major revision; novelty HOLD |
| M01 | 3,843 | 6 | 3 | Synthetic scalar scenario baseline below majority; no rider-view image test | Major revision |
| M02 | 3,920 | 6 | 3 | Simplified synthetic yaw/fault baseline; no validated vehicle dynamics | Major revision; novelty/safety HOLD |

The 12 internal PDFs use generic single-column A4 ReportLab layout. These page counts verify the requested internal eight-page ceiling only; they are not journal-template page counts and do not establish compliance with any selected journal.

## Verified experiment highlights and interpretation
- **C01:** image benchmark approximately 68.9% accuracy and 68.2% macro-F1; unseen-background and occlusion performance materially lower. Synthetic only.
- **C02:** ten-seed synthetic triangulation mean 3D error approximately 7.08 cm; P95 approximately 22.02 cm. Group-bootstrap nominal lower-bound coverage achieved in only 3/10 seeds.
- **S01:** approximately 81.88% accuracy and 61.77% macro-F1; majority approximately 95.02%, with the learner below majority in all ten seeds.
- **S02:** approximately 63.6% accuracy and 62.2% macro-F1; below majority in seven of ten seeds. Classification is not source reconstruction.
- **H01:** approximately 93.95% mean accuracy and 93.80% macro-F1 on synthetic data; no attack-based privacy evidence.
- **H02:** 36,000 synthetic records across ten seeds; deterministic evidence rule KNOWN 27.41%, UNKNOWN 72.59%; conditional sensitivity/specificity 99.65%/98.46%. The supervised latent-hazard target is now separated from the evidence-state rule; nearest-centroid accuracy 85.96%, macro-F1 85.35%, Gaussian NB 82.60%, majority 61.87%; all ten 20-permutation negative-control gates passed. High UNKNOWN burden, single-generator dependence and missing physical validation remain material limitations.
- **N01:** 6,000 correlated synthetic trajectories / 720,000 frames; nearest-centroid accuracy 97.67%, Gaussian NB 100% (over-separable generator warning), frame F1 87.46%, onset/offset MAE 45/65 ms; 9/10 negative-control gates passed, one HOLD. Physical validation and independent-generator transfer remain absent.
- **N02:** no measured results; thermal network remains proposed/documented only.
- **V01:** approximately 84.00% accuracy and 72.46% macro-F1 versus majority approximately 89.51%.
- **V02:** approximately 96.83% accuracy and 96.80% macro-F1 but only approximately 28.06% KNOWN coverage; simulator eligibility is not learned calibrated abstention.
- **M01:** approximately 82.02% accuracy and 64.43% macro-F1 versus majority approximately 93.99%; scalar synthetic data only.
- **M02:** approximately 66.27% accuracy and 65.92% macro-F1; below majority in two of ten seeds.

These results must not be described as real-world performance, physical validation, safety certification or independent replication. Deterministic seed sweeps are not independent field replications.

## Reviewer reports
Individual topic-specific reports are stored in `reviewer_reports/{ID}_REVIEW.md`. The C02, H02 and N01 extended reviewer-round material and detailed tables are preserved in their separate supplementary files. These are internal reviewer-style assessments, not external peer reviews.

## Document production and package verification status
- Canonical Markdown Main Papers: 12/12 PRESENT; H02 and N01 revised manuscripts updated after the latest document build; their DOCX/PDF regeneration is pending.
- Editable DOCX: 12/12 GENERATED in the previous build; H02 and N01 DOCX files are stale relative to revised Markdown and require rebuild.
- Rendered PDF: 12/12 GENERATED in the previous build; H02 and N01 PDFs are stale relative to revised Markdown and require rebuild.
- Internal eight-page ceiling: 12/12 PASS in the previous build (C01 7; C02 8; S01 6; S02 7; H01 6; H02 7; N01 6; N02 7; V01 6; V02 6; M01 6; M02 6); H02/N01 revised Markdown has not yet been rendered or rechecked.
- Supplementary folders: 12/12 PRESENT; detailed material, topic figures, configs, evidence and reviewer reports packaged where available.
- Main-paper figures: 27 embedded across the 12 DOCX files in the previous build; H02/N01 DOCX is stale relative to revised Markdown.
- Previous-build SHA-256 manifest: 298 entries; independent local re-hash found zero mismatches. A refreshed manifest for the H02/N01 revised source package is pending.
- Previous-build consolidated ZIP: integrity test PASS. A new consolidated ZIP is pending the H02/N01 document rebuild.
- GitHub Actions build workflow: SUCCESS on pre-H02-manuscript-revision commit; H02 priority ten-seed pipeline: SUCCESS on updated target-repair commit (36,000 records, artifact integrity verified); revised H02 DOCX/PDF build remains pending.
- Citation/bibliography audit, journal-specific template formatting, Q1 indexing/year verification and official fee confirmation: PENDING / HOLD.
- Scientific validity, novelty clearance, real-world transfer and physical validation: NOT ESTABLISHED; see portfolio-wide blockers below..

## Portfolio-wide blockers
1. Systematic literature search logs, inclusion/exclusion screening and complete claim-level prior-art review are not complete for all topics.
2. Patent-family and freedom-to-operate review is not complete; novelty remains HOLD where recorded.
3. Several models remain weaker than majority baselines or have limited coverage; these negative results must remain visible.
4. Real-world datasets, external-domain evaluation, independent ground truth and physical validation are absent or incomplete.
5. H02's previous deterministic evidence-state target coupling has been removed from the supervised latent-hazard experiment; matched-coverage per-sensor/OR/majority fusion baselines, full evidence-rule risk–coverage analysis and independent physical ground truth remain unresolved.
6. N01 has an initial temporal synthetic benchmark, but generator over-separability, one failed negative-control seed, asynchronous clocks and physical luggage validation remain unresolved; V02 asynchronous fusion and M01 rider-view image depth are also not demonstrated.
7. N02 remains a proposal only.
8. No manuscript is certified as Q1-ready, accepted, or independently validated.

## Next admissible work
Prioritize correcting task/evidence mismatch; improve or explicitly narrow weak predictive claims; complete systematic literature and patent searches; build independent ground-truth protocols; and only then prepare journal-specific DOCX/PDF versions. Do not pad word counts. Preserve the canonical 12 IDs and evidence-state progression.