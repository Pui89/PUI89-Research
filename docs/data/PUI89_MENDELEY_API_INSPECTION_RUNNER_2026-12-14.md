# Mendeley coconut dataset API inspection runner

Target: DOI 10.17632/w4t73tvrf8.1 (dataset ID `w4t73tvrf8`, version 1).

Run from a network-enabled, approved environment with ordinary public HTTPS access:

    python tools/inspect_mendeley_coconut_dataset.py --out quarantine/mendeley-w4t73tvrf8-inspection

The script requests only:
- Public dataset metadata
- Public file listing (first 100 entries)
- ZIP archive metadata

It does **not** download image/media bytes, follow a ZIP download redirect, request credentials, or approve data. It writes timestamped response evidence and a report to the chosen output directory. If the API paginates, inspect the returned pagination metadata and continue only with documented API parameters.

After inspection, review each exact file, license scope, privacy, provenance, content type, size and any publisher checksum. Download media only after the exact-file review and explicit Founder test-use/train-use approval applicable to the intended use. Download to a quarantine directory, compute SHA-256 locally, verify archive integrity and scan files. Keep raw media out of Git.

PUI89's current runtime had DNS resolution failure for `api.data.mendeley.com`; therefore no API response or media file was obtained in this execution attempt. Do not report a successful inspection or download until the script is run in an approved network-enabled runtime.
