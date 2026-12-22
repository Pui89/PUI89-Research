# PUI89 Hugging Face dataset inventory workflow

This workflow discovers a dataset repository's file inventory before selecting any binaries.
It is metadata-only: it does not download media, inspect visual content, clear rights, or
approve training.

## 1. Prepare an internet-connected local environment

```bash
python -m pip install huggingface_hub
```

No paid account or cloud GPU is required for public repositories. Do not add access tokens
to the repository or command history. Gated/private repositories are outside this public
intake path.

## 2. Inventory a candidate

```bash
python tools/data_intake/inventory_huggingface_dataset.py \
  --repo unileon-robotics/Veridis \
  --revision main \
  --out data/discovery/Veridis_inventory.json
```

The tool records the resolved revision, declared card license, file paths, sizes, broad
media types and available LFS SHA-256 values. It marks every clearance/approval field false.

## 3. Review before selecting files

- Read the complete dataset card and source paper.
- Verify license compatibility with PUI89 commercial use, including attribution and
  share-alike obligations. A declared license alone is not sufficient.
- Check upstream provenance, third-party rights, privacy and intended task fit.
- For video/frame datasets, split evaluation by field, recording session or sequence;
  do not randomly split adjacent frames across train and test.
- Select only exact, bounded file paths for the existing
  `download_huggingface_public_files.py` downloader.
- Keep binaries in local quarantine or separately approved storage. Do not commit raw
  datasets to GitHub.

## 4. Intake and training gate

Run the existing ZIP/media intake tool on downloaded archives, inspect real samples, and
complete the rights/provenance/privacy review. The training gate must remain closed until
all required fields are evidenced and explicitly approved.

## Current execution boundary

The PUI89 hosted runner previously failed DNS resolution for external dataset hosts.
Therefore this workflow is committed for execution on an internet-connected machine;
its presence in GitHub is not evidence that any dataset was downloaded or inspected.
No GitHub Actions, cloud GPU, paid service, merge or deployment is authorized by this
workflow.
