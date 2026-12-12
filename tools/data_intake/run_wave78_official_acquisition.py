#!/usr/bin/env python3
"""Wave 78 official-source acquisition for two pre-screened RGB-D datasets.

Default is metadata-only. --download is required to transfer bytes. Downloads
are streamed to a quarantine directory outside Git, with source licence,
version, size, archive checksum, and local SHA-256 recorded. No extraction,
annotation, training, or evaluation is performed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

USER_AGENT = "PUI89-Wave78-Official-Source-Intake/1.0"
MENDELEY_ID = "px5p6zdk6k"
MENDELEY_VERSION = 3
ZENODO_ID = "7457983"
EXPECTED_LICENSE = "CC-BY-4.0"
CHUNK = 1024 * 1024


class IntakeBlocked(RuntimeError):
    pass


def request_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "application/json",
    })
    with urllib.request.urlopen(req, timeout=45) as response:
        if response.status != 200:
            raise IntakeBlocked(f"Unexpected HTTP status {response.status}: {url}")
        return json.loads(response.read().decode("utf-8"))


def probe_baby_broccoli() -> dict:
    base = f"https://api.data.mendeley.com/datasets/{MENDELEY_ID}"
    meta = request_json(f"{base}?version={MENDELEY_VERSION}")
    license_info = meta.get("data_licence") or {}
    license_id = str(license_info.get("short_name") or license_info.get("name") or "").strip()
    zip_meta = request_json(f"{base}/zip?version={MENDELEY_VERSION}")
    size = zip_meta.get("size")
    status = str(zip_meta.get("status") or "").upper()
    if license_id.lower().replace("_", "-") not in {"cc-by-4.0", "cc by 4.0", "ccby4.0"}:
        raise IntakeBlocked(f"Mendeley API licence is not explicitly CC BY 4.0: {license_id!r}")
    if status and status not in {"READY", "COMPLETED", "AVAILABLE"}:
        raise IntakeBlocked(f"Mendeley archive is not ready: {status}")
    if not isinstance(size, int) or size <= 0:
        raise IntakeBlocked("Mendeley API did not provide a positive archive size")
    return {
        "candidate_id": "W78-001",
        "name": "Field-Acquired Baby Broccoli RGB-D",
        "source_url": f"https://data.mendeley.com/datasets/{MENDELEY_ID}/{MENDELEY_VERSION}",
        "api_url": base,
        "version": MENDELEY_VERSION,
        "license": license_id,
        "capture_country": "Australia",
        "size_bytes": size,
        "expected_sha256": zip_meta.get("sha256_hash"),
        "download_url": f"{base}/zip/file_downloaded?version={MENDELEY_VERSION}",
        "file_name": f"baby-broccoli-rgbd-v{MENDELEY_VERSION}.zip",
        "download_authorized_by_wave74": True,
        "training_authorized": False,
    }


def probe_we3ds() -> dict:
    record = request_json(f"https://zenodo.org/api/records/{ZENODO_ID}")
    metadata = record.get("metadata") or {}
    license_info = metadata.get("license") or {}
    license_id = str(license_info.get("id") or "").strip()
    if license_id.lower() != EXPECTED_LICENSE.lower():
        raise IntakeBlocked(f"Zenodo record licence is not CC BY 4.0: {license_id!r}")
    files = record.get("files") or []
    matches = [f for f in files if f.get("key") == "WE3DS.zip"]
    if len(matches) != 1:
        raise IntakeBlocked("Expected exactly one official WE3DS.zip file in Zenodo record")
    item = matches[0]
    links = item.get("links") or {}
    url = links.get("content") or links.get("download")
    if not url or not isinstance(item.get("size"), int) or item["size"] <= 0:
        raise IntakeBlocked("Zenodo file metadata lacks a valid size or direct file URL")
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.hostname not in {"zenodo.org", "www.zenodo.org"}:
        raise IntakeBlocked("Zenodo file URL is not an official HTTPS Zenodo URL")
    checksum = str(item.get("checksum") or "")
    if not checksum.lower().startswith("md5:"):
        raise IntakeBlocked("Zenodo record does not provide the expected MD5 checksum")
    return {
        "candidate_id": "W78-002",
        "name": "WE3DS RGB-D agriculture dataset",
        "source_url": f"https://zenodo.org/records/{ZENODO_ID}",
        "api_url": f"https://zenodo.org/api/records/{ZENODO_ID}",
        "version": "v1",
        "license": license_id,
        "capture_country": "Austria",
        "size_bytes": item["size"],
        "expected_md5": checksum.split(":", 1)[1],
        "download_url": url,
        "file_name": "WE3DS.zip",
        "download_authorized_by_wave74": True,
        "training_authorized": False,
    }


def download_one(item: dict, quarantine: Path, max_bytes: int) -> dict:
    if item.get("download_authorized_by_wave74") is not True:
        raise IntakeBlocked("No Wave 74 sample-first acquisition permission")
    if item.get("license", "").lower().replace("_", "-") not in {
        "cc-by-4.0", "cc by 4.0", "ccby4.0"
    }:
        raise IntakeBlocked("Exact source metadata does not confirm CC BY 4.0")
    if item.get("capture_country") not in {"Australia", "Austria"}:
        raise IntakeBlocked("Capture-country evidence is missing or outside this approved source list")
    size = int(item["size_bytes"])
    if size > max_bytes:
        raise IntakeBlocked(f"Archive exceeds configured limit: {size} > {max_bytes}")
    free = shutil.disk_usage(quarantine if quarantine.exists() else quarantine.parent).free
    if free < size + 1_000_000_000:
        raise IntakeBlocked("Insufficient free disk space (requires archive size plus 1 GB reserve)")
    quarantine.mkdir(parents=True, exist_ok=True)
    target = quarantine / item["file_name"]
    if target.exists():
        raise IntakeBlocked(f"Refusing to overwrite existing quarantine file: {target}")
    parsed = urlparse(item["download_url"])
    allowed_hosts = {"api.data.mendeley.com", "zenodo.org", "www.zenodo.org"}
    if parsed.scheme != "https" or parsed.hostname not in allowed_hosts:
        raise IntakeBlocked("Download URL is not an approved official HTTPS host")

    sha256 = hashlib.sha256()
    md5 = hashlib.md5()
    total = 0
    fd, temp_name = tempfile.mkstemp(prefix=".wave78-", suffix=".part", dir=quarantine)
    try:
        req = urllib.request.Request(item["download_url"], headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/zip, application/octet-stream, */*",
        })
        with os.fdopen(fd, "wb") as out, urllib.request.urlopen(req, timeout=120) as response:
            final = urlparse(response.geturl())
            host = final.hostname or ""
            if final.scheme != "https" or not (
                host in allowed_hosts or host.endswith(".amazonaws.com")
            ):
                raise IntakeBlocked(f"Unexpected download redirect host: {host}")
            while True:
                block = response.read(CHUNK)
                if not block:
                    break
                total += len(block)
                if total > max_bytes or total > size:
                    raise IntakeBlocked("Downloaded bytes exceed approved archive size/limit")
                sha256.update(block)
                md5.update(block)
                out.write(block)
        if total != size:
            raise IntakeBlocked(f"Archive size mismatch: expected {size}, received {total}")
        if item.get("expected_sha256") and sha256.hexdigest().lower() != item["expected_sha256"].lower():
            raise IntakeBlocked("Mendeley SHA-256 mismatch")
        if item.get("expected_md5") and md5.hexdigest().lower() != item["expected_md5"].lower():
            raise IntakeBlocked("Zenodo MD5 mismatch")
        os.replace(temp_name, target)
    except Exception:
        try:
            os.unlink(temp_name)
        except FileNotFoundError:
            pass
        raise

    receipt = {
        **{k: v for k, v in item.items() if k != "download_url"},
        "quarantine_file": target.name,
        "bytes_received": total,
        "sha256": sha256.hexdigest(),
        "computed_md5": md5.hexdigest(),
        "downloaded_status": "QUARANTINED_NOT_CLEARED",
        "privacy_review": "PENDING",
        "per_file_provenance_review": "PENDING",
        "annotation_review": "PENDING",
        "split_review": "PENDING",
        "training_authorized": False,
        "training_started": False,
    }
    receipt_path = target.with_suffix(target.suffix + ".pui89-receipt.json")
    receipt_path.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return receipt


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", choices=("baby-broccoli", "we3ds", "both"), default="both")
    p.add_argument("--quarantine", type=Path, default=Path.home() / "pui89-quarantine" / "wave78")
    p.add_argument("--download", action="store_true", help="Actually download official source archives")
    p.add_argument("--max-baby-gb", type=float, default=2.0)
    p.add_argument("--max-we3ds-gb", type=float, default=12.0)
    args = p.parse_args()
    try:
        probes = []
        if args.source in ("baby-broccoli", "both"):
            probes.append(probe_baby_broccoli())
        if args.source in ("we3ds", "both"):
            probes.append(probe_we3ds())
        print(json.dumps({"mode": "DOWNLOAD" if args.download else "METADATA_ONLY",
                          "sources": [{k: v for k, v in x.items() if k != "download_url"} for x in probes]},
                         indent=2, ensure_ascii=False))
        if not args.download:
            print("METADATA PREFLIGHT ONLY — no bytes downloaded.")
            return 0
        args.quarantine = args.quarantine.expanduser().resolve()
        args.quarantine.mkdir(parents=True, exist_ok=True)
        receipts = []
        for item in probes:
            limit_gb = args.max_baby_gb if item["candidate_id"] == "W78-001" else args.max_we3ds_gb
            receipts.append(download_one(item, args.quarantine, int(limit_gb * 1024**3)))
        print(json.dumps({"status": "QUARANTINE_ONLY", "receipts": receipts}, indent=2, ensure_ascii=False))
        print("No archive extraction, training, inference, or evaluation was started.")
        return 0
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError,
            ValueError, IntakeBlocked, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "BLOCKED", "error": str(exc),
                          "training_started": False}, indent=2), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
