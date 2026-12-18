# PUI89 G1 — Parallel Novelty Audit Execution

**Status:** IMPLEMENTED as a review register and read-only completeness checker; no novelty decision is made automatically.  
**Scope:** All 11 active canonical topics. The retired AI NOMAD second topic is excluded.  
**Branch:** `feat/master-gap-execution-control-20261216`

## Maximum-speed execution policy

Run independent G1 searches and evidence appraisals in parallel across all 11 topics. Reuse the public metadata watcher, but treat every result as a lead, not a novelty verdict. Submit each topic for independent review as soon as its own evidence packet is complete; do not wait for the portfolio.

## Per-topic required evidence

1. Search logs with database/source, exact query, date, filters, result count, inclusion/exclusion rationale and export/reference.
2. Source coverage across scholarly metadata, relevant publisher/full-text sources and patent databases. Restricted services are optional only where legitimately accessible; no paid access is required or authorized.
3. Full-text appraisal of the closest works. Abstract-only records must be explicitly marked ABSTRACT_ONLY and cannot satisfy a full-text appraisal.
4. Patent search including relevant patent families, claims, jurisdictions and search date; record no-result searches too.
5. Claim-to-source matrix comparing task, setting, inputs, outputs, ground truth, method, fault/condition model, baselines, evaluation and limitations.
6. A precise proposed distinction plus a falsification test. A new product application or a combination of known methods is not automatically a novel contribution.
7. Independent challenge/review, followed by a named human decision.

## G1 PASS rule

A topic can be marked PASS only after every required evidence category is complete, closest-work full-text reviews and patent-family searches are traceable, the claim-to-source matrix is present, the distinction survives independent challenge, and an authorized reviewer records the decision. The checker only reports completeness; it never writes PASS.

- G1 HOLD/FAIL blocks G2 PASS, research-scale synthetic data generation and model training.
- A small engineering smoke test of tooling is separate and cannot be presented as research evidence.
- Synthetic data can test a method after the gates; it cannot prove novelty.
- Rights clearance is a separate gate. A novelty PASS does not authorize use of a dataset, model or code.
- All human annotation, manual label correction and pseudo-label ground truth remain prohibited.

## Run

```bash
python research_tools/g1_novelty_gate.py --register docs/q1-publication/PUI89_G1_PARALLEL_AUDIT_REGISTER_20261219.json --all
python research_tools/g1_novelty_gate.py --register docs/q1-publication/PUI89_G1_PARALLEL_AUDIT_REGISTER_20261219.json --topic N01
python -m unittest discover -s tests -p "test_g1_novelty_gate.py" -v
```

The checker is read-only. It validates evidence structure and explicit decision records; it does not search the web, download papers, inspect patent claims, approve rights, or declare novelty.

## Initial state

All 11 topics start at HOLD with empty evidence fields. This is deliberate: no new G1 PASS is inferred from incomplete or preliminary screening. The legacy G1 CSV is not the naming authority and must not be used to reintroduce retired topic IDs.

## Batch discovery commands

Run the existing metadata-only watcher to create candidate evidence queues (not a novelty decision):

```bash
# Broad paper discovery across all 11 topics
python research_tools/research_source_watch.py --source papers --limit 20 --workers 5

# Dataset/research-output metadata discovery across all 11 topics
python research_tools/research_source_watch.py --source datasets --limit 10 --workers 5

# Full five-catalog discovery (higher request volume; run after the paper and dataset passes)
python research_tools/research_source_watch.py --source all --limit 10 --workers 5

# Focus a single topic; repeat with each canonical ID when triaging
python research_tools/research_source_watch.py --topic N01 --source papers --limit 20 --workers 5
```

The watcher now uses bounded concurrent requests (default 5; configurable from 1 to 8) and per-request retry handling for HTTP 429/5xx and transient network errors. `--workers 5` is the recommended conservative setting; higher values can increase rate-limit risk. A full `--source all` run schedules 110 metadata requests (11 topics × 2 queries × 5 catalogs), before retries. Each run now writes a per-request `search_log` into `latest.json`, including topic ID, catalog, exact query, endpoint, requested limit, UTC start time, sort/filter description, success/error status and result count. Results are merged deterministically and deduplicated by catalog and record ID. The log supports traceability but does not replace full search exports, inclusion/exclusion rationale, publisher/full-text appraisal, patent-family review or independent challenge. A discovered record is not a reviewed source. No live scan was executed as part of this code change.
