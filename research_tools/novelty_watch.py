#!/usr/bin/env python3
"""Discover recently updated Hugging Face models relevant to PUI89 research.

This tool only reads public metadata. It never downloads model weights, datasets,
or executes third-party code. Run manually when online; no scheduler is installed.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

API = "https://huggingface.co/api/models"
DEFAULT_QUERIES = [
    "multimodal sensor fusion", "sensor fault detection", "anomaly detection",
    "audio visual event detection", "fire smoke detection", "smart home",
    "indoor robotics", "robot navigation", "terrain perception",
    "visual localization", "depth estimation", "lidar perception",
    "human action recognition", "time series forecasting", "road hazard detection",
    "agriculture vision", "coconut fruit classification", "vehicle perception",
    "wearable sensors", "edge ai",
]


def fetch_models(query: str, limit: int, timeout: int = 20) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode({
        "search": query, "sort": "lastModified", "direction": "-1",
        "limit": str(limit), "full": "false",
    })
    request = urllib.request.Request(
        f"{API}?{params}",
        headers={"User-Agent": "PUI89-Novelty-Watcher/0.1"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        payload = json.loads(response.read().decode("utf-8"))
    if not isinstance(payload, list):
        raise ValueError(f"Unexpected Hugging Face API response for query: {query}")
    return payload


def normalize(item: dict[str, Any], query: str) -> dict[str, Any]:
    model_id = item.get("modelId") or item.get("id") or ""
    return {
        "model_id": model_id,
        "url": f"https://huggingface.co/{model_id}" if model_id else None,
        "query": query,
        "last_modified": item.get("lastModified"),
        "created_at": item.get("createdAt"),
        "revision": item.get("sha"),
        "pipeline_tag": item.get("pipeline_tag"),
        "library_name": item.get("library_name"),
        "tags": item.get("tags") or [],
        "downloads": item.get("downloads"),
        "likes": item.get("likes"),
        "discovery_status": "DISCOVERED",
        "review_status": "REVIEW_REQUIRED",
    }


def load_seen(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data.get("first_seen", {})
    except (OSError, json.JSONDecodeError, AttributeError):
        return {}


def run(output_dir: Path, queries: list[str], limit: int) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    history_path = output_dir / "model_first_seen.json"
    first_seen = load_seen(history_path)
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()
    found: dict[str, dict[str, Any]] = {}
    errors: list[dict[str, str]] = []

    for query in queries:
        try:
            for raw in fetch_models(query, limit):
                row = normalize(raw, query)
                model_id = row["model_id"]
                if not model_id:
                    continue
                if model_id not in first_seen:
                    first_seen[model_id] = now
                    row["first_seen_by_pui89"] = now
                    row["discovery_status"] = "NEW_TO_PUI89_WATCH"
                else:
                    row["first_seen_by_pui89"] = first_seen[model_id]
                previous = found.get(model_id)
                if previous:
                    previous["matched_queries"].append(query)
                else:
                    row["matched_queries"] = [query]
                    found[model_id] = row
        except (urllib.error.URLError, TimeoutError, ValueError, json.JSONDecodeError) as exc:
            errors.append({"query": query, "error": str(exc)})

    report = {
        "schema_version": "1.0",
        "generated_at_utc": now,
        "source": "Hugging Face public Models API",
        "source_url": API,
        "queries": queries,
        "models_returned": len(found),
        "models": sorted(found.values(), key=lambda x: (x.get("last_modified") or ""), reverse=True),
        "errors": errors,
        "interpretation": {
            "new_to_pui89_watch": "First observed by this local watcher; not necessarily newly published.",
            "last_modified": "Repository metadata timestamp; not proof of model release or research novelty.",
            "review_status": "Every result requires manual model-card, paper, licence, provenance and claim-level collision review.",
            "novelty": "This report cannot declare a paper novel or non-duplicate.",
        },
    }
    stamp = now.replace(":", "").replace("-", "")
    report_path = output_dir / f"hf_model_discovery_{stamp}.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    history_path.write_text(json.dumps({"first_seen": first_seen}, indent=2) + "\n", encoding="utf-8")
    latest_path = output_dir / "latest.json"
    latest_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return {"report_path": str(report_path), "latest_path": str(latest_path),
            "models_returned": len(found), "errors": errors}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="artifacts/novelty-watch")
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--query", action="append", dest="queries",
                        help="Override default query; may be repeated.")
    args = parser.parse_args()
    if not 1 <= args.limit <= 100:
        parser.error("--limit must be between 1 and 100")
    result = run(Path(args.out), args.queries or DEFAULT_QUERIES, args.limit)
    print(json.dumps(result, indent=2))
    return 0 if result["models_returned"] or not result["errors"] else 2


if __name__ == "__main__":
    sys.exit(main())
