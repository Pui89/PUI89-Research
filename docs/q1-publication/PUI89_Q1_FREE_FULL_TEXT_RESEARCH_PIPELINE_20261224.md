# PUI89 Q1 Full-Text Research Pipeline — Free/Open and Local-First

**Date:** 24 December 2026  
**Scope:** all 12 canonical topics; subordinate to the Canonical 12-Topic Registry.  
**Status:** workflow documented and metadata discovery utility implemented in source; live retrieval, rights approval, full-text corpus, experiments and manuscripts NOT YET VERIFIED.

## 1. Objective and hard constraints

Prepare twelve scientifically independent full-text manuscripts using free/open resources and local execution. Full text means complete manuscript drafts and lawful access to complete source articles—not abstracts presented as full text or copies of paywalled articles.

- No paid APIs, subscriptions, hosted GPUs, metered cloud, paid reference tools, APCs, submission fees or mandatory publication charges.
- Local-first, CPU-capable, exportable formats and offline-readable archives.
- Do not bypass paywalls, scrape against terms or redistribute copyrighted PDFs.
- Acquire or reuse a source file only after checking the exact version and licence for the intended use.
- Preserve DOI, source URL, version, retrieval date, licence statement, provenance and SHA-256.
- Never fabricate citations, experiments, metrics, sample sizes, novelty or Q1 status.

## 2. Free/open research stack

| Stage | Tool/resource | Use | Limitation |
|---|---|---|---|
| Metadata | Crossref REST API (optional online discovery) | DOI, title, authors, venue and deposited references | External service; not guaranteed permanent; keep local exports |
| Full-text discovery | Europe PMC REST and OA subset (optional online discovery) | Selected full-text XML and repository links | External service; article-specific access/licence; not guaranteed permanent |
| OA journal discovery | DOAJ | Journal/article discovery | Verify each journal and article |
| Preprints | arXiv API and repositories | Search and lawful preprint versions | Preprint is not peer-reviewed acceptance |
| References | Zotero Desktop (local-only) or JabRef | Free desktop reference management and citation insertion; local library only | Do not rely on paid cloud sync or hosted storage |
| Alternative references | JabRef | Free/open-source BibTeX library | Local backup is user's responsibility |
| PDF parsing | GROBID | Apache-2.0 PDF-to-TEI/XML extraction | Verify parser output against the PDF |
| Writing | LibreOffice Writer | Local manuscript drafting | Validate journal template and references |
| Reproducible docs | Quarto, Pandoc, TeX Live | Markdown/LaTeX and PDF/HTML/DOCX builds | Local TeX installation may be large |
| Analysis | Python and R | Statistics, tables, reproducible analysis | Pin packages, versions and seeds |
| Figures | Inkscape | Original vector figures | Check rights for imported assets |
| Versioning | Git, SHA-256, JSON/CSV manifests | Local versioning and provenance | GitHub optional, not required |
| Simulation/media | PUI89 3D–6D+ toolchain | Blender, BlenderProc, Kubric, FreeCAD, Open3D, Gazebo, MuJoCo, OpenFOAM, OpenCV, FFmpeg | Per-release/dependency licence and compatibility gate |

Official sources:
- Crossref: https://www.crossref.org/documentation/retrieve-metadata/rest-api/
- Europe PMC: https://dev.europepmc.org/RestfulWebService and https://dev.europepmc.org/downloads/openaccess
- DOAJ: https://doaj.org/
- arXiv: https://info.arxiv.org/help/api/index.html
- Zotero: https://www.zotero.org/
- JabRef: https://www.jabref.org/
- GROBID: https://github.com/grobidOrg/grobid
- LibreOffice: https://www.libreoffice.org/
- Quarto: https://quarto.org/ ; Pandoc: https://pandoc.org/ ; TeX Live: https://www.tug.org/texlive/
- Python: https://www.python.org/ ; R: https://www.r-project.org/ ; Inkscape: https://inkscape.org/

No paid tool or paid account is required by this pipeline. Open-source desktop software is the permanent-first foundation, subject to each project's licence and continued release availability. Crossref, Europe PMC, DOAJ and arXiv are external free-access services and cannot be guaranteed permanent or unlimited; treat them as optional discovery sources and keep local exports. No paid API key, cloud sync, hosted compute or subscription is part of the required workflow.

## 3. Implemented metadata discovery utility

File: research_tools/harvest_open_literature.py

