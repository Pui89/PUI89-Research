#!/usr/bin/env python3
"""Run the pinned MDDRobots preflight, optional acquisition, and local media QA.

Default mode is metadata preflight only. Network transfer requires --acquire.
Archive extraction and image decoding require the separate --inspect flag.
All outputs must be outside the Git repository. Nothing in this pipeline grants
rights clearance or training approval.
"""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
ALLOWLIST = REPO_ROOT / "datasets/intake-manifests/PUI89_WAVE65_MDDROBOTS_ZENODO_PINNED_FILES.csv"
DOWNLOADER = REPO_ROOT / "tools/data_intake/download_zenodo_pinned_files.py"
ZIP_INTAKE = REPO_ROOT / "tools/data_intake/intake_rgbd_zip.py"
MEDIA_AUDIT = REPO_ROOT / "tools/data_intake/audit_quarantined_media.py"


class PipelineError(RuntimeError):
    pass


def load_allowlist(path: Path = ALLOWLIST) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise PipelineError("MDDRobots allowlist is empty.")
    required = {"record_id", "doi", "file_key", "expected_md5", "role"}
    if not required.issubset(rows[0]):
        raise PipelineError("MDDRobots allowlist is missing required columns.")
    keys = [row["file_key"] for row in rows]
    if len(keys) != len(set(keys)) or any(Path(key).name != key for key in keys):
        raise PipelineError("MDDRobots allowlist has duplicate or unsafe file keys.")
    return rows


def ensure_outside_repo(path: Path, repo_root: Path = REPO_ROOT) -> Path:
    resolved = path.expanduser().resolve()
    try:
        resolved.relative_to(repo_root.resolve())
    except ValueError:
        return resolved
    raise PipelineError("Quarantine output must be outside the Git repository.")


def command(args: list[str]) -> None:
    print("+", " ".join(args), flush=True)
    subprocess.run(args, check=True)


def run_pipeline(out_root: Path, acquire: bool = False, inspect: bool = False,
                 max_uncompressed_gb: float = 8.0, timeout: int = 90) -> dict:
    out_root = ensure_outside_repo(out_root)
    rows = load_allowlist()
    out_root.mkdir(parents=True, exist_ok=True)

    preflight_cmd = [
        sys.executable, str(DOWNLOADER),
        "--allowlist", str(ALLOWLIST),
        "--out-root", str(out_root),
        "--max-total-gb", "10",
        "--timeout", str(timeout),
    ]
    if acquire:
        preflight_cmd.append("--confirm-download")
    command(preflight_cmd)

    archive_results = []
    if inspect:
        for row in rows:
            archive = out_root / row["file_key"]
            if not archive.is_file():
                raise PipelineError(
                    f"Archive missing: {archive}. Run once with --acquire before --inspect."
                )
            stem = archive.name[:-4] if archive.name.lower().endswith(".zip") else archive.stem
            extracted = out_root / "extracted" / stem
            manifest = out_root / "manifests" / f"{stem}.intake.json"
            audit_report = out_root / "audits" / f"{stem}.media-audit.json"
            command([
                sys.executable, str(ZIP_INTAKE),
                "--archive", str(archive),
                "--out", str(extracted),
                "--manifest", str(manifest),
                "--max-uncompressed-gb", str(max_uncompressed_gb),
            ])
            command([
                sys.executable, str(MEDIA_AUDIT),
                "--manifest", str(manifest),
                "--root", str(extracted),
                "--out", str(audit_report),
                "--timeout", "30",
            ])
            audit = json.loads(audit_report.read_text(encoding="utf-8"))
            archive_results.append({
                "file_key": row["file_key"],
                "role": row["role"],
                "extracted_manifest": str(manifest),
                "audit_report": str(audit_report),
                "media_items_audited": audit.get("media_items_audited", 0),
                "status_counts": audit.get("status_counts", {}),
            })

    report = {
        "schema_version": 1,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "record_id": "15340287",
        "doi": "10.5281/zenodo.15340287",
        "license_id": "cc-by-4.0",
        "quarantine_root": str(out_root),
        "metadata_preflight_requested": True,
        "acquisition_requested": acquire,
        "archive_inspection_requested": inspect,
        "archive_results": archive_results,
        "rights_reviewed": False,
        "commercial_ml_cleared": False,
        "asset_provenance_reviewed": False,
        "privacy_reviewed": False,
        "training_approved": False,
        "status": "TECHNICAL_PREFLIGHT_ONLY" if not inspect else "QUARANTINE_TECHNICAL_AUDIT_ONLY",
        "notice": (
            "No legal clearance or training approval is granted. Image decoding and "
            "hash checks do not replace human privacy review, annotation review, or "
            "product-specific task-fit validation."
        ),
    }
    report_path = out_root / "PUI89_MDDROBOTS_WAVE66_PIPELINE_REPORT.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-root", type=Path, required=True)
    parser.add_argument("--acquire", action="store_true",
                        help="Download the four exact allowlisted public ZIP files.")
    parser.add_argument("--inspect", action="store_true",
                        help="Extract existing archives and audit image decodability/hashes.")
    parser.add_argument("--max-uncompressed-gb-per-archive", type=float, default=8.0)
    parser.add_argument("--timeout", type=int, default=90)
    args = parser.parse_args()
    try:
        report = run_pipeline(
            args.out_root, acquire=args.acquire, inspect=args.inspect,
            max_uncompressed_gb=args.max_uncompressed_gb_per_archive,
            timeout=args.timeout,
        )
        print(json.dumps({
            "status": report["status"],
            "acquisition_requested": report["acquisition_requested"],
            "archive_inspection_requested": report["archive_inspection_requested"],
            "archives_inspected": len(report["archive_results"]),
            "training_approved": report["training_approved"],
            "report": str(args.out_root.expanduser().resolve() / "PUI89_MDDROBOTS_WAVE66_PIPELINE_REPORT.json"),
        }, indent=2))
        return 0
    except (PipelineError, OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
