# Stage 3 — Literature review and evidence acquisition protocol

**Status:** Search protocol implemented; screening and full-text extraction are NOT COMPLETE. Search date for the initial discovery pass: 2026-12-22 (UTC date). Search interfaces used in this pass: web search. This is not a completed systematic review and no PRISMA flow counts are claimed.

## 1. Review design
Conduct a structured, reproducible literature review separately for each topic. Do not call it a systematic review until all databases, exact search strings, dates, deduplication, screening decisions and full-text eligibility decisions have been logged. Use PRISMA 2020 as a reporting checklist where the review is systematic; it asks authors to report eligibility criteria, information sources, full search strategies, selection process and included-study counts. Reference: Page et al. (2021), BMJ 372:n71, https://doi.org/10.1136/bmj.n71.

## 2. Search sources
Use accessible scholarly indexes and publisher records: Crossref metadata, OpenAlex, PubMed where relevant, IEEE Xplore, ACM Digital Library, ScienceDirect, SpringerLink, Wiley Online Library, MDPI, J-STAGE and Google Scholar/web discovery. Record which sources were actually queried; do not claim a database was searched unless it was. No paywall bypass. Search result snippets are discovery evidence only; inspect publisher/DOI records and full texts where accessible.

## 3. Eligibility
Include peer-reviewed primary research directly relevant to the task, sensor modality, deterministic/physics-based ground truth, robustness/fault handling or evaluation methodology. Prefer 2021–2026 for current methods while retaining seminal foundational work when essential. Include open technical reports/preprints only in a separately labelled supporting category. Exclude unrelated application papers, untraceable citations, duplicate versions, papers with unverifiable metadata, and papers whose claims cannot be checked from accessible records.

## 4. Screening and extraction
For each record, capture: DOI/URL; exact title; all authors; year; venue; peer-review status; task; input modality; dataset and rights/access status; label/ground-truth authority; method/baseline; split design; metrics; reported limitations; relevance to PUI89; full-text status; screening decision and reason. Two independent human reviewers are not available under current operating constraints, so do not claim dual-reviewer screening. Instead, maintain a transparent single-reviewer audit log and flag this as a limitation; automated tools may assist discovery but cannot decide truth or supply labels.

## 5. Quality and relevance appraisal
Score each paper 0–2 for (a) task match, (b) modality match, (c) methodological detail, (d) reproducibility/data availability, (e) evaluation quality, (f) limitation transparency. The score is an internal prioritization aid, not a validated risk-of-bias instrument. Do not exclude a seminal source solely due to a low score; explain its role.

## 6. Synthesis
Build a comparison table by task, sensor, label authority, dataset, baseline, evaluation and limitation. Identify genuine methodological gaps, not just “few studies”. Do not claim novelty until the closest competing work is compared. Separate direct competitors, adjacent methods and foundational theory.

## 7. Bibliographic verification
Verify title, complete author list, year, venue, volume/pages/article number and DOI against publisher or DOI metadata. Resolve DOI redirects and check retractions/corrections where possible. Do not cite a search snippet as final evidence. Never invent missing authors or publication details.

## 8. PRISMA-style log
Record per source: query, date/time, result count returned, export/retrieval method, duplicate count, title/abstract screened, full text sought, full text unavailable, included and excluded with reasons. Counts remain blank until actually measured. Preserve search exports or URLs and a SHA-256 manifest where files are downloaded lawfully.

## 9. Current evidence boundary
Initial discovery returned relevant records for selected topics, including C01 coconut maturity detection (contrast only), C02 multi-view fruit localization, S01 quadruped traversability and H01 privacy-preserving occupancy sensing. Other topics still need direct targeted searching and full-text screening. No claim is made that all 12 searches are comprehensive. See topic search plans and the evidence seed matrix.
