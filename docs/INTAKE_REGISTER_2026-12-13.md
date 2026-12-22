# PUI89 Real Media Intake Register — 2026-12-13

## Intake status

This register records source discovery and asset-level intake status. It does not approve training. Every downloaded binary must remain in quarantine until its own provenance, commercial-use and AI-training/adaptation permissions, privacy, non-China control/beneficial ownership/processing, annotation, integrity, leakage-safe splits, zero-cost compute and Founder approval are verified.

## Candidate sources

| Dataset | Type | License evidence | PUI89 intake status | Intended use |
|---|---|---|---|---|
| [Husky UAL LiDAR-Inertial](https://w3.ual.es/~jlblanco/datasets/husky-ual-lidar-inertial-dataset/) | Real robot wheel odometry, IMU, GNSS; full sensor sequences hosted separately | Official page states CC BY 4.0, commercial reuse with attribution | DOWNLOAD_BLOCKED_DNS; not downloaded | Robot mobility, localization and sensor-fusion pipeline; 69 MB subset is wheels/IMU/GNSS only |
| [TartanGround](https://huggingface.co/datasets/Voxel51/TartanGround) | Simulated RGB, segmentation, LiDAR, pose, IMU | Dataset card states CC BY 4.0 | DOWNLOAD_BLOCKED_DNS; not downloaded | Simulation/pipeline development only; not real-world validation |
| [Baby Broccoli RGB-D v3](https://data.mendeley.com/datasets/px5p6zdk6k/3) | 1,759 real RGB + 16-bit depth pairs, Australian farm capture | Mendeley source page states CC BY 4.0 | DOWNLOAD_BLOCKED_DNS; not downloaded | Generic RGB-D/depth/illumination transfer only; broccoli is not coconut |
| [RawRipe](https://github.com/ai-agriculture-circuits-and-systems/RawRipe) | Real fruit RGB images; reported coconut subset 150 images | Repository states CC BY 4.0; original binary and exact asset rights still need verification | HOLD_ORIGINAL_BINARY_AND_RIGHTS | Coconut two-class exploratory baseline only; not PUI89 four-stage ground truth |

## Download attempt record

On 2026-12-13, outbound DNS resolution from the available execution runtime failed for the Husky UAL, Hugging Face and Mendeley endpoints (Temporary failure in name resolution). No dataset binary was obtained. Consequently there is no downloaded-file SHA-256, ZIP/MCAP integrity result, quarantine object or Gate B approval to report.

## Workstream coverage

The machine-readable intake_registry.json tracks T01–T12 across the six products. All 12 currently remain NO_APPROVED_REAL_ASSETS; real-data training and real-data evaluation have not started.

## Mandatory next gates

1. Acquire from the original source without bypassing access controls.
2. Record exact source URL, retrieval date, byte size, license/version, asset IDs and SHA-256.
3. Verify commercial use and AI training/adaptation rights for the exact assets, not merely the repository.
4. Verify origin, control, beneficial owner and processing jurisdictions independently.
5. Inspect privacy, annotation/label quality, duplicates and group-level train/validation/test leakage.
6. Store only in quarantine until Gate B and explicit Founder approval.
7. Train and evaluate each workstream separately; report held-out metrics and limitations.

## Policy

- China-origin real images/videos may enter asset-level screening under Founder approval.
- China-based control, beneficial ownership or processing remains prohibited.
- No paid API, paid cloud, cloud GPU, Kaggle or unapproved GitHub Actions.
- Simulation results must never be represented as real-world product validation.


## Structural validation

The registry is checked by `tools/training/intake_registry_validator.py`. It fails closed if the six product IDs or T01-T12 coverage is incomplete, a workstream is duplicated or mapped to the wrong product, a dataset references an unknown workstream, or a dataset is marked training-approved before quarantine passes. The manifest template defaults to T01 and all approval flags remain false; copy it per workstream and change the workstream ID before use.

Local test command (run only in an approved local/offline Python environment; this PR does not trigger GitHub Actions):

```bash
python -m pytest tools/training/tests/test_intake_registry.py
```

The repository files have been structurally inspected through GitHub. The pytest suite has not yet been executed; do not treat these checks as a passing test run.
