# Coconut three-paper manuscript implementation audit — 30 December 2026

**Repository:** Pui89/PUI89-Research  
**Current default branch:** main  
**Current main commit checked:** 2424f2998eb8703be0b0adfb62309532b16a9707  
**Historical CI commit checked:** ca216c67a95496062c6681aa89c8bd6f481263b5 on `q1-12-topic-implementation-sprint-2026-12-29`  
**Status:** Documentation implementation recorded; historical CI checks passed on a different, diverged commit; current-main execution and empirical gates remain open.

## Scope resolution

The Founder-approved amendment preserves six products and twelve canonical topic IDs. C01 anchors Paper 01. C02 anchors Paper 02 and its subordinate C02-R geometric reachability study. C02-S is a system-level safety/recovery study integrating C02/C02-R outputs. Neither work package is a new topic ID. Localization evidence is explicitly not treated as reachability or safety evidence.

## Implemented documentation

- Founder-approved scope amendment and change-control boundaries.
- Canonical registry updated to version 1.3 and cross-linked to the amendment.
- Topic naming/scope policy updated with the approved workstream interpretation.
- Canonical research protocol updated with C02-R and C02-S methods, automatic GT, metrics and boundaries.
- Three manuscripts expanded to include abstract, keywords, introduction, literature-review plan, research gap status, objectives/questions, materials and methods, equipment/computing/software recording requirements, evaluation, statistical analysis, results status, figure/table plan, discussion framework, limitations, conclusion status, declarations, references status and supplementary materials.
- Portfolio README and top-level entry point synchronized.

## Verification matrix

| Check | Status | Evidence / limitation |
|---|---|---|
| Scope conflict decision | PASS — documentation decision | Founder approval is recorded in the amendment. |
| 6-product / 12-topic invariant | PASS — historical CI commit only | Governance Guard reported 12 canonical topic IDs on commit `ca216c6`; current main has not been rerun. |
| Three exact paper titles | PASS — documentation | Preserved in English and Thai. |
| Required manuscript sections | PASS — documentation | Present in each manuscript. |
| Results integrity | PASS — documentation | Results marked NOT RUN / NOT AVAILABLE; no fabricated values. |
| Equipment/software integrity | PASS — documentation | Actual environment must be recorded from run logs; none invented. |
| Historical Governance Guard | PASS — not current main | GitHub Actions run `52776376936`, job `163354169750`: `PUI89 GOVERNANCE GUARD: PASS; 12 canonical topic IDs`. |
| Historical Python / Unit Tests | PASS — not current main | Same run, job `163354169415`: `450 passed, 46 subtests passed in 34.74s`. |
| Historical dossier/config validators | PASS — not current main | Same run, job `163354170336`: dossier, experiment-config and independent-reference validators reported 12 topics and no errors. |
| Current-main Governance Guard | NOT RUN | Current main SHA `2424f29` has no associated push workflow run in the inspected results. |
| Current-main Python / Unit Tests | NOT RUN | Historical test result cannot be transferred to current main. |
| Full 12-topic × 10-seed synthetic portfolio | NOT RUN | Historical run's full-portfolio job was SKIPPED. No new synthetic experiment outputs were found/verified. |
| Workflow dispatch | BLOCKED | The connected GitHub toolset exposes workflow-run reads and job reruns, but no create-workflow-dispatch action. GitHub's dispatch API requires Actions:write permission; no supported action is available here. |
| Current-main structural validation | NOT RUN | Historical validators passed on a different commit; current-main rerun unavailable. |
| Local links | NOT RUN | Repository runtime unavailable in this execution. |
| Literature / novelty review | HOLD — preliminary discovery only | Related coconut maturity, occlusion-aware cluster detection, robotic harvesting perception, and synthetic-agriculture ground-truth literature was found. No complete claim-by-claim full-text review or novelty clearance has been completed. |
| Data rights / provenance | NOT VERIFIED | No dataset intake approval asserted. |
| Generators / experiments / statistics | NOT RUN | No raw experiment outputs. |
| Independent / physical validation | NOT RUN | No such evidence supplied. |
| Journal submission readiness | BLOCKED | Evidence, references, authorship declarations and target-journal requirements remain. |

## Preliminary literature discovery — not a completed review

The following directly relevant work was identified and must be assessed in the full literature review:

1. Divyanth et al. (2022), *Detection of Coconut Clusters Based on Occlusion Condition Using Attention-Guided Faster R-CNN for Robotic Harvesting*, Foods 11(23), 3903. DOI: https://doi.org/10.3390/foods11233903. It reports manually annotated real orchard images and occlusion-aware coconut-cluster detection.
2. Fu et al. (2025), *Integrated detection of coconut clusters and oriented leaves using improved YOLOv8n-obb for robotic harvesting*, Computers and Electronics in Agriculture 231, 109979. DOI: https://doi.org/10.1016/j.compag.2025.109979. It addresses joint coconut-cluster and oriented-leaf detection for harvesting paths.
3. Mandava et al. (2024), *Identifying the maturity level of coconuts using deep learning algorithms*, Materials Today: Proceedings 103, 410–414. DOI: https://doi.org/10.1016/j.matpr.2023.09.071.
4. Zhang et al. (2023), *Developing non-invasive 3D quantificational imaging for intelligent coconut analysis system with X-ray*, Plant Methods 19, 24. DOI: https://doi.org/10.1186/s13007-023-01002-4.
5. A 2026 review, *From 2D image synthesis to 3D scene generation: a comprehensive review of synthetic data for agricultural vision*, discusses ground-truth strategies and label verification. DOI: https://doi.org/10.1007/s10462-026-11658-8.
6. A recent digital-twin coconut-harvesting study describes kinematics-aware control, RL fine-motion refinement and trajectory recovery. DOI: https://doi.org/10.1002/rob.70385.

These sources demonstrate that broad claims such as "first AI coconut maturity classifier", "first coconut cluster detector", or "first synthetic agricultural ground truth" are not supportable without a narrower, source-level comparison. Potential differentiation must be tested around deterministic simulator-state-derived 3D labels, geometric reachability evaluation, and auditable safety/fault-recovery protocols. These are candidate research gaps, not established novelty claims.

## Required next evidence

1. Run Governance Guard and full Python tests against the exact current main SHA.
2. Execute the approved synthetic generators and save immutable configs, seeds, logs, outputs and hashes; report per-topic/per-seed coverage.
3. Complete source-level literature review, claim matrix and novelty assessment for each paper.
4. Review all dataset/software/model rights and technology-origin constraints.
5. Obtain verified author contributions, affiliations and permissions.
6. Perform independent review; physical validation is required before any physical-performance or safety claim.

## Final decision

**DOCUMENTATION SCOPE CONFLICT:** RESOLVED by approved controlled clarification.  
**MANUSCRIPT STRUCTURE:** IMPLEMENTED in the three public drafts.  
**HISTORICAL GOVERNANCE / PYTHON EXECUTION:** PASS on commit `ca216c6` only; not evidence for current main.  
**CURRENT-MAIN GOVERNANCE / PYTHON EXECUTION:** NOT RUN.  
**EMPIRICAL RESULTS / NOVELTY / PHYSICAL VALIDATION:** OPEN; no completion claim.

Do not mark the three papers as experimentally complete or journal-submission-ready until the required evidence is committed and reviewed.
