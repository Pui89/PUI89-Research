# PUI89 AI-First Engineering Adoption Profile — 2026-12-20

**Repository:** Pui89/PUI89-Research  
**Portfolio standard:** [PUI89 AI-First Vibe-Coding & Engineering Standard v1.0](https://github.com/Pui89/PUI89-MOS/blob/main/governance/PUI89_AI_FIRST_VIBE_CODING_ENGINEERING_STANDARD_V1_2026-12-20.md)  
**Decision:** Founder-directed rollout of the approved engineering principles.  
**Status:** DOCUMENTED in this branch; repository-level code adoption, test execution and validation remain NOT YET VERIFIED.

## 1. Repository purpose and boundary

**PUI89 Research:** Research execution and evidence repository for the currently canonical workstreams.

This profile applies the portfolio-wide AI-first engineering standard to this repository. It does not add products, create or rename research topics, change canonical IDs, or supersede existing product, research, data-rights, privacy, security or safety policies.

## 2. Development workflow

For each bounded change:
1. Identify the existing requirement, product/research ID and acceptance criteria.
2. Use AI-assisted development for design, implementation, test generation, refactoring and documentation.
3. Keep the diff small, reviewable and reversible; isolate provider-specific code behind documented interfaces.
4. Inspect AI-generated code, dependencies, licences, provenance, privacy and security before acceptance.
5. Record revision, commands, actual test results, limitations and human approval.

AI review is assistance, not independent approval. Do not submit secrets, restricted data or private checkpoints to unapproved services.

## 3. Verification gates

Apply proportionate checks: formatting/lint, type/static analysis, dependency and secret checks where available; unit, integration, regression and property tests; reproducible configuration and results.

For high-consequence functions, add hazard analysis, independent review, fault injection and formal methods where appropriate. **Canonical registry controls topic identity and count. Synthetic ground truth must come only from deterministic simulator state, geometry, physics, sensor measurements or metadata. No human annotation, manual label correction or AI pseudo-labels. Predictions are not ground truth; unsupported labels are UNKNOWN. Report synthetic-only evidence honestly.**

A check is TESTED only after it has run against a named revision and its result is retained. A test file, workflow or proposed test plan is not evidence of a pass. Software tests do not replace hardware/field validation.

## 4. Architecture

- Keep model/provider-specific implementation behind replaceable adapters and stable contracts.
- Keep deterministic rules, safety interlocks and permission decisions outside probabilistic model outputs.
- Define schema/version compatibility, timeout, error, fallback, offline and degraded-mode behavior.
- Prefer local/offline-capable components and portable formats; avoid unnecessary abstractions.
- Do not claim provider independence until at least one alternative implementation or contract-level substitution test demonstrates it.

## 5. Research and data controls

Where research or model development occurs, follow the canonical workstream strategy and PUI89 data-admission policy. Synthetic data and deterministic labels must be reproducible, traceable and separated from physical/real-world evidence. Never promote model predictions to ground truth. Preserve UNKNOWN for unsupported labels. Do not bypass rights, provenance, privacy, origin or training-approval gates.

## 6. Zero-cost operating rule

Use free, local or offline tools by default. No paid API, paid cloud/GPU, subscription, purchase, metered CI/Actions/Codespaces, deployment or external publication without explicit Founder approval. Do not use unapproved GitHub Actions or consume metered resources. Zero-cost does not waive licensing, security, privacy or safety review.

## 7. Repository adoption checklist

- [ ] AI-assisted workflow documented for contributors.
- [ ] Existing requirements and acceptance criteria linked to changes.
- [ ] Static checks and automated tests identified; actual execution evidence recorded.
- [ ] Provider/model interfaces and replacement boundaries documented.
- [ ] Risk-specific safety, privacy and security controls reviewed.
- [ ] Synthetic/ground-truth rules applied where relevant.
- [ ] Free/local resource compliance confirmed.
- [ ] Human review and Founder approval recorded before merge/release.

## 8. Evidence status

| Area | Status | Evidence required |
|---|---|---|
| Adoption profile | DOCUMENTED | This file in merged branch |
| Existing code refactoring | NOT YET VERIFIED | Reviewed implementation diff |
| Automated checks | NOT RUN / NOT YET VERIFIED | Logs tied to commit SHA |
| Provider substitution | NOT YET VERIFIED | Contract tests / alternative adapter |
| Formal verification | NOT RUN / NOT YET VERIFIED | Proof/model-check report for selected risks |
| Product/research validation | NOT YET VERIFIED | Independent, task-specific evidence |

This profile records the rollout requirements; it does not assert that code has been refactored, checks have passed, a model has been trained, or a physical product has been built or validated.

## 9. Change control

Use a feature branch and Draft Pull Request. Do not merge, deploy, publish, spend money or activate a physical system without the required explicit approval. The canonical registries and existing gates remain authoritative.


## 10. PUI89 360° Engineering lifecycle integration

This adoption profile is supplemented by [PUI89 360° Engineering](PUI89_360_DEGREE_ENGINEERING_STANDARD_V1_2026-12-22.md), which governs the full product lifecycle across all six products. AI-assisted development and optimization must preserve primary task quality and satisfy the non-regression contract. Safety, cybersecurity, privacy and reliability are hard gates; energy, latency or cost improvements cannot compensate for a failed hard gate. Product-specific experiment overlays are maintained in the existing twelve canonical research dossiers. This link documents the policy only; adoption and validation remain NOT YET VERIFIED.
