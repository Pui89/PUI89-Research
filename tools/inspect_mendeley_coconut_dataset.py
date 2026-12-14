#!/usr/bin/env python3
"""Inspect the public Mendeley Data API for one dataset; never downloads media."""
from __future__ import annotations
import argparse, json, sys, urllib.error, urllib.request
from datetime import datetime, timezone
from pathlib import Path

BASE = "https://api.data.mendeley.com"
DATASET = "w4t73tvrf8"
VERSION = "1"

def get_json(url: str):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.mendeley-public-dataset.1+json",
        "User-Agent": "PUI89-dataset-intake/1.0"
    })
    with urllib.request.urlopen(req, timeout=30) as response:
        raw = response.read()
        return response.status, response.headers, json.loads(raw.decode("utf-8"))

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, default=Path("quarantine/mendeley-w4t73tvrf8-inspection"))
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    urls = {
        "dataset_metadata": f"{BASE}/datasets/{DATASET}?version={VERSION}",
        "file_list": f"{BASE}/datasets/publics/{DATASET}/files?version={VERSION}&$start=0&$limit=100",
        "zip_metadata": f"{BASE}/datasets/{DATASET}/zip?version={VERSION}",
    }
    report = {
        "dataset_id": DATASET, "version": VERSION,
        "inspected_at_utc": datetime.now(timezone.utc).isoformat(),
        "warning": "Metadata inspection only. No media files downloaded or approved.",
        "responses": {}
    }
    failed = False
    for key, url in urls.items():
        try:
            status, headers, payload = get_json(url)
            (args.out / f"{key}.json").write_text(
                json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
            report["responses"][key] = {
                "url": url, "http_status": status,
                "content_type": headers.get("Content-Type"),
                "saved": f"{key}.json", "payload": payload
            }
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError) as exc:
            failed = True
            report["responses"][key] = {"url": url, "error": str(exc)}
    (args.out / "inspection_report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: ({"error": v["error"]} if "error" in v else
                          {"http_status": v["http_status"], "content_type": v["content_type"],
                           "saved": v["saved"]})
                      for k, v in report["responses"].items()}, indent=2))
    print("INSPECTION_FAILED" if failed else "INSPECTION_COMPLETE_MEDIA_NOT_DOWNLOADED")
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
