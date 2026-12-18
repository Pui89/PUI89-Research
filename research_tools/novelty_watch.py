#!/usr/bin/env python3
"""Topic-mapped Hugging Face model discovery for PUI89's canonical 11 topics.

Metadata-only: never downloads weights/datasets or executes third-party code.
Manual on-demand by default; no scheduler or GitHub Actions is installed.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

API = "https://huggingface.co/api/models"

# IDs and titles mirror the canonical 11-topic registry dated 2026-12-17.
TOPICS: dict[str, dict[str, Any]] = {
    "C01": {"product": "Coconut Harvest AI",
        "title": "Automatic Coconut Appearance-Group Classification under Visual Variations",
        "queries": ["coconut fruit classification", "fruit visual classification lighting occlusion", "fine grained agricultural image classification"]},
    "C02": {"product": "Coconut Harvest AI",
        "title": "Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction",
        "queries": ["3D object localization occlusion", "multi view 3D reconstruction object detection", "monocular depth instance localization"]},
    "S01": {"product": "PUI89 Sentinel",
        "title": "Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation",
        "queries": ["robot terrain traversability estimation", "quadruped terrain perception", "uncertainty aware terrain classification"]},
    "S02": {"product": "PUI89 Sentinel",
        "title": "Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies",
        "queries": ["robot vibration anomaly detection", "IMU time series fault diagnosis", "terrain conditioned vibration classification"]},
    "H01": {"product": "AI HOME",
        "title": "Privacy-Preserving Identity-Free Occupancy Estimation",
        "queries": ["privacy preserving occupancy estimation", "identity free human presence detection", "indoor occupancy sensor fusion"]},
    "H02": {"product": "AI HOME",
        "title": "Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment",
        "queries": ["multimodal home hazard detection sensor fault", "audio visual fire smoke detection", "sensor fault aware multimodal fusion"]},
    "N01": {"product": "AI NOMAD",
        "title": "Luggage Handling-Event Reconstruction from Multimodal Sensor Data",
        "queries": ["IMU handling event recognition luggage", "multimodal inertial contact event detection", "time series impact event reconstruction"]},
    "V01": {"product": "PUI89 AI Global SUV",
        "title": "Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions",
        "queries": ["road water hazard perception", "flood water depth estimation vehicle", "adverse weather road scene perception"]},
    "V02": {"product": "PUI89 AI Global SUV",
        "title": "Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention",
        "queries": ["asynchronous multimodal sensor fusion vehicle", "fault aware sensor fusion risk estimation", "sensor timestamp uncertainty autonomous driving perception"]},
    "M01": {"product": "AI Step-Through Scooter",
        "title": "Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment",
        "queries": ["rider view flood depth estimation", "two wheeler road hazard perception", "monocular water depth road estimation"]},
    "M02": {"product": "AI Step-Through Scooter",
        "title": "Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults",
        "queries": ["two wheeler vehicle stability estimation", "motorcycle IMU anomaly detection", "vehicle dynamics sensor fault diagnosis"]},
}


def fetch_models(query: str, limit: int, timeout: int = 20) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode({
        "search": query, "sort": "lastModified", "direction": "-1",
        "limit": str(limit), "full": "false",
    })
    request = urllib.request.Request(
        f"{API}?{params}", headers={"User-Agent": "PUI89-Novelty-Watcher/0.2"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        payload = json.loads(response.read().decode("utf-8"))
    if not isinstance(payload, list):
        raise ValueError(f"Unexpected Hugging Face API response for query: {query}")
    return payload


def normalize(item: dict[str, Any], query: str, topic_id: str) -> dict[str, Any]:
    model_id = item.get("modelId") or item.get("id") or ""
    topic = TOPICS[topic_id]
    return {
        "topic_id": topic_id, "product": topic["product"],
        "canonical_topic": topic["title"],
        "model_id": model_id,
        "url": f"https://huggingface.co/{model_id}" if model_id else None,
        "query": query, "last_modified": item.get("lastModified"),
        "created_at": item.get("createdAt"), "revision": item.get("sha"),
        "pipeline_tag": item.get("pipeline_tag"),
        "library_name": item.get("library_name"), "tags": item.get("tags") or [],
        "downloads": item.get("downloads"), "likes": item.get("likes"),
        "discovery_status": "DISCOVERED", "collision_status": "NOT_ASSESSED",
        "rights_status": "NOT_ASSESSED", "review_status": "REVIEW_REQUIRED",
    }


def load_seen(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data.get("first_seen", {})
    except (OSError, json.JSONDecodeError, AttributeError):
        return {}


def run(output_dir: Path, selected_topics: list[str], limit: int) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    history_path = output_dir / "model_first_seen.json"
    first_seen = load_seen(history_path)
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()
    found: dict[tuple[str, str], dict[str, Any]] = {}
    errors: list[dict[str, str]] = []

    for topic_id in selected_topics:
        for query in TOPICS[topic_id]["queries"]:
            try:
                for raw in fetch_models(query, limit):
                    row = normalize(raw, query, topic_id)
                    model_id = row["model_id"]
                    if not model_id:
                        continue
                    if model_id not in first_seen:
                        first_seen[model_id] = now
                        row["first_seen_by_pui89"] = now
                        row["discovery_status"] = "NEW_TO_PUI89_WATCH"
                    else:
                        row["first_seen_by_pui89"] = first_seen[model_id]
                    key = (topic_id, model_id)
                    previous = found.get(key)
                    if previous:
                        if query not in previous["matched_queries"]:
                            previous["matched_queries"].append(query)
                    else:
                        row["matched_queries"] = [query]
                        found[key] = row
            except (urllib.error.URLError, TimeoutError, ValueError, json.JSONDecodeError) as exc:
                errors.append({"topic_id": topic_id, "query": query, "error": str(exc)})

    models = sorted(found.values(), key=lambda x: (x.get("last_modified") or ""), reverse=True)
    by_topic = {
        topic_id: [m for m in models if m["topic_id"] == topic_id]
        for topic_id in selected_topics
    }
    report = {
        "schema_version": "2.0", "generated_at_utc": now,
        "source": "Hugging Face public Models API", "source_url": API,
        "canonical_registry": "PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md",
        "topic_ids": selected_topics, "models_returned": len(models),
        "models": models, "by_topic": by_topic, "errors": errors,
        "review_queue": [{
            "topic_id": m["topic_id"], "model_id": m["model_id"],
            "revision": m["revision"], "collision_status": "NOT_ASSESSED",
            "rights_status": "NOT_ASSESSED",
            "required_review": [
                "Open model card and pin exact revision",
                "Find and appraise associated paper or technical report",
                "Compare task, method, assumptions, automatic GT, data and evaluation",
                "Check code and weights licences separately and verify commercial/reuse rights",
                "Check provenance and PUI89 technology-origin/control restrictions",
                "Record claim-level collision evidence and reviewer decision",
            ],
        } for m in models],
        "interpretation": {
            "new_to_pui89_watch": "First observed by this local watcher; not necessarily newly released.",
            "last_modified": "Repository metadata timestamp; may reflect a card or metadata edit.",
            "collision_status": "NOT_ASSESSED until source-backed claim-level review is completed.",
            "novelty": "No result from this feed can declare a research paper novel or non-duplicate.",
        },
    }
    stamp = now.replace(":", "").replace("-", "")
    report_path = output_dir / f"hf_model_discovery_{stamp}.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    history_path.write_text(json.dumps({"first_seen": first_seen}, indent=2) + "\n", encoding="utf-8")
    latest_path = output_dir / "latest.json"
    latest_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Human-editable claim collision queue; no automatic novelty verdicts.
    queue_path = output_dir / "claim_collision_review_queue.csv"
    with queue_path.open("w", newline="", encoding="utf-8") as handle:
        fields = ["topic_id", "model_id", "revision", "model_url", "collision_status",
                  "overlap_claim", "source_paper_or_patent", "evidence_location",
                  "method_overlap", "ground_truth_overlap", "evaluation_overlap",
                  "rights_status", "provenance_status", "reviewer_decision", "notes"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for m in models:
            writer.writerow({
                "topic_id": m["topic_id"], "model_id": m["model_id"],
                "revision": m["revision"] or "", "model_url": m["url"] or "",
                "collision_status": "NOT_ASSESSED", "rights_status": "NOT_ASSESSED",
                "provenance_status": "NOT_ASSESSED",
            })
    return {"report_path": str(report_path), "latest_path": str(latest_path),
            "review_queue_path": str(queue_path), "topics_scanned": selected_topics,
            "models_returned": len(models), "errors": errors}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="artifacts/novelty-watch")
    parser.add_argument("--limit", type=int, default=10,
                        help="Maximum results per topic query (1-100).")
    parser.add_argument("--topic", action="append", choices=sorted(TOPICS),
                        help="Scan one or more topic IDs; repeat as needed.")
    parser.add_argument("--all-topics", action="store_true",
                        help="Explicitly scan all 11 canonical topics.")
    args = parser.parse_args()
    if not 1 <= args.limit <= 100:
        parser.error("--limit must be between 1 and 100")
    if args.topic and args.all_topics:
        parser.error("Use --topic or --all-topics, not both.")
    selected = args.topic or (list(TOPICS) if args.all_topics else list(TOPICS))
    result = run(Path(args.out), selected, args.limit)
    print(json.dumps(result, indent=2))
    return 0 if result["models_returned"] or not result["errors"] else 2


if __name__ == "__main__":
    sys.exit(main())
