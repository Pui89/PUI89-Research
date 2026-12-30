# Founder-approved scope amendment — Coconut three-paper research portfolio

**Approval date:** 30 December 2026  
**Authority:** Explicit Founder instruction in this conversation to resolve the coconut-paper scope conflict and implement all three manuscripts.  
**Repository:** Pui89/PUI89-Research  
**Change type:** Controlled scope clarification and sub-study authorization; no new canonical topic ID.

## Decision

Retain the canonical portfolio invariant of **six products and twelve active research-topic IDs**. Do not create C03, a thirteenth topic, or a seventh product.

The three coconut manuscripts are approved as a coordinated, synthetic-only publication workstream nested under the existing Coconut Harvest AI topics:

| Manuscript | Approved relationship | Scope boundary |
|---|---|---|
| Paper 01 — external appearance classification | C01 primary study | External appearance groups only; no biological maturity, internal quality, cultivar, or harvest-readiness inference. |
| Paper 02 — 3D localization and robotic reachability | C02 primary study plus C02-R reachability sub-study | C02 supplies deterministic 3D target localization and geometric reconstruction. C02-R evaluates reachability only for an explicitly specified robot model, kinematic chain, joint limits, collision geometry, and safety margins. |
| Paper 03 — safety-aware harvest planning and fault recovery | C02-S system-level safety/recovery sub-study, integrating C02/C02-R outputs | Synthetic-orchard planning, safety invariants, deterministic fault injection, safe stop, retreat, and guarded recovery. It is not a new canonical topic ID and makes no physical safety or certification claim. |

## Canonical-topic interpretation

1. **C01 remains unchanged** and is the canonical anchor for Paper 01.
2. **C02 retains its canonical title and primary localization/geometry ground truth.** Its approved coconut workstream now includes two explicitly subordinate application sub-studies: C02-R (geometric reachability) and C02-S (safety-aware planning and fault recovery).
3. C02-R and C02-S are manuscript work packages, not new topic IDs, not independently counted portfolio topics, and not separate products.
4. Localization output alone does not establish reachability, collision-free manipulation or safe harvesting. The new sub-studies evaluate those properties independently; they may not infer them from localization scores.
5. No results, novelty clearance, implementation, training, testing, independent validation, physical validation, regulatory compliance, or safety certification are granted by this scope approval.

## Mandatory evidence gates

- C01: frozen operational appearance taxonomy, deterministic parameter-to-label rules, generator/renderer version, seed/scene manifests, leakage-resistant split, baselines, ablations, uncertainty and complete run logs.
- C02: declared world and robot coordinate frames, units, transforms, mesh provenance, camera calibration, independent transform checks, deterministic geometry records and uncertainty.
- C02-R: declared robot kinematic model, joint limits, tool pose constraints, collision geometry, safety margins, boundary-case tests, false-reachable accounting and model-specific conclusions.
- C02-S: hazard analysis assumptions, explicit safety invariants, fail-safe state machine, fault catalogue, deterministic fault injection, safe-stop/retreat/recovery preconditions, unsafe-restart metric and failure reporting.
- All papers: source and dependency rights review, China-origin technology exclusion, reproducible environment specification, predeclared analysis, raw machine-readable outputs, script-generated figures, statistical uncertainty, independent review, author/affiliation permissions and target-journal compliance.

## Publication status

The three documents are **expanded research protocols/manuscript drafts**, not completed empirical papers. Results sections must remain explicitly pending until the experiments are actually run and evidence is reviewed. Related-work references must be added only after source-level literature appraisal; no citations, metrics, plots, or results may be fabricated.

## Change control

This approval authorizes the controlled clarification above only. Any further change to product ownership, canonical topic IDs, canonical titles, or the six-product/twelve-topic invariant requires a new explicit Founder approval and synchronized registry update.
