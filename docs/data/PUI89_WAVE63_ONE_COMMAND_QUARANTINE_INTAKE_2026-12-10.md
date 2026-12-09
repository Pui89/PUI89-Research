# PUI89 Wave 63 — One-command candidate quarantine intake
**Date:** 2026-12-10  
**Status:** IMPLEMENTED IN FEATURE BRANCH; NOT EXECUTED

## What this adds
A single command chains the existing public Mendeley downloader for Wave60 candidate **W60-002** (dataset ID `ydxdfm547d`) into the existing safe ZIP intake/inventory tool. The archive, extracted files, SHA-256 inventory and acquisition receipt are stored outside the Git repository by default.

## Important scope limitation
W60-002 is described in Wave60 as 50cc scooter IMU/GNSS rides: approximately 26 rides, 184.7 minutes and 81.6 km. It is **telemetry-only**, not real image/video material. This wave therefore creates a reproducible acquisition path for one real-world scooter telemetry candidate; it does not solve the six-product image/video gaps.

## Run
```bash
python tools/data_intake/acquire_wave60_mendeley_candidate.py
```
Optional:
```bash
python tools/data_intake/acquire_wave60_mendeley_candidate.py --version 1 --root /path/outside/repository/pui89-quarantine/W60-002
```

Requirements: Python standard library only; outbound HTTPS and DNS access to Mendeley Data. No cloud GPU, paid service, GitHub Actions, package installation, or GitHub binary upload.

## Fail-closed behavior
- Existing output is not overwritten; choose a new `--root` after reviewing prior files.
- Download size and SHA-256 are checked by the existing downloader when source metadata supplies them.
- ZIP paths, symlinks, expansion size, extracted file hashes and file inventory are checked by the existing intake tool.
- Rights, commercial ML permission, provenance, privacy and training approval remain false.
- The script does not invoke any training code.

## Evidence boundary
The script and three lightweight tests are authored. Tests have **not** been run. The acquisition command has **not** been executed in this environment; no binary dataset was downloaded or inspected. If the Mendeley endpoint is blocked by DNS/network policy, it will fail visibly rather than claim success. No model training, test, validation or evaluation is claimed.
