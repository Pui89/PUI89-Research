#!/usr/bin/env python3
"""Inventory a public Hugging Face dataset repo without downloading its binaries.

Requires: pip install huggingface_hub
The resulting manifest is discovery metadata only. It never grants rights or training
approval; every asset remains quarantined until independently reviewed.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import sys
from typing import Any

IMAGE = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}
VIDEO = {".mp4", ".mov", ".avi", ".mkv", ".webm"}
AUDIO = {".wav", ".flac", ".mp3", ".ogg"}
TABULAR = {".csv", ".tsv", ".parquet", ".json", ".jsonl"}
DEPTH = {".exr", ".npy", ".npz", ".pfm"}
ARCHIVE = {".zip", ".tar", ".gz", ".tgz", ".7z"}

def classify(path: str) -> str:
    suffix = pathlib.PurePosixPath(path).suffix.lower()
    for label, extensions in (
        ("image", IMAGE), ("video", VIDEO), ("audio", AUDIO),
        ("tabular", TABULAR), ("depth_or_array", DEPTH), ("archive", ARCHIVE),
    ):
        if suffix in extensions:
            return label
    return "other"

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, help="Public dataset repo, owner/name")
    parser.add_argument("--revision", default="main")
    parser.add_argument("--out", default="data/discovery/huggingface_inventory.json")
    parser.add_argument("--max-file-gb", type=float, default=8.0)
    args = parser.parse_args()

    if len(args.repo.split("/")) != 2 or any(x in args.repo for x in ("..", "?", "#")):
        parser.error("--repo must be owner/name")
    if args.max_file_gb <= 0:
        parser.error("--max-file-gb must be positive")

    try:
        from huggingface_hub import HfApi
    except ImportError:
        print("Missing dependency: install huggingface_hub in your own environment.", file=sys.stderr)
        return 2

    api = HfApi()
    try:
        info = api.dataset_info(args.repo, revision=args.revision, files_metadata=True)
        entries = list(api.list_repo_tree(
            repo_id=args.repo, repo_type="dataset", revision=args.revision,
            recursive=True, expand=True,
        ))
    except Exception as exc:
        print(f"Hub inventory failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 3

    files: list[dict[str, Any]] = []
    for item in entries:
        path = getattr(item, "path", None)
        if not path:
            continue
        size = getattr(item, "size", None)
        lfs = getattr(item, "lfs", None)
        lfs_sha = getattr(lfs, "sha256", None) if lfs else None
        files.append({
            "path": path,
            "bytes": size,
            "kind": classify(path),
            "sha256": lfs_sha,
            "download_candidate": bool(
                size is not None and 0 < size <= args.max_file_gb * 1024**3
                and classify(path) in {"image", "video", "audio", "tabular", "depth_or_array", "archive"}
            ),
        })

    card = getattr(info, "card_data", None)
    card_data = card.to_dict() if card and hasattr(card, "to_dict") else {}
    manifest = {
        "schema_version": 1,
        "created_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "dataset_repo": args.repo,
        "revision_requested": args.revision,
        "revision_resolved": getattr(info, "sha", None),
        "license_declared_by_card": (card_data or {}).get("license"),
        "files_count": len(files),
        "files": files,
        "status": "DISCOVERY_ONLY_NOT_DOWNLOADED",
        "rights_reviewed": False,
        "commercial_ml_cleared": False,
        "asset_provenance_reviewed": False,
        "privacy_reviewed": False,
        "training_approved": False,
        "limitations": [
            "A declared license is not proof that every asset is rights-cleared.",
            "File inventory does not inspect image/video content or embedded personal data.",
            "No binary files were downloaded and no training or evaluation was run.",
            "Review the dataset card, upstream provenance, third-party rights and intended commercial use.",
        ],
    }
    output = pathlib.Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Inventoried {len(files)} file(s) from {args.repo}@{manifest['revision_resolved'] or args.revision}")
    print(f"Manifest: {output}")
    print("DISCOVERY ONLY: no download, rights clearance, or training approval.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
