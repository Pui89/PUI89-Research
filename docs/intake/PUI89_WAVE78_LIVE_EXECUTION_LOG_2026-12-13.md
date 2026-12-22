# Wave 78 — live intake execution log

**Execution date:** 2026-12-13  
**Branch:** `codex/start-wave78-real-data-intake-2026-12-13`  
**Scope:** Wave 78 bounded sample-first acquisition only (Baby Broccoli RGB-D v3 and WE3DS v1).

## Live attempt result

A live DNS resolution attempt was made from the available execution environment against:

- `api.data.mendeley.com` — BLOCKED: `Temporary failure in name resolution`.
- `zenodo.org` — BLOCKED: `Temporary failure in name resolution`.
- `data.mendeley.com` — BLOCKED: `Temporary failure in name resolution`.

The same failure prevents the official metadata APIs and file endpoints from being reached. No mirror, proxy, alternate account, or access-control workaround was used.

**Acquisition truth:** 0 bytes received; no archive created; no SHA-256 can be reported. No archive was extracted. Annotation, split creation, training, inference, and real-data evaluation were not started.

## Implemented in this branch

Added `tools/data_intake/probe_wave78_connectivity.py`, a standard-library-only, read-only probe. It performs bounded retries and reports DNS versus HTTPS/API failures for the two official APIs. It does not download data or access credentials.

Run from the repository root:

```bash
python tools/data_intake/probe_wave78_connectivity.py
```

When both official endpoints report `PASS`, start the previously approved sample-first archive acquisition:

```bash
python tools/data_intake/run_wave78_official_acquisition.py --source both --download
```

The acquisition runner writes only to private quarantine outside Git, verifies provider size/checksum and calculates SHA-256. It does not extract or train. If the probe remains blocked, stop and retry later; do not use mirrors or commit raw media.

## Next gates after successful transfer

1. Verify archive SHA-256 receipts and archive safety before extraction.
2. Inventory each asset and bind source/provenance/licence/privacy evidence at file level.
3. Complete annotation QA and leakage-resistant group/sequence splits.
4. Keep all assets non-trainable until D2–D6 approvals are complete.
5. Require exact Founder D7 approval for the selected asset subset and named training run.
6. Only then execute the reviewed CPU baseline, inference, and held-out real-data evaluation.

## Status

| Stage | Status |
|---|---|
| Official-source discovery | COMPLETE |
| Live DNS/API connectivity | BLOCKED_DNS |
| Real archive download | NOT COMPLETED — 0 bytes |
| SHA-256 of real archive | NOT AVAILABLE |
| Extraction / file inventory | NOT STARTED |
| Annotation / dataset split | NOT STARTED |
| Training / inference | NOT STARTED |
| Real-data evaluation | NOT STARTED |

This is an execution log, not a claim of successful acquisition or model training.


## Expanded intake attempt — Wave 79

The candidate intake was expanded to five official sources: Baby Broccoli RGB-D, WE3DS, VCD, BDRS2025 road-surface data, and the Husky UAL LiDAR-inertial dataset. A machine-readable registry and metadata-only source probe were added.

A second live DNS check from this execution environment returned name-resolution failures for:
- `api.data.mendeley.com`
- `data.mendeley.com`
- `zenodo.org`
- `w3.ual.es`

A separate connectivity probe to `api.figshare.com` also failed DNS resolution; it is not currently in the five-candidate registry.

The two Wave 78 datasets remain the only sources with bounded sample-first acquisition permission. Wave 79 VCD, BDRS2025, and Husky are metadata-only candidates and are **not authorized for download** by this change. Their public licence labels do not replace asset-level rights and privacy review.

Added:
- `docs/intake/PUI89_WAVE79_CANDIDATE_INTAKE_REGISTRY_2026-12-13.json`
- `tools/data_intake/probe_wave79_candidate_sources.py`

The Wave 79 probe has been implemented in the repository branch but has not been executed here because the runtime cannot resolve the official hosts. It performs metadata-only requests and cannot start downloads. No additional data bytes were acquired.
