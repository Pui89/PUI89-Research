# PUI89 Research Selection Policy — Research Quality over Topic Count

**Policy date:** 2026-12-18  
**Status:** APPROVED FOR ADOPTION; implementation proposed on a separate branch  
**Scope:** PUI89 AI research portfolio, including all product workstreams and candidate research topics.

## 1. Governing principle

PUI89 selects research topics by research quality, defensible novelty, scientific value, and feasibility—not by a predetermined topic count.

The former 12-topic portfolio is a screening inventory, not a quota. PUI89 is not required to retain 12 topics, one topic per product, or any minimum number of papers. A smaller portfolio is acceptable when it represents stronger research.

## 2. Mandatory selection rules

1. **No quota:** Do not create, retain, or broaden a topic merely to reach 12 topics or to fill a product category.
2. **Reject repetition:** Stop a formulation when closely related prior work already addresses substantially the same research question, method, and evaluation claim.
3. **Reframe only with a substantive gap:** A revised topic must identify a specific unresolved limitation and a meaningful methodological or scientific contribution. Renaming the topic, changing the device, sensor, dataset, or application domain alone is not novelty.
4. **Allow replacement:** A rejected topic may be replaced by a genuinely stronger candidate. A replacement does not inherit the rejected topic's novelty status or evidence.
5. **Product coverage is optional:** No product is entitled to a research paper. Select only products with defensible AI research questions.
6. **Evidence before claims:** Search absence is not proof of novelty. Do not mark a topic NOVELTY PASS until the closest related work has been compared using accessible full text where available, including research question, method, data, baselines, evaluation, limitations, and publication/preprint status.
7. **Feasibility is mandatory:** The research must have a credible evaluation path, reproducible experiments, and a feasible ground-truth strategy. PUI89's no-human-annotation and no-pseudo-label requirements remain in force. Permitted ground truth must come from simulator states/geometry, physics, sensor measurements, deterministic rules, or traceable metadata. AI predictions are not ground truth; unsupported cases remain UNKNOWN.
8. **Resource constraints remain:** Preserve PUI89's zero-cost constraint and existing data rights, provenance, privacy, and security requirements. Do not assume paid datasets, APIs, cloud compute, or services.
9. **No premature completion claims:** Proposed, screened, approved, implemented, trained, tested, and validated are distinct evidence states. Never claim an experiment or validation was completed unless its evidence exists.
10. **Canonical registry integrity:** This policy does not silently rewrite or delete the existing canonical 12-topic registry. The registry remains the historical naming/reference baseline until a separately reviewed registry update is approved. Screening outcomes and replacements must be recorded explicitly; old IDs/titles must not be silently repurposed.

## 3. Required decision states

| State | Meaning |
|---|---|
| NEW CANDIDATE | A newly identified research question awaiting screening. |
| HOLD | Evidence is incomplete; no novelty conclusion is justified. |
| REFRAME | The current formulation is weak or overlapping, but a materially different research gap may exist. |
| REJECT | The formulation is too similar to prior work, lacks a defensible gap, or is not feasible. |
| NOVELTY PASS | The documented related-work comparison supports a specific, defensible novelty claim. This is not approval to train or a claim of validation. |

A NOVELTY PASS requires a written evidence record. It must not be inferred from a search-result count or from failure to find an identical title.

## 4. Minimum novelty evidence record

For each candidate, record:

- One narrow research question and the exact problem boundary.
- The closest prior papers and their publication dates/venues; include relevant preprints and adjacent-domain work.
- Full-text inspection status and any access limitations.
- A comparison of problem, assumptions, method, inputs, ground truth, datasets, baselines, metrics, and reported limitations.
- The precise difference from the closest work and why it matters scientifically.
- A falsifiable hypothesis and experiments capable of disproving the proposed contribution.
- Ground-truth provenance and how unknown/unobservable cases are handled.
- Reproducibility, compute, data-rights, privacy, and zero-cost feasibility.
- Decision, rationale, reviewer/date, and links or citations to evidence.

If full text is unavailable for a critical closest paper, keep the candidate on HOLD unless the missing evidence is immaterial and that judgement is documented.

## 5. Portfolio operating procedure

1. Discover candidate problems without assuming a fixed number.
2. Screen for direct and adjacent prior work.
3. Reject or reframe overlapping formulations.
4. Deep-audit the closest related work for surviving candidates.
5. Test novelty, scientific value, ground-truth feasibility, and reproducibility.
6. Approve only candidates with a documented NOVELTY PASS and a separate feasibility decision.
7. Update the portfolio registry only through a reviewed change; preserve historical IDs and decisions.

## 6. Immediate application

Apply this policy to the existing PUI89 canonical 12-topic inventory. The earlier broad screen is preliminary and does not confer NOVELTY PASS on any topic. Candidates previously prioritized for deeper review remain HOLD until their full-text novelty audits are complete. Any topic that fails the audit is to be rejected or substantively reframed; do not retain it to preserve the count.

## 7. Non-goals

This policy does not itself:
- assert that any current PUI89 topic is novel;
- approve a paper, dataset, model, training run, or product;
- authorize human annotation or pseudo-labeling;
- change canonical topic titles or IDs;
- authorize merging this change into the base branch, deployment, or other repository changes.

---
**Adoption principle:** Research quality over topic count. No quota. No forced topics. No novelty claims without evidence.
