# PUI89 Wave 67 — offline-capable MDDRobots inspection

**Status:** IMPLEMENTED ON FEATURE BRANCH; TESTS AUTHORED, NOT RUN

Wave 66's inspection-only mode contacted the Zenodo API before inspecting local archives. That unnecessarily blocked local QA when network access was unavailable. Wave 67 changes the workflow:

- Default: publisher metadata preflight; network required.
- `--acquire`: metadata preflight plus explicit download; network required.
- `--inspect`: inspect ZIPs already in quarantine without contacting Zenodo; offline-capable.
- `--acquire --inspect`: acquire then inspect; network required.

A machine-readable report is written for both completed and blocked operations. Rights, commercial ML clearance, provenance, privacy, and training approval remain false.

## Offline inspection
```bash
python tools/data_intake/run_mddrobots_quarantine_pipeline.py \
  --out-root /absolute/path/outside/PUI89-Research/quarantine/mddrobots \
  --inspect
```

## Evidence boundary
Four tests were authored but not run. No archive was downloaded, extracted, or decoded by this implementation. No legal or training clearance is granted. No Actions, paid services, cloud GPU, main-branch write, merge, or deployment.
