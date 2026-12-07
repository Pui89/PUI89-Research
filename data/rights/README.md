# PUI89 Rights Evidence Registry

This directory stores evidence records and review references, not raw datasets.

## Required handling
- One record per asset or clearly defined collection, linked to immutable asset hashes in the dataset manifest.
- Preserve the actual licence/permission document in an access-controlled location and reference its stable URI. Do not commit confidential contracts, personal data, credentials or restricted media into this public repository.
- The person uploading a file is not presumed to own it or have authority to license it.
- Record distinct commercial permissions: training, fine-tuning, evaluation, deployment, derived models, redistribution and sublicensing.
- Record licensor authority, governing law, territory, expiry/termination, retention/deletion, third-party rights and releases.
- Record source origin, beneficial owner/control chain, hosting and processing countries.
- Missing or ambiguous fields mean HOLD. Explicit incompatible rights mean REJECT.
- Only an authorized reviewer can mark a record PASS. Keep reviewer identity and date.

## Suggested record filename
`<rights_record_id>.json`

Validate a record against `schemas/rights_evidence_registry.schema.json` with a JSON Schema 2020-12 validator. This schema checks structure only; it does not verify the document, licensor authority or legal interpretation.

**Initial status: empty registry; no source or collection approved.**
