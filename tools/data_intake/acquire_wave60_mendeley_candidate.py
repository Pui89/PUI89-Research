#!/usr/bin/env python3
"""One-command public Mendeley acquisition -> quarantine -> SHA-256 inventory.

Default target is Wave60 candidate W60-002 (50cc scooter IMU/GNSS rides).
This is telemetry-only, not image/video data. Downloads are kept outside Git.
No rights clearance, training approval, or model execution is performed.
"""
from __future__ import annotations
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOWNLOADER = ROOT / "tools/data_intake/download_mendeley_public_zip.py"
INTAKE = ROOT / "tools/data_intake/intake_rgbd_zip.py"
DEFAULT_DATASET_ID = "ydxdfm547d"

def run(command: list[str]) -> None:
    print("+", " ".join(map(str, command)), flush=True)
    subprocess.run(command, check=True)

def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dataset-id", default=DEFAULT_DATASET_ID)
    p.add_argument("--version", type=int)
    p.add_argument("--root", type=Path, default=Path.home() / "pui89-quarantine" / "W60-002")
    p.add_argument("--max-gb", type=float, default=5.0)
    args = p.parse_args()
    root = args.root.expanduser().resolve()
    archive = root / "source" / "dataset.zip"
    extracted = root / "extracted"
    manifest = root / "intake-manifest.json"
    root.mkdir(parents=True, exist_ok=True)
    if not DOWNLOADER.is_file() or not INTAKE.is_file():
        print("BLOCKED: required PUI89 intake scripts are missing from this checkout.", file=sys.stderr)
        return 2
    if archive.exists() and manifest.exists():
        print(f"BLOCKED: output already exists; inspect it or choose a new --root: {root}", file=sys.stderr)
        return 2
    command = [sys.executable, str(DOWNLOADER), "--dataset-id", args.dataset_id,
               "--out", str(archive), "--max-gb", str(args.max_gb)]
    if args.version is not None:
        command += ["--version", str(args.version)]
    try:
        run(command)
        run([sys.executable, str(INTAKE), "--archive", str(archive),
             "--out", str(extracted), "--manifest", str(manifest),
             "--max-uncompressed-gb", str(args.max_gb * 2)])
    except subprocess.CalledProcessError as exc:
        print(f"ACQUISITION/INTAKE FAILED (exit {exc.returncode}); no training was started.", file=sys.stderr)
        return exc.returncode or 2
    receipt = {
        "candidate_id": "W60-002",
        "dataset_id": args.dataset_id,
        "scope": "scooter IMU/GNSS telemetry; not image/video",
        "archive": str(archive),
        "intake_manifest": str(manifest),
        "status": "QUARANTINED_NOT_CLEARED",
        "rights_reviewed": False,
        "commercial_ml_cleared": False,
        "asset_provenance_reviewed": False,
        "privacy_reviewed": False,
        "training_approved": False,
        "training_started": False
    }
    receipt_path = root / "pui89-acquisition-receipt.json"
    receipt_path.write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(json.dumps(receipt, indent=2))
    print("NEXT: human-review the exact dataset licence, source provenance, privacy and task fit. Training remains blocked.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