It searches Crossref and Europe PMC, across all 12 canonical topic queries or a selected subset. It exports CSV, JSONL and a discovery report; deduplicates by DOI where possible; preserves candidate OA links; and marks every record for rights review. It does not download PDFs, bypass paywalls or assert reuse rights.

Run from the repository root:
```bash
python research_tools/harvest_open_literature.py --limit 25
python research_tools/harvest_open_literature.py --topics C01 C02 --limit 50
```
Default output: runs/literature_discovery/. Keep results local unless repository/data policy permits publication. Crossref and Europe PMC are public online services, not locally hosted or guaranteed permanent. Respect their published rate limits. If either service is unavailable, the local research workflow remains usable with previously exported metadata and manually imported lawful references.

## 4. Topic-specific search plan

These are starting search concepts, not completed systematic reviews. Search each topic independently in multiple indexes; record exact queries, date, filters, hit counts, deduplication and screening.

| ID | Search concepts | Scope boundary to preserve |
|---|---|---|
| C01 | coconut/fruit appearance classification; illumination; texture; occlusion; domain shift | Not biological maturity, internal quality, cultivar or harvest readiness |
| C02 | 3D object localization; occlusion; multi-view geometry; depth; uncertainty | Not reachability or safe harvesting |
| S01 | quadruped terrain traversability; robot-conditioned terrain; contact/support; gait | No universal terrain-safe label |
| S02 | vibration source separation; terrain excitation; robot fault; dynamics residual | Must distinguish external terrain excitation from robot/system anomaly |
| H01 | identity-free occupancy; privacy-preserving sensing; anonymous occupancy | No face, biometric or identity recognition |
| H02 | multimodal hazard detection; sensor fault; missing modality; contradictory evidence | Not certified smoke/fire/electrical safety |
| N01 | luggage handling events; inertial sensing; contact/impact; event reconstruction | Impact is not physical damage diagnosis |
| N02 | thermal observer; cooling degradation; residual fault detection; fan/airflow; edge energy control | Novelty HOLD; claim-level prior-art review required |
| V01 | vehicle road/water hazard perception; adverse weather; road geometry | No wading or safe-crossing guarantee |
| V02 | asynchronous sensor fusion; timestamp uncertainty; vehicle risk; selective prediction | No autonomous steering/braking authority |
| M01 | rider-view water depth; road elevation; two-wheel mobility; flood hazard | Must preserve rider-view geometry |
| M02 | two-wheel stability; vehicle dynamics; instability detection; sensor fault | No actuator control or riding-safety certification |

## 5. Lawful full-text and rights gate

For every candidate record: DOI, title, authors, venue, year, document type, exact version, peer-review status, full-text URL, source repository, explicit licence, permitted actions, retrieval date, file format, size and SHA-256. Check corrections, expressions of concern and retractions.

Rights labels:
- OA_LICENSE_VERIFIED — exact file and licence permit the planned use.
- FREE_TO_READ_ONLY — readable but reuse/text-mining/redistribution rights not established.
- PREPRINT_LICENSE_VERIFIED — preprint version and licence checked; not peer-reviewed acceptance.
- PAYWALLED_OR_UNKNOWN — do not bypass access controls.
- REJECTED_RIGHTS — rights do not permit planned use.

A DOI record, abstract, repository listing, free-to-read badge or search-engine PDF link is not proof of reuse permission. If uncertain, retain metadata and cite the lawful landing page only.

## 6. Systematic review evidence ledger

Maintain per topic:
- search_log.csv — database, exact query, timestamp, filters, hit count and export.
- records.csv — DOI/ID, title, year, authors, venue, document type, OA URL, licence and status.
- screening.csv — inclusion/exclusion decision and reason at title/abstract and full-text stages.
- claims.csv — manuscript claim, source/page/section, supporting and contradictory evidence.
- prior_art_matrix.csv — closest methods, data, GT, assumptions, evaluation, limitation and distinction.
- rights_manifest.csv — per-file licence, provenance, allowed actions and SHA-256.
- review_protocol.md — research question, databases, date range, inclusion/exclusion and synthesis method.

Use PRISMA 2020 only when the review actually follows a systematic protocol and flow. Search patents separately (WIPO PATENTSCOPE, Espacenet and Google Patents); record exact claim families. Neither a literature search nor a patent search alone establishes novelty.

## 7. Twelve-paper parallel execution gates

