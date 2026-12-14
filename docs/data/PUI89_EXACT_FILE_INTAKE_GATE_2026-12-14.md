# PUI89 Exact-File Intake Gate (Offline)

This fail-closed validator checks one exact local file per manifest entry. It does not download data, grant rights, make legal determinations, approve a dataset, or launch training.

## Commands

    python tools/pui89_intake_gate.py path/to/manifest.json --use test
    python tools/pui89_intake_gate.py path/to/manifest.json --use train
    python -m unittest discover -s tests -p 'test_pui89_intake_gate.py' -v

Run test and train separately. A test approval does not authorize training.

## Required evidence per file

- Exact file identity, local path and SHA-256 (the tool recomputes the hash).
- Source URL, publisher/rightsholder, exact file/subset, exact license and URL.
- Explicit commercial test-use permission for test preflight, or commercial AI-training permission for training preflight; these are separate rights gates.
- Exact-file scope confirmation.
- Privacy legal basis and passed privacy review.
- Provenance record and verification; malware and archive-integrity checks.
- Origins for hardware, cloud/compute, storage and AI model/weights/API.
- China capture or publication geography is allowed. China-origin/controlled technology in those four categories is prohibited. Unknown origins HOLD.
- No human-annotated ground truth and no pseudo-labels/model predictions as ground truth. If no independent reference exists, mark the affected target UNKNOWN.
- Separate Founder approval references for test use and train use.

A public license label or dataset card alone is not exact-file permission. Keep rights snapshots, scan logs and private raw media outside the public repository. A passing technical preflight is not itself Founder approval or proof of legal rights.
