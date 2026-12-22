# Wave 77 — Sample-intake execution gates
Date: 2026-12-13
Status: implemented in repository branch; no sample media downloaded.

## Why no data was downloaded
The three proposed first-wave sources remain blocked at the asset-level gate:
- RawRipe declares CC BY 4.0 for its repository, but its README says the original dataset is obtained through IEEE Xplore and that images were collected from search engines and agricultural sources. The repository-level license does not establish provenance and rights for each underlying image.
- Purdue OSDF documents COCO, LVIS, and Visual Genome as public and CC BY 4.0. However, the underlying image collections are global/multi-origin, and the PUI89 no-China-origin policy requires asset-level capture provenance or a defensible exclusion screen before admission.
- Inundation2Depth's Zenodo record lists copyright ownership but does not expose a clear dataset license in the record metadata reviewed. The related paper's CC BY 4.0 license is not treated as a license for the dataset files.

## Implemented
1. `datasets/intake-manifests/PUI89_WAVE76_SAMPLE_CANDIDATE_REGISTER_2026-12-13.csv`
   - RawRipe, Purdue COCO, LVIS, Visual Genome, Inundation2Depth.
   - Every candidate is HOLD and download_authorized=NO.
   - Sample scopes are bounded and explicitly conditional on later approval.
2. `tools/intake/validate_sample_intake_plan.py`
   - Standard-library-only, fail-closed validator.
   - Requires commercial AI-training rights, copy/retention rights, verified capture-country and rights-holder-country, verified asset-level provenance, no-China screening PASS, bounded sample scope, and human approval reference before any sample download can be authorized.
   - HOLD/CONDITIONAL/REJECT cannot authorize downloads.
   - It does not download files or authorize model training.
3. `tools/intake/tests/test_sample_intake_gate.py`
   - Tests approved row, HOLD, unknown provenance, China-origin, missing China screen, missing asset provenance, missing human approval, unclear copy rights, duplicate IDs, and fail-closed candidate register.

## Commands
Run from repository root:
```bash
python tools/intake/validate_sample_intake_plan.py datasets/intake-manifests/PUI89_WAVE76_SAMPLE_CANDIDATE_REGISTER_2026-12-13.csv
python -m unittest discover -s tools/intake/tests -p 'test_sample_intake_gate.py' -v
```

Expected result for current candidate register:
- 5 candidates checked.
- 0 sample-acquisition authorized.
- STRUCTURE PASS means the manifest is internally consistent and fail-closed; it does not mean any source passed legal or provenance review.

## Explicit boundary
No Actions, cloud jobs, paid services, downloads, archive extraction, model training, evaluation runs, merges, or deployments are performed by this change. Once an individual source has verified rights and asset provenance, a human can update its row with documentary evidence and approval; only then can the preflight authorize a bounded sample for the existing quarantine utility.
