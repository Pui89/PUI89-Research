# PUI89 Wave 67 — offline-capable MDDRobots inspection

**Status:** IMPLEMENTED ON FEATURE BRANCH; TESTS AUTHORED, NOT RUN

Wave 66's inspection-only mode contacted Zenodo before inspecting local archives. Wave 67 removes that unnecessary network dependency.

- Default: publisher metadata preflight; network required.
- `--acquire`: metadata preflight plus explicit download; network required.
- `--inspect`: inspect ZIPs already in quarantine without contacting Zenodo; offline-capable.
- `--acquire --inspect`: acquire then inspect; network required.

A machine-readable report is written for successful and blocked operations. Rights, commercial ML clearance, provenance, privacy, and training approval remain false.

## Offline inspection
```bash
python tools/data_intake/run_mddrobots_quarantine_pipeline.py \
  --out-root /absolute/path/outside/PUI89-Research/quarantine/mddrobots \
  --inspect
```

## Evidence boundary
Four tests were authored but not run. No archive was downloaded, extracted, or decoded by this change. No legal or training clearance is granted. No Actions, paid services, cloud GPU, main-branch write, merge, or deployment.
