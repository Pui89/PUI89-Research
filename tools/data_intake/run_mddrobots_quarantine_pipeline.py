#!/usr/bin/env python3
"""Run MDDRobots intake with an offline-capable inspection path.

Default mode performs publisher metadata preflight. --acquire explicitly opts in
to transfer. --inspect audits archives already present in quarantine and does
not require network access unless --acquire is also supplied.
All outputs must remain outside this Git repository.
"""
from __future__ import annotations
import argparse, csv, json, subprocess, sys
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

def needs_network_preflight(acquire: bool, inspect: bool) -> bool:
    return acquire or not inspect

def command(args: list[str]) -> None:
    print("+", " ".join(args), flush=True)
    subprocess.run(args, check=True)

def write_report(out_root: Path, report: dict) -> Path:
    path = out_root / "PUI89_MDDROBOTS_WAVE67_PIPELINE_REPORT.json"
    path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return path

def run_pipeline(out_root: Path, acquire: bool = False, inspect: bool = False,
                 max_uncompressed_gb: float = 8.0, timeout: int = 90) -> dict:
    out_root = ensure_outside_repo(out_root)
    rows = load_allowlist()
    out_root.mkdir(parents=True, exist_ok=True)
    report = {
        "schema_version": 2, "created_utc": datetime.now(timezone.utc).isoformat(),
        "record_id": "15340287", "doi": "10.5281/zenodo.15340287",
        "license_id": "cc-by-4.0", "quarantine_root": str(out_root),
        "metadata_preflight_requested": needs_network_preflight(acquire, inspect),
        "metadata_preflight_completed": False, "acquisition_requested": acquire,
        "archive_inspection_requested": inspect, "archive_results": [],
        "rights_reviewed": False, "commercial_ml_cleared": False,
        "asset_provenance_reviewed": False, "privacy_reviewed": False,
        "training_approved": False, "status": "IN_PROGRESS"
    }
    try:
        if needs_network_preflight(acquire, inspect):
            cmd = [sys.executable, str(DOWNLOADER), "--allowlist", str(ALLOWLIST),
                   "--out-root", str(out_root), "--max-total-gb", "10", "--timeout", str(timeout)]
            if acquire:
                cmd.append("--confirm-download")
            command(cmd)
            report["metadata_preflight_completed"] = True
        if inspect:
            for row in rows:
                archive = out_root / row["file_key"]
                if not archive.is_file():
                    raise PipelineError(f"Archive missing: {archive}. Run with --acquire when network access is available.")
                stem = archive.name[:-4] if archive.name.lower().endswith(".zip") else archive.stem
                extracted = out_root / "extracted" / stem
                manifest = out_root / "manifests" / f"{stem}.intake.json"
                audit_report = out_root / "audits" / f"{stem}.media-audit.json"
                command([sys.executable, str(ZIP_INTAKE), "--archive", str(archive),
                         "--out", str(extracted), "--manifest", str(manifest),
                         "--max-uncompressed-gb", str(max_uncompressed_gb)])
                command([sys.executable, str(MEDIA_AUDIT), "--manifest", str(manifest),
                         "--root", str(extracted), "--out", str(audit_report), "--timeout", "30"])
                audit = json.loads(audit_report.read_text(encoding="utf-8"))
                report["archive_results"].append({
                    "file_key": row["file_key"], "role": row["role"],
                    "extracted_manifest": str(manifest), "audit_report": str(audit_report),
                    "media_items_audited": audit.get("media_items_audited", 0),
                    "status_counts": audit.get("status_counts", {})
                })
        report["status"] = ("QUARANTINE_TECHNICAL_AUDIT_ONLY" if inspect else
                            "ACQUISITION_REQUESTED_PREFLIGHT_COMPLETED" if acquire else
                            "TECHNICAL_PREFLIGHT_ONLY")
        report["notice"] = ("No legal clearance or training approval is granted. Technical hashes "
                            "and decoding do not replace privacy, annotation, or task-fit review.")
        write_report(out_root, report)
        return report
    except (PipelineError, OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        report.update({"status": "BLOCKED", "error_type": type(exc).__name__, "error": str(exc),
                       "notice": "Operation incomplete; existing files remain quarantined. No clearance is implied."})
        write_report(out_root, report)
        raise PipelineError(f"{exc} (failure report: {out_root / 'PUI89_MDDROBOTS_WAVE67_PIPELINE_REPORT.json'})") from exc

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-root", type=Path, required=True)
    parser.add_argument("--acquire", action="store_true", help="Download the four pinned public ZIPs; network required.")
    parser.add_argument("--inspect", action="store_true", help="Inspect existing quarantine ZIPs; offline-capable.")
    parser.add_argument("--max-uncompressed-gb-per-archive", type=float, default=8.0)
    parser.add_argument("--timeout", type=int, default=90)
    args = parser.parse_args()
    try:
        report = run_pipeline(args.out_root, acquire=args.acquire, inspect=args.inspect,
                              max_uncompressed_gb=args.max_uncompressed_gb_per_archive, timeout=args.timeout)
        print(json.dumps({"status": report["status"],
                          "metadata_preflight_completed": report["metadata_preflight_completed"],
                          "acquisition_requested": report["acquisition_requested"],
                          "archive_inspection_requested": report["archive_inspection_requested"],
                          "archives_inspected": len(report["archive_results"]),
                          "training_approved": report["training_approved"]}, indent=2))
        return 0
    except (PipelineError, OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