G0 Scope lock: confirm canonical ID/title/scope; freeze RQ, hypotheses, primary endpoint and exclusions. N02 remains HOLD.

G1 Literature: search multiple indexes; deduplicate/screen; acquire only rights-cleared full text; compare closest prior work and patent claims. Unresolved overlap = HOLD.

G2 Method: define equations, variables, units, coordinate/time conventions, assumptions, sensor forward model, GT provenance, schema, leakage controls, group splits, baselines, ablations, negative controls, OOD/fault tests and statistics before test evaluation.

G3 Data/implementation: deterministic generator, automatic GT, simulator-oracle separation, semantic/plausibility checks, manifests, seeds, hashes and logs. Admit tools/models only after licence, origin, security, resource and task-fit review.

G4 Experiments: classical baselines first, then justified learned models; group-disjoint train/validation/test; multiple seeds where justified; ablations, negative controls, robustness, OOD, uncertainty and failure analysis. Synthetic and physical evidence remain separate.

G5 Independent reproduction: clean rerun from pinned environment and recorded commands; recompute metrics from immutable predictions/labels; audit leakage, statistics, citations, hashes and claim traceability.

G6 Manuscript/journal: write from verified evidence; validate citations against source text/page; verify figure rights; verify journal scope, indexing and quartile for the correct year/category/metric; verify the exact publication route has $0 APC, $0 submission fee and no mandatory charges. Acceptance is never guaranteed.

## 8. Full-text manuscript package per topic

Each topic must have manuscript.md or manuscript.qmd; references.bib; figures with editable sources and rights records; tables generated from result files; methods/equations/sensor model; protocol/config; immutable predictions and metric outputs; logs; dataset manifest; environment lock; commands/seeds/SHA-256; rights ledger; journal fee/indexing evidence; limitations.md; and claim_evidence_matrix.csv.

Required manuscript sections: title, abstract, keywords, introduction/gap, related work, RQs/hypotheses, methods and mathematical model, sensor/measurement model, data and GT, protocol, baselines, results, statistics, ablations/negative controls, OOD/uncertainty, failure analysis, limitations/sim-to-real boundary, ethics/data availability, reproducibility, conclusion, references and appendices.

## 9. Resource policy

- Required workflow must remain usable with local files and previously exported metadata when every online discovery service is unavailable.
- Crossref and Europe PMC are optional, free-to-access metadata discovery endpoints. No API key, subscription, paid quota, hosted execution, cloud storage or cloud synchronization is required. Their availability, rate limits and terms may change; obey current service policies and retain dated local exports.
- DOAJ and arXiv are discovery routes, not blanket permissions. Verify the exact article/version and licence before downloading, text-mining, adapting figures or redistributing files.
- Install desktop tools only from their official project distribution channels. Record exact version, licence, source URL, retrieval date and SHA-256 for installers and dependencies; reject unclear provenance or incompatible licensing.
- Use local backups on independently controlled storage. GitHub is optional version-control hosting, not a required runtime, compute service or sole backup.
- Do not install every listed tool by default. Admit tools per topic only when the research method requires them and the laptop/resource budget supports them. Prefer standard-library Python and CPU execution for metadata, bookkeeping and small-scale analysis.
- No journal is approved merely because it advertises open access. Verify indexing, quartile, scope, peer-review process and all mandatory charges for the target year/category before submission.

## 10. Acceptance and honest status

| Gate | Evidence | Status at creation |
|---|---|---|
| Pipeline design | free resources, rights policy, topic search plan and manuscript structure | DOCUMENTED |
| Metadata harvester | source committed; syntax/live API tests still required | IMPLEMENTED / NOT TESTED |
| Literature searches | dated query logs and deduplicated records for all topics | NOT YET VERIFIED |
| Full-text corpus | per-file rights approval and SHA-256 | NOT YET VERIFIED |
| Novelty | closest-prior-art and patent-claim matrix | NOT YET VERIFIED; N02 HOLD |
| Datasets/experiments | generators, GT, baselines, ablations, statistics and independent rerun | NOT YET VERIFIED |
| Full manuscripts | 12 evidence-backed complete drafts | NOT YET VERIFIED |
| Journal route | verified Q1/category/year and zero mandatory charges | NOT YET VERIFIED |

This pipeline supports preparation; it does not promise twelve accepted Q1 papers. Prioritise defensible science over a fixed paper count.
