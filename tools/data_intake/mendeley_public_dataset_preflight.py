#!/usr/bin/env python3
"""Metadata-first preflight for a Mendeley Data public dataset.

Mendeley Data API documents OAuth2 authorization. Supply a short-lived access
token through MENDELEY_ACCESS_TOKEN; never put credentials in source control.
Default behavior is metadata-only. --download explicitly requests a ZIP into
quarantine after provider size/hash metadata is available. Never extracts,
uploads, trains, or runs GitHub Actions.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlencode

API = "https://api.data.mendeley.com"
ACCEPT = "application/vnd.mendeley-public-dataset.1+json"


def get_json(url: str, token: str) -> dict:
    req = urllib.request.Request(
        url,
        headers={
            "Accept": ACCEPT,
            "Authorization": f"Bearer {token}",
            "User-Agent": "PUI89-safe-intake-preflight/1.1",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=45) as response:
            if response.status != 200:
                raise RuntimeError(f"Unexpected HTTP status: {response.status}")
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if exc.code in (401, 403):
            raise RuntimeError(
                f"Mendeley API returned HTTP {exc.code}; token is missing, expired, "
                "or lacks access. Do not attempt to bypass authentication."
            ) from exc
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-id", required=True)
    parser.add_argument("--version", required=True, type=int)
    parser.add_argument("--download", action="store_true", help="Explicitly download ZIP to quarantine")
    parser.add_argument("--quarantine", type=Path, default=Path("quarantine"))
    parser.add_argument("--max-bytes", type=int, default=2_000_000_000)
    args = parser.parse_args()

    dataset_id = args.dataset_id.strip()
    if not dataset_id or "/" in dataset_id or ".." in dataset_id:
        parser.error("dataset-id must be a plain Mendeley dataset identifier")
    if args.version < 1:
        parser.error("version must be >= 1")

    token = os.environ.get("MENDELEY_ACCESS_TOKEN", "").strip()
    if not token:
        print(
            "AUTHENTICATION REQUIRED: set MENDELEY_ACCESS_TOKEN to a valid "
            "Mendeley OAuth2 access token. No request or download was made.",
            file=sys.stderr,
        )
        return 2

    query = urlencode({"version": args.version})
    base = f"{API}/datasets/{dataset_id}"
    print("MODE:", "DOWNLOAD REQUESTED" if args.download else "METADATA ONLY")
    try:
        metadata = get_json(f"{base}?{query}", token)
        print("DATASET METADATA:")
        print(json.dumps(metadata, indent=2, sort_keys=True))

        files_url = f"{API}/datasets/publics/{dataset_id}/files?{query}&$limit=100"
        files = get_json(files_url, token)
        print("FILE MANIFEST:")
        print(json.dumps(files, indent=2, sort_keys=True))

        zip_meta = get_json(f"{base}/zip?{query}", token)
        print("ZIP METADATA:")
        print(json.dumps(zip_meta, indent=2, sort_keys=True))

        size = zip_meta.get("size")
        expected_hash = zip_meta.get("sha256_hash")
        download_url = zip_meta.get("url")
        status = zip_meta.get("status")
        if status and status != "COMPLETED":
            raise RuntimeError(f"Provider ZIP status is {status}; wait for completion")
        if size is None or not download_url:
            raise RuntimeError("Provider ZIP metadata lacks final URL or archive size")
        if int(size) > args.max_bytes:
            raise RuntimeError(f"Archive exceeds max-bytes: {size} > {args.max_bytes}")
        if not args.download:
            print("DRY RUN COMPLETE — no binary downloaded.")
            return 0
        if not str(download_url).startswith("https://"):
            raise RuntimeError("Refusing non-HTTPS download URL")

        args.quarantine.mkdir(parents=True, exist_ok=True)
        destination = args.quarantine / f"{dataset_id}-v{args.version}.zip"
        if destination.exists():
            raise RuntimeError(f"Refusing to overwrite existing file: {destination}")
        request = urllib.request.Request(
            download_url,
            headers={"User-Agent": "PUI89-safe-intake-preflight/1.1"},
        )
        digest = hashlib.sha256()
        total = 0
        with urllib.request.urlopen(request, timeout=120) as response, destination.open("xb") as out:
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                total += len(chunk)
                if total > args.max_bytes:
                    raise RuntimeError("Download exceeded configured max-bytes limit")
                digest.update(chunk)
                out.write(chunk)
        actual_hash = digest.hexdigest()
        if total != int(size):
            raise RuntimeError(f"Size mismatch: expected {size}, received {total}")
        if expected_hash and actual_hash.lower() != str(expected_hash).lower():
            raise RuntimeError("SHA-256 mismatch; quarantine file must not be used")
        print(json.dumps({
            "status": "DOWNLOADED_TO_QUARANTINE",
            "path": str(destination),
            "bytes": total,
            "sha256": actual_hash,
            "provider_sha256": expected_hash,
        }, indent=2))
        return 0
    except (urllib.error.URLError, TimeoutError, ValueError, RuntimeError, OSError) as exc:
        print(f"INTAKE STOPPED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
