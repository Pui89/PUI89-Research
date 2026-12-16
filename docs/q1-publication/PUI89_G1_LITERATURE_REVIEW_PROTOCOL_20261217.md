# PUI89 G1 Literature Review Protocol

**Version:** 1.0  
**Date:** 17 December 2026  
**Status:** DOCUMENTED / PROPOSED — protocol not yet fully executed.

## Objective

Determine whether each of the 12 proposed research topics has a defensible, evidence-backed gap and a distinct contribution relative to the closest published and preprint work.

## Review questions

1. What exact task, target, operating context and ground-truth source have already been studied?
2. Which methods, baselines, datasets, metrics and test conditions are established?
3. What limitations are explicitly acknowledged or demonstrated?
4. Is the proposed PUI89 difference genuinely distinct, measurable and relevant, or merely a new dataset/model/product label?
5. Can the proposed contribution be evaluated with PUI89's no-human-annotation/no-pseudo-label GT policy and zero-cost compute constraints?

## Search sources

Use scholarly indexes and primary publisher/DOI pages. Candidate sources include Crossref, OpenAlex, Semantic Scholar, arXiv, PubMed/PMC, IEEE Xplore, ACM Digital Library, SpringerLink, ScienceDirect, Wiley and relevant society journals. Search results are discovery aids; publisher/DOI full text is preferred for claim verification.

## Search procedure

1. Freeze the topic's operational definition, RQ, key concepts and exclusions.
2. Build 3–6 query families per topic: exact task; synonyms; method/GT; application domain; uncertainty/safety/fault; review/survey.
3. Search a minimum of two scholarly indexes and primary publisher pages; record query, date, index, filters and result count.
4. Deduplicate by DOI/title; retain preprints and published versions with relationship noted.
5. Screen title/abstract, then full text where legally accessible. Record exclusion reason.
6. Backward-chain references of closest papers and forward-chain citing papers.
7. Select closest works by overlap in target, context, GT, method and evaluation—not by title similarity alone.
8. Compare limitations and experiments; do not infer a gap merely because an abstract omits a feature.
9. Produce a claim-to-evidence table and independent reviewer check.

## Minimum extraction fields

Citation/DOI; year; venue; peer-review status; task; target/output; domain/operating envelope; data source/rights if known; GT source; human annotation/pseudo-label dependence; method/model; baselines; metrics; split protocol; robustness/OOD; uncertainty/calibration; safety/failure handling; compute; code/data availability; limitations; overlap score; PUI89 differentiation; source URL; full-text reviewed (yes/no).

## Novelty collision scoring (triage only)

Score 0–2 each for overlap in (a) target/task, (b) operating context, (c) GT, (d) method, and (e) evaluation/contribution. 0=low, 1=partial, 2=high. Total 0–3 low, 4–6 medium, 7–10 high. This score prioritizes review; it does not prove novelty or replace expert judgment.

## G1 decision rules

- **PASS:** full-text closest-work review supports a specific gap; contribution is distinct and falsifiable; no unresolved high-overlap work; claim-to-source table complete.
- **CONDITIONAL/HOLD:** closest-work evidence incomplete, high overlap unresolved, rights/GT feasibility unclear, or differentiation not yet measurable.
- **REJECT / MERGE / REDESIGN:** the core claim is already established or cannot be separated into a meaningful testable contribution.

## PUI89-specific safeguards

- No human annotation, manual label correction or pseudo-labels for GT.
- AI predictions are never GT. Unsupported labels are UNKNOWN.
- Open access is not equivalent to commercial-use or AI-training permission.
- Include work from all countries in prior-art review. Apply PUI89 origin/control restrictions only when selecting operational dependencies (hardware, models/weights, compute, cloud, platforms).
- Synthetic-only results support synthetic/simulation claims only; physical claims require physical evidence.
- Do not use GitHub Actions as a required workflow. Use local/offline/free-tier tools and retain logs manually.

## Required outputs per topic

1. Search log.
2. Deduplicated bibliography.
3. Full-text screening table and exclusions.
4. Closest-work comparison (5–10 where field size permits).
5. Novelty claim-to-evidence matrix.
6. G1 decision, residual risks and reviewer sign-off.
