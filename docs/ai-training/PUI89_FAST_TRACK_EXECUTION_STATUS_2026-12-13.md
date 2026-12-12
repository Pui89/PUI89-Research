# PUI89 fast-track execution status — 2026-12-13

## Execution decision

The fast-track intake and verification path is active on the feature branch. The controls remain fail-closed: an open gate means an asset or model can be reviewed, not that rights or safety checks are waived.

## Current register

The machine-readable register is `PUI89_FAST_TRACK_INTAKE_REGISTER.json`. It covers all 12 research workstreams across the six products.

- Approved real media assets: **0**
- Real media quarantined: **0**
- Approved model binaries: **0**
- Models ready to train: **0**
- Real-data training runs: **0**
- Real-world product validations: **0**

## Real-media source triage

| Candidate | Initial decision | Reason |
|---|---|---|
| Audi A2D2 | HOLD | Publisher states CC BY-ND 4.0 and commercial use is permitted, but PUI89 must resolve no-derivatives implications for model training/adaptation and independently verify item-level provenance, control, processing, privacy and annotation rights. |
| nuScenes / nuImages | REJECT under standard terms | Publisher states free access is for non-commercial use; a separate commercial license would be required. |
| AI in Agriculture catalogue | CONDITIONAL discovery-only | It is an index, not an asset license. Each dataset must be checked at its original publisher and asset level. |

No source has been downloaded or copied into quarantine by this register. A public URL or a commercial-use statement alone is not a training permission.

## Model binary triage

SmolVLM2-500M-Video-Instruct remains **HOLD**. The publisher's Apache-2.0 checkpoint statement and published checksum do not establish non-China source/control/processing, code and dependency clearance, or Founder approval. No binary download has occurred. The pinned downloader must remain blocked until those evidence fields are supplied and reviewed.

## Training and evaluation

- Existing CPU classical and pure-Python MLP pathways may run on synthetic fixtures for engineering verification.
- Synthetic output is not real-data model performance and cannot be reported as product accuracy.
- Real-data training stays closed until asset rights, commercial AI-training/adaptation permission, provenance, privacy, annotation quality, integrity/hash, grouped data splits, approved model binary/dependencies, zero-cost compute and Founder approval all pass.
- Real-world validation remains not started until physical product hardware, instrumentation, test protocol, safety controls and field evidence exist.

## Policy alignment

China-origin real images/videos may enter asset-level review. China-based control, beneficial ownership or processing remains excluded under the current intake gate. This exception applies only to real media, not technology, model weights, software, hardware, cloud, suppliers or dependencies.

## Execution labels

- **IMPLEMENTED:** asset-level gate policy update, P01–P12 machine-readable register, and regression tests.
- **TESTED:** pending the new branch CI run.
- **VALIDATED:** not claimed.
- **NOT YET VERIFIED:** real-media rights, provenance and hashes; model origin/control/processing and dependency clearance; real-data training; product field validation.

## References checked during source discovery

- A2D2 publisher: https://a2d2-dataset.github.io/
- nuScenes publisher: https://www.nuscenes.org/
- Dataset discovery index (not a rights grant): https://aiinagriculture.org/datasets/
