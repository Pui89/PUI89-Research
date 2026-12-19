#!/usr/bin/env python3
"""Read-only Hugging Face model metadata scanner for PUI89.

Only public model metadata/model cards are requested. This script never fetches
weight files, runs inference, downloads datasets, or authorizes training.
Country/control, commercial rights, upstream data provenance and policy
compatibility remain explicit human/legal review gates.
"""
from __future__ import annotations

import argparse
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_QUERIES = {
    "vision": ["self-supervised vision", "image feature extraction", "video understanding"],
    "time_series": ["time series anomaly detection", "time series forecasting", "sensor fault detection"],
    "depth_geometry": ["stereo depth", "3d reconstruction", "monocular depth"],
    "robotics": ["robot perception", "legged robot", "robot vibration"],
}
BLOCKED_NAME_TOKENS = ("qwen", "deepseek", "thucy", "thu-sail")


def request_json(url: str, timeout: int = 20):
    req = urllib.request.Request(url, headers={"User-Agent": "PUI89-ModelMetadataAudit/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def search_models(query: str, limit: int = 30):
    params = urllib.parse.urlencode({
        "search": query, "sort": "lastModified", "direction": "-1",
        "limit": limit, "full": "false"
    })
    return request_json("https://huggingface.co/api/models?" + params)


def get_model_card(repo_id: str):
    # Metadata endpoint only; no safetensors/bin/model files are fetched.
    return request_json("https://huggingface.co/api/models/" + urllib.parse.quote(repo_id, safe="/"))


def screen_metadata(item: dict, query_group: str) -> dict:
    repo_id = item.get("modelId") or item.get("id") or ""
    tags = item.get("tags") or []
    license_tags = [tag.split(":", 1)[1] for tag in tags if tag.startswith("license:")]
    blocked = any(token in repo_id.lower() for token in BLOCKED_NAME_TOKENS)
    return {
        "repo_id": repo_id,
        "query_group": query_group,
        "publisher_namespace": repo_id.split("/", 1)[0] if "/" in repo_id else "",
        "revision": item.get("sha") or "",
        "last_modified": item.get("lastModified") or "",
        "pipeline_tag": item.get("pipeline_tag") or "",
        "license_tags": license_tags,
        "gated": bool(item.get("gated", False)),
        "downloads_30d": item.get("downloads", 0),
        "likes": item.get("likes", 0),
        "blocked_name_match": blocked,
        "metadata_screen": "EXCLUDE_NAME_MATCH" if blocked else "DISCOVERY_ONLY",
        "country_control_review": "NOT_VERIFIED",
        "commercial_rights_review": "NOT_VERIFIED",
        "upstream_data_review": "NOT_VERIFIED",
        "china_dependency_review": "NOT_VERIFIED",
        "weight_download_authorized": False,
        "training_authorized": False,
    }


def scan(queries=None, limit=30, pause=0.25):
    results = {}
    for group, terms in (queries or DEFAULT_QUERIES).items():
        seen = set()
        rows = []
        for term in terms:
            try:
                for item in search_models(term, limit=limit):
                    repo_id = item.get("modelId") or item.get("id")
                    if not repo_id or repo_id in seen:
                        continue
                    seen.add(repo_id)
                    rows.append(screen_metadata(item, group))
            except (urllib.error.URLError, TimeoutError, ValueError) as exc:
                rows.append({"query": term, "error": str(exc), "metadata_screen": "SCAN_ERROR"})
            time.sleep(pause)
        results[group] = rows
    return {
        "schema_version": "1.0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": "Hugging Face public model metadata API",
        "weights_downloaded": False,
        "inference_run": False,
        "training_authorized": False,
        "results": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="reports/huggingface_daily_metadata_watch.json")
    parser.add_argument("--limit", type=int, default=30)
    args = parser.parse_args()
    report = scan(limit=max(1, min(args.limit, 100)))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    count = sum(len(rows) for rows in report["results"].values())
    print(f"DISCOVERY_ONLY: recorded {count} metadata rows at {out}")
    print("No model weights or datasets downloaded; no inference or training performed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
