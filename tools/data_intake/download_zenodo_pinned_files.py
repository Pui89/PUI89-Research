#!/usr/bin/env python3
"""Download only explicitly allowlisted files from one pinned public Zenodo record.

Metadata preflight is read-only. A download requires --confirm-download, a pinned
record DOI and licence, matching publisher MD5 values, and an output directory
outside this Git repository. Archives are never extracted. Receipts keep every
rights/provenance/privacy/training clearance false.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

RECORD_ID = "15340287"
DOI = "10.5281/zenodo.15340287"
LICENSE_ID = "cc-by-4.0"
API_URL = f"https://zenodo.org/api/records/{RECORD_ID}"
USER_AGENT = "PUI89-Pinned-Zenodo-Intake/1.0"
CHUNK = 1024 * 1024
MD5_RE = re.compile(r"^[0-9a-f]{32}$")


class IntakeError(RuntimeError):
    pass


def fetch_json(url: str, timeout: int = 60) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def digest_file(path: Path, algorithm: str) -> str:
    digest = hashlib.new(algorithm)
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(CHUNK), b""):
            digest.update(block)
    return digest.hexdigest()


def load_allowlist(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise IntakeError("Allowlist is empty.")
    seen = set()
    for row in rows:
        key = row.get("file_key", "")
        md5 = row.get("expected_md5", "")
        if not key or Path(key).name != key or key in seen:
            raise IntakeError(f"Unsafe, blank or duplicate file key: {key!r}")
        if not MD5_RE.fullmatch(md5):
            raise IntakeError(f"Invalid expected MD5 for {key}.")
        if row.get("record_id") != RECORD_ID or row.get("doi") != DOI:
            raise IntakeError(f"Allowlist record pin mismatch for {key}.")
        if row.get("license_id") != LICENSE_ID:
            raise IntakeError(f"Allowlist licence pin mismatch for {key}.")
        seen.add(key)
    return rows


def preflight(record: dict, rows: list[dict], max_total_gb: float) -> list[dict]:
    if str(record.get("id")) != RECORD_ID or str(record.get("doi", "")).lower() != DOI:
        raise IntakeError("Zenodo record ID/DOI does not match the pinned source.")
    metadata = record.get("metadata") or {}
    license_obj = metadata.get("license") or {}
    license_id = license_obj.get("id") or ""
    if license_id.lower() != LICENSE_ID:
        raise IntakeError(f"Record licence mismatch: expected {LICENSE_ID}, received {license_id!r}.")
    if "multi-domain dataset for robots" not in str(metadata.get("title", "")).lower():
        raise IntakeError("Unexpected Zenodo record title; refusing source substitution.")

    remote = {item.get("key"): item for item in record.get("files", [])}
    selected = []
    total = 0
    for row in rows:
        key = row["file_key"]
        item = remote.get(key)
        if not item:
            raise IntakeError(f"Allowlisted file is absent from the pinned record: {key}")
        checksum = str(item.get("checksum", "")).lower()
        if checksum.startswith("md5:"):
            checksum = checksum[4:]
        if checksum != row["expected_md5"]:
            raise IntakeError(f"Publisher checksum mismatch for {key}.")
        size = int(item.get("size", 0))
        if size <= 0:
            raise IntakeError(f"Missing/invalid publisher file size for {key}.")
        total += size
        selected.append({"key": key, "size": size, "md5": checksum,
                         "download_url": (item.get("links") or {}).get("self")})
    if total > max_total_gb * 1024**3:
        raise IntakeError(f"Selected files total {total} bytes, above --max-total-gb={max_total_gb}.")
    return selected


def download_one(item: dict, out_root: Path, timeout: int) -> dict:
    key = item["key"]
    destination = out_root / key
    partial = out_root / (key + ".part")
    if destination.exists():
        raise IntakeError(f"Refusing to overwrite existing file: {destination}")
    url = item.get("download_url")
    if not url:
        raise IntakeError(f"Zenodo did not provide a download URL for {key}.")
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response, partial.open("wb") as output:
            while True:
                block = response.read(CHUNK)
                if not block:
                    break
                output.write(block)
    except Exception:
        partial.unlink(missing_ok=True)
        raise
    actual_size = partial.stat().st_size
    if actual_size != item["size"]:
        raise IntakeError(f"Size mismatch for {key}: expected {item['size']}, got {actual_size}.")
    actual_md5 = digest_file(partial, "md5")
    if actual_md5 != item["md5"]:
        raise IntakeError(f"MD5 mismatch for {key}; partial archive retained for diagnosis.")
    actual_sha256 = digest_file(partial, "sha256")
    with partial.open("rb") as stream:
        if stream.read(4)[:2] != b"PK":
            raise IntakeError(f"Downloaded response is not a ZIP archive: {key}")
    os.replace(partial, destination)
    return {
        "file": str(destination), "bytes": actual_size,
        "publisher_md5": actual_md5, "sha256": actual_sha256,
        "status": "DOWNLOADED_QUARANTINE_NOT_CLEARED",
        "rights_reviewed": False, "commercial_ml_cleared": False,
        "asset_provenance_reviewed": False, "privacy_reviewed": False,
        "training_approved": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allowlist", type=Path, required=True)
    parser.add_argument("--out-root", type=Path, required=True)
    parser.add_argument("--max-total-gb", type=float, default=10.0)
    parser.add_argument("--timeout", type=int, default=90)
    parser.add_argument("--confirm-download", action="store_true",
                        help="Explicitly authorize transfer of the exact allowlisted public archives.")
    args = parser.parse_args()
    try:
        rows = load_allowlist(args.allowlist)
        record = fetch_json(API_URL, args.timeout)
        selected = preflight(record, rows, args.max_total_gb)
        print(json.dumps({
            "record_id": RECORD_ID, "doi": DOI, "license_id": LICENSE_ID,
            "selected_files": [{"key": x["key"], "bytes": x["size"], "md5": x["md5"]} for x in selected],
            "total_bytes": sum(x["size"] for x in selected),
            "download_authorized": bool(args.confirm_download),
            "notice": "Publisher metadata preflight only; no legal or training clearance is granted."
        }, indent=2))
        if not args.confirm_download:
            print("PREFLIGHT ONLY: re-run with --confirm-download after source review.")
            return 0

        out_root = args.out_root.expanduser().resolve()
        repo_root = Path(__file__).resolve().parents[2]
        try:
            out_root.relative_to(repo_root)
        except ValueError:
            pass
        else:
            raise IntakeError("Output must be outside the Git repository; do not commit dataset binaries.")
        out_root.mkdir(parents=True, exist_ok=True)
        receipts = [download_one(item, out_root, args.timeout) for item in selected]
        receipt = {
            "record_id": RECORD_ID, "doi": DOI, "license_id": LICENSE_ID,
            "files": receipts, "downloaded_count": len(receipts),
            "rights_reviewed": False, "commercial_ml_cleared": False,
            "asset_provenance_reviewed": False, "privacy_reviewed": False,
            "training_approved": False,
            "status": "DOWNLOADED_QUARANTINE_NOT_CLEARED",
        }
        receipt_path = out_root / "PUI89_MDDROBOTS_WAVE65_RECEIPT.json"
        receipt_path.write_text(json.dumps(receipt, indent=2), encoding="utf-8")
        print(json.dumps(receipt, indent=2))
        return 0
    except (IntakeError, OSError, urllib.error.URLError, json.JSONDecodeError, ValueError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
