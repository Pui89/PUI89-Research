#!/usr/bin/env python3
"""Download a public Mendeley Data ZIP with retries, resume, and integrity checks.

This stages the original archive only. It does not extract, inspect, license-clear,
or approve data for model training. Run from a machine with outbound HTTPS access.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import random
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.data.mendeley.com"
USER_AGENT = "PUI89-DataIntake/1.0 (public-dataset-fetcher)"
CHUNK = 1024 * 1024

class FetchError(RuntimeError):
    pass

def request(url: str, timeout: int, attempts: int):
    last = None
    for n in range(attempts):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": USER_AGENT,
                "Accept": "application/json, application/zip, */*",
            })
            return urllib.request.urlopen(req, timeout=timeout)
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last = exc
            if n + 1 < attempts:
                delay = min(30, 2 ** n) + random.random()
                print(f"Retry {n+1}/{attempts-1} after network error: {exc}; wait {delay:.1f}s", file=sys.stderr)
                time.sleep(delay)
    raise FetchError(f"Network request failed after {attempts} attempts: {last}")

def get_json(url: str, timeout: int, attempts: int):
    with request(url, timeout, attempts) as response:
        return json.loads(response.read().decode("utf-8"))

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(CHUNK), b""):
            h.update(block)
    return h.hexdigest()

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dataset-id", required=True, help="Public Mendeley dataset short ID or UUID")
    ap.add_argument("--version", type=int, default=None, help="Dataset version; defaults to latest")
    ap.add_argument("--out", type=Path, required=True, help="Destination ZIP path outside Git")
    ap.add_argument("--timeout", type=int, default=60)
    ap.add_argument("--attempts", type=int, default=6)
    ap.add_argument("--max-gb", type=float, default=20)
    args = ap.parse_args()

    dataset_id = urllib.parse.quote(args.dataset_id, safe="-")
    meta_url = f"{API}/datasets/{dataset_id}"
    try:
        metadata = get_json(meta_url, args.timeout, args.attempts)
        version = args.version or int(metadata.get("version") or 1)
        license_info = metadata.get("data_licence") or {}
        print(json.dumps({
            "dataset_id": metadata.get("id", args.dataset_id),
            "name": metadata.get("name"),
            "version": version,
            "licence": license_info.get("short_name"),
            "licence_url": license_info.get("url"),
            "source": meta_url,
        }, indent=2))

        zip_meta_url = f"{API}/datasets/{dataset_id}/zip?version={version}"
        zip_meta = get_json(zip_meta_url, args.timeout, args.attempts)
        status = str(zip_meta.get("status", "")).upper()
        expected_size = zip_meta.get("size")
        expected_hash = zip_meta.get("sha256_hash")
        if status and status not in {"READY", "COMPLETED", "AVAILABLE"}:
            raise FetchError(f"Archive is not ready (status={status}). Retry later; no download started.")
        if expected_size and int(expected_size) > args.max_gb * 1024**3:
            raise FetchError(f"Archive is too large ({expected_size} bytes); max is {args.max_gb} GiB.")

        # The public API redirects this endpoint to a time-limited download URL.
        download_url = f"{API}/datasets/{dataset_id}/zip/file_downloaded?version={version}"
        out = args.out.expanduser().resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        part = out.with_suffix(out.suffix + ".part")
        offset = part.stat().st_size if part.exists() else 0
        headers = {"User-Agent": USER_AGENT, "Accept": "application/zip, */*"}
        if offset:
            headers["Range"] = f"bytes={offset}-"
        req = urllib.request.Request(download_url, headers=headers)
        last = None
        for attempt in range(args.attempts):
            try:
                with urllib.request.urlopen(req, timeout=args.timeout) as response:
                    code = getattr(response, "status", response.getcode())
                    if offset and code != 206:
                        offset = 0
                        part.unlink(missing_ok=True)
                    mode = "ab" if offset and code == 206 else "wb"
                    with part.open(mode) as stream:
                        while True:
                            block = response.read(CHUNK)
                            if not block:
                                break
                            stream.write(block)
                    break
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                last = exc
                if attempt + 1 < args.attempts:
                    time.sleep(min(30, 2 ** attempt))
                    continue
                raise FetchError(f"Download failed after retries: {last}") from exc

        actual_size = part.stat().st_size
        if actual_size == 0:
            raise FetchError("Downloaded file is empty.")
        if actual_size > args.max_gb * 1024**3:
            raise FetchError("Downloaded archive exceeds configured maximum size.")
        if expected_size and actual_size != int(expected_size):
            raise FetchError(f"Size mismatch: expected {expected_size}, got {actual_size}. Keep .part and retry.")
        actual_hash = sha256(part)
        if expected_hash and actual_hash.lower() != str(expected_hash).lower():
            raise FetchError("SHA-256 mismatch. Archive retained as .part; do not use it.")
        # Basic ZIP signature check without extracting untrusted contents.
        with part.open("rb") as stream:
            signature = stream.read(4)
        if signature[:2] != b"PK":
            raise FetchError("Downloaded response is not a ZIP archive; retained as .part.")
        os.replace(part, out)
        receipt = {
            "dataset_id": metadata.get("id", args.dataset_id),
            "dataset_name": metadata.get("name"),
            "version": version,
            "source_url": meta_url,
            "licence": license_info.get("short_name"),
            "licence_url": license_info.get("url"),
            "archive": str(out),
            "bytes": actual_size,
            "sha256": actual_hash,
            "downloaded_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "rights_reviewed": False,
            "commercial_ml_cleared": False,
            "asset_provenance_reviewed": False,
            "privacy_reviewed": False,
            "training_approved": False,
            "status": "DOWNLOADED_NOT_CLEARED",
        }
        receipt_path = out.with_suffix(out.suffix + ".receipt.json")
        receipt_path.write_text(json.dumps(receipt, indent=2), encoding="utf-8")
        print(json.dumps(receipt, indent=2))
        return 0
    except (FetchError, urllib.error.HTTPError, json.JSONDecodeError, KeyError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        if "Temporary failure in name resolution" in str(exc) or "Name or service not known" in str(exc):
            print("ACTION: run this script on a workstation/network with DNS + outbound HTTPS to api.data.mendeley.com; this runtime cannot bypass DNS restrictions.", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
