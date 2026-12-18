# PUI89 Research Source Watcher v0.1

## Purpose
Discover literature and dataset metadata relevant to the 11 active canonical PUI89 research topics. This complements, but does not replace, the Hugging Face model watcher.

## Sources
- OpenAlex Works API: scholarly-work metadata and DOI/venue links.
- Hugging Face Datasets API: public dataset repository metadata.

## Run locally
```bash
python research_tools/research_source_watch.py --source all --limit 10
python research_tools/research_source_watch.py --source papers
python research_tools/research_source_watch.py --source datasets
python research_tools/research_source_watch.py --topic H02 --source papers
```

## Source selection\n- `--source papers`: OpenAlex and Crossref.\n- `--source datasets`: Hugging Face Datasets, DataCite and Zenodo.\n- `--source all`: all five catalogs.\n\n## Outputs
- Timestamped JSON report and `latest.json`
- `research_source_review_queue.csv` for claim-level and rights review

## Important limits
- Metadata-only: no papers, dataset files, model weights, or code are downloaded or executed.
- Search results are not exhaustive and are not a novelty verdict. Records may overlap across catalogs; deduplication is performed by source plus record identifier, so the same DOI can appear from more than one provider.
- Licence fields may be absent or incomplete. A licence label alone does not establish commercial-use or AI-training rights.
- Before any data use, inspect the actual files and terms; verify commercial use, AI-training rights, provenance, privacy, SHA-256 and PUI89 origin/control restrictions.
- No automatic Novelty PASS, rights approval, dataset approval, or training approval.
- Errors are recorded per query; rerun failed queries after checking connectivity/rate limits.
- Retry/backoff is bounded to protect public endpoints.
