# PUI89 Wave 44 — public dataset acquisition candidates
Date: 2026-12-09
Branch: feat/pui89-data-intake-wave43-readonly

## Candidates screened
- **Veridis** — University of León ground-robot agricultural dataset. Source reports CC BY-SA 4.0; HOLD pending share-alike compatibility and asset-level provenance review. Transferable crop/field perception only, not coconut maturity. Frame-level random split risks leakage; split by field/run.
- **Coconut acoustic dataset** — 129 coconuts / 387 ridge samples or feature entries, three maturity classes, CC BY 4.0. HOLD pending asset review. Potential acoustic maturity baseline, not RGB visual maturity; severe class imbalance.
- **CropDriveSD** — real agricultural robot data, CC BY 4.0, approximately 167 GB. HOLD pending task fit, privacy/provenance review and storage planning. No large download attempted.

## Execution status
- Source discovery and source-page screening only.
- No binary data downloaded in this execution environment.
- No image/video files inspected, no dataset extracted, no training or evaluation run.
- All candidates remain HOLD / NOT APPROVED for training.
- Current container DNS resolution failed for Hugging Face, Mendeley Data and GitHub. GitHub branch writes were performed through the connected GitHub integration; direct binary acquisition is unavailable in this runtime.

## Download helper
`tools/data_intake/download_huggingface_public_files.py` downloads exact selected public files, checks declared size, computes SHA-256, compares Hugging Face LFS SHA-256 when available, and writes a receipt with all clearance flags false. It downloads to local quarantine only; it does not upload binaries to GitHub or train models.

## GitHub storage policy
The branch stores code, source pointers, manifests and evidence reports. Large dataset binaries should remain on authorized dataset hosting or approved storage; do not commit multi-GB files to ordinary Git. No Git LFS purchase, cloud GPU, GitHub Actions, PR, merge, main edit or deployment was performed.

## Next gated steps
1. Download selected public files on an internet-connected workstation using the helper.
2. Run existing ZIP intake inventory and inspect actual image/video samples.
3. Verify file-level license, attribution, provenance, privacy and commercial ML compatibility.
4. Create task-specific train/validation/test splits that prevent subject/sequence leakage.
5. Set clearance fields only after review and obtain Founder training approval.
6. Run local baseline training and record environment, hashes, metrics and failure cases.
