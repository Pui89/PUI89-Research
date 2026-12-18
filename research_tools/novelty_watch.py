#!/usr/bin/env python3
"""PUI89 broad Hugging Face model discovery and research-collision watcher.

Metadata-only: never downloads weights/datasets or executes third-party code.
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
from typing import Any, Optional

API = "https://huggingface.co/api/models"

TOPICS: dict[str, dict[str, Any]] = {
    "C01": {"product": "Coconut Harvest AI", "title": "Automatic Coconut Appearance-Group Classification under Visual Variations", "queries": ["coconut fruit classification", "fruit visual classification lighting occlusion", "fine grained agricultural image classification"]},
    "C02": {"product": "Coconut Harvest AI", "title": "Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction", "queries": ["3D object localization occlusion", "multi view 3D reconstruction object detection", "monocular depth instance localization"]},
    "S01": {"product": "PUI89 Sentinel", "title": "Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation", "queries": ["robot terrain traversability estimation", "quadruped terrain perception", "uncertainty aware terrain classification"]},
    "S02": {"product": "PUI89 Sentinel", "title": "Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies", "queries": ["robot vibration anomaly detection", "IMU time series fault diagnosis", "terrain conditioned vibration classification"]},
    "H01": {"product": "AI HOME", "title": "Privacy-Preserving Identity-Free Occupancy Estimation", "queries": ["privacy preserving occupancy estimation", "identity free human presence detection", "indoor occupancy sensor fusion"]},
    "H02": {"product": "AI HOME", "title": "Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment", "queries": ["multimodal home hazard detection sensor fault", "audio visual fire smoke detection", "sensor fault aware multimodal fusion"]},
    "N01": {"product": "AI NOMAD", "title": "Luggage Handling-Event Reconstruction from Multimodal Sensor Data", "queries": ["IMU handling event recognition luggage", "multimodal inertial contact event detection", "time series impact event reconstruction"]},
    "V01": {"product": "PUI89 AI Global SUV", "title": "Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions", "queries": ["road water hazard perception", "flood water depth estimation vehicle", "adverse weather road scene perception"]},
    "V02": {"product": "PUI89 AI Global SUV", "title": "Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention", "queries": ["asynchronous multimodal sensor fusion vehicle", "fault aware sensor fusion risk estimation", "sensor timestamp uncertainty autonomous driving perception"]},
    "M01": {"product": "AI Step-Through Scooter", "title": "Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment", "queries": ["rider view flood depth estimation", "two wheeler road hazard perception", "monocular water depth road estimation"]},
    "M02": {"product": "AI Step-Through Scooter", "title": "Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults", "queries": ["two wheeler vehicle stability estimation", "motorcycle IMU anomaly detection", "vehicle dynamics sensor fault diagnosis"]},
}

# Broad discovery categories. These are search lenses, not an exhaustive taxonomy.
MODES: dict[str, list[str]] = {
    "perception": [
        "computer vision image perception", "object detection segmentation tracking",
        "depth estimation 3d reconstruction point cloud", "vision language multimodal perception",
        "audio speech perception", "pose estimation optical flow scene understanding",
    ],
    "action": [
        "robot action policy", "vision language action VLA", "robot manipulation control",
        "navigation planning trajectory prediction", "reinforcement learning policy",
        "embodied agent tool use action model",
    ],
    "tiny": [
        "tiny model small model mobile edge efficient", "micro model embedded inference",
        "quantized low latency lightweight model", "distilled compact vision language model",
        "small language model on device",
    ],
    "robotics": [
        "robotics robot learning", "robot operating system ROS robot perception",
        "quadruped legged robot locomotion", "robot manipulation grasping",
        "sim to real robotics policy", "embodied intelligence world model",
        "autonomous mobile robot navigation",
    ],
    "multimodal": [
        "multimodal sensor fusion", "vision audio language model",
        "video understanding temporal model", "time series multimodal sensor",
    ],
    "vision3d": [
        "image segmentation object detection", "monocular depth estimation",
        "3d point cloud lidar perception", "visual localization SLAM",
        "human pose estimation action recognition",
    ],
    "edge": [
        "edge AI embedded inference", "mobile deployment on device model",
        "efficient transformer low memory", "quantization pruning distillation",
    ],
}

def fetch_models(query: Optional[str], limit: int, timeout: int = 20) -> list[dict[str, Any]]:
    params: dict[str, str] = {
        "sort": "lastModified", "direction": "-1", "limit": str(limit), "full": "false",
    }
    if query:
        params["search"] = query
    request = urllib.request.Request(
        f"{API}?{urllib.parse.urlencode(params)}",
        headers={"User-Agent": "PUI89-Novelty-Watcher/0.3"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        payload = json.loads(response.read().decode("utf-8"))
    if not isinstance(payload, list):
        raise ValueError(f"Unexpected Hugging Face API response for query: {query}")
    return payload

def parameter_count(item: dict[str, Any]) -> int | None:
    safe = item.get("safetensors") or {}
    counts = safe.get("parameters") if isinstance(safe, dict) else None
    if isinstance(counts, dict):
        values = [v for v in counts.values() if isinstance(v, (int, float))]
        return int(sum(values)) if values else None
    config = item.get("config") or {}
    value = config.get("num_parameters") if isinstance(config, dict) else None
    return int(value) if isinstance(value, (int, float)) else None

def normalize(item: dict[str, Any], query: str | None, topic_id: str | None,
              mode: str = "topics") -> dict[str, Any]:
    model_id = item.get("modelId") or item.get("id") or ""
    topic = TOPICS.get(topic_id) if topic_id else None
    tags = item.get("tags") or []
    params = parameter_count(item)
    searchable = " ".join([model_id, str(item.get("pipeline_tag") or ""),
                           str(item.get("library_name") or ""), " ".join(tags)]).lower()
    tiny_terms = ("tiny", "small", "mobile", "edge", "efficient", "quantized",
                  "gguf", "int8", "int4", "distilled", "lite", "micro")
    return {
        "topic_id": topic_id or "CROSS_TOPIC",
        "product": topic["product"] if topic else "Cross-product discovery",
        "canonical_topic": topic["title"] if topic else None,
        "discovery_mode": mode,
        "model_id": model_id,
        "url": f"https://huggingface.co/{model_id}" if model_id else None,
        "query": query, "last_modified": item.get("lastModified"),
        "created_at": item.get("createdAt"), "revision": item.get("sha"),
        "pipeline_tag": item.get("pipeline_tag"),
        "library_name": item.get("library_name"), "tags": tags,
        "downloads": item.get("downloads"), "likes": item.get("likes"),
        "parameter_count": params,
        "tiny_candidate": (params is not None and params <= 1_000_000_000)
                          or any(term in searchable for term in tiny_terms),
        "size_evidence": ("parameter_count" if params is not None else
                          "name_or_tag_keyword" if any(term in searchable for term in tiny_terms)
                          else "UNKNOWN"),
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

def run(output_dir: Path, selected_topics: list[str], limit: int,
        mode: str = "topics") -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    history_path = output_dir / "model_first_seen.json"
    first_seen = load_seen(history_path)
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()
    # One entry per model; merge topic/category/query matches to avoid duplicates.
    found: dict[str, dict[str, Any]] = {}
    errors: list[dict[str, str]] = []

    jobs: list[tuple[str | None, str | None, str]] = []
    if mode in ("all", "latest"):
        jobs.append((None, None, "latest_global"))
    if mode in ("all", "perception", "action", "tiny", "robotics", "multimodal", "vision3d", "edge"):
        categories = list(MODES) if mode == "all" else [mode]
        for category in categories:
            jobs.extend((None, q, category) for q in MODES[category])
    if mode in ("all", "topics"):
        for topic_id in selected_topics:
            jobs.extend((topic_id, q, "topic") for q in TOPICS[topic_id]["queries"])

    for topic_id, query, category in jobs:
        try:
            for raw in fetch_models(query, limit):
                row = normalize(raw, query, topic_id, category)
                model_id = row["model_id"]
                if not model_id:
                    continue
                if model_id not in first_seen:
                    first_seen[model_id] = now
                    row["first_seen_by_pui89"] = now
                    row["discovery_status"] = "NEW_TO_PUI89_WATCH"
                else:
                    row["first_seen_by_pui89"] = first_seen[model_id]
                existing = found.get(model_id)
                if existing:
                    existing["matched_queries"].append(query or "(global latest)")
                    existing["discovery_modes"].append(category)
                    if topic_id and topic_id not in existing["related_topic_ids"]:
                        existing["related_topic_ids"].append(topic_id)
                    if existing["parameter_count"] is None and row["parameter_count"] is not None:
                        existing["parameter_count"] = row["parameter_count"]
                        existing["size_evidence"] = row["size_evidence"]
                    existing["tiny_candidate"] = existing["tiny_candidate"] or row["tiny_candidate"]
                else:
                    row["matched_queries"] = [query or "(global latest)"]
                    row["discovery_modes"] = [category]
                    row["related_topic_ids"] = [topic_id] if topic_id else []
                    found[model_id] = row
        except (urllib.error.URLError, TimeoutError, ValueError, json.JSONDecodeError) as exc:
            errors.append({"mode": category, "topic_id": topic_id or "", "query": query or "(global latest)", "error": str(exc)})

    models = sorted(found.values(), key=lambda x: (x.get("last_modified") or ""), reverse=True)
    by_topic = {topic_id: [m for m in models if topic_id in m["related_topic_ids"]]
                for topic_id in selected_topics}
    tiny_models = [m for m in models if m["tiny_candidate"]]
    report = {
        "schema_version": "3.0", "generated_at_utc": now,
        "source": "Hugging Face public Models API", "source_url": API,
        "canonical_registry": "PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md",
        "mode": mode, "topic_ids": selected_topics,
        "models_returned": len(models), "tiny_candidates": len(tiny_models),
        "models": models, "by_topic": by_topic,
        "by_discovery_mode": {name: [m for m in models if name in m["discovery_modes"]]
                              for name in ["latest_global", *MODES.keys(), "topic"]},
        "tiny_candidates_list": tiny_models, "errors": errors,
        "review_queue": [{
            "topic_ids": ";".join(m["related_topic_ids"]), "model_id": m["model_id"],
            "revision": m["revision"], "discovery_modes": ";".join(m["discovery_modes"]),
            "last_modified": m["last_modified"], "pipeline_tag": m["pipeline_tag"],
            "parameter_count": m["parameter_count"], "collision_status": "NOT_ASSESSED",
            "rights_status": "NOT_ASSESSED",
            "required_review": [
                "Open model card and pin exact revision",
                "Find and appraise associated paper or technical report",
                "Compare task, method, assumptions, ground truth, data and evaluation",
                "Check code and weights licences separately and verify commercial/reuse rights",
                "Check provenance and PUI89 technology-origin/control restrictions",
                "Record claim-level collision evidence and reviewer decision",
            ],
        } for m in models],
        "interpretation": {
            "new_to_pui89_watch": "First observed by this local watcher; not necessarily newly released.",
            "last_modified": "Repository metadata timestamp; may reflect a card or metadata edit.",
            "tiny_candidate": "Heuristic candidate only; verify actual parameter count, memory, latency and licence.",
            "coverage": "Search-based discovery is not exhaustive; global latest mode is limited to the requested API result count.",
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
    queue_path = output_dir / "claim_collision_review_queue.csv"
    with queue_path.open("w", newline="", encoding="utf-8") as handle:
        fields = ["topic_ids", "model_id", "revision", "model_url", "discovery_modes",
                  "last_modified", "pipeline_tag", "parameter_count", "collision_status",
                  "overlap_claim", "source_paper_or_patent", "evidence_location",
                  "method_overlap", "ground_truth_overlap", "evaluation_overlap",
                  "rights_status", "provenance_status", "reviewer_decision", "notes"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for m in models:
            writer.writerow({
                "topic_ids": ";".join(m["related_topic_ids"]), "model_id": m["model_id"],
                "revision": m["revision"] or "", "model_url": m["url"] or "",
                "discovery_modes": ";".join(m["discovery_modes"]),
                "last_modified": m["last_modified"] or "", "pipeline_tag": m["pipeline_tag"] or "",
                "parameter_count": m["parameter_count"] or "",
                "collision_status": "NOT_ASSESSED", "rights_status": "NOT_ASSESSED",
                "provenance_status": "NOT_ASSESSED",
            })
    return {"report_path": str(report_path), "latest_path": str(latest_path),
            "review_queue_path": str(queue_path), "mode": mode,
            "topics_scanned": selected_topics, "models_returned": len(models),
            "tiny_candidates": len(tiny_models), "jobs_attempted": len(jobs), "errors": errors}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="artifacts/novelty-watch")
    parser.add_argument("--limit", type=int, default=20,
                        help="Maximum results per query (1-1000).")
    parser.add_argument("--mode", choices=["all", "latest", "topics", "perception",
                        "action", "tiny", "robotics", "multimodal", "vision3d", "edge"],
                        default="all", help="Discovery lens; all combines global latest, broad categories and all PUI89 topics.")
    parser.add_argument("--topic", action="append", choices=sorted(TOPICS),
                        help="Limit topic mode to selected topic IDs.")
    parser.add_argument("--all-topics", action="store_true",
                        help="Explicitly scan all 11 canonical topics (topic mode).")
    args = parser.parse_args()
    if not 1 <= args.limit <= 1000:
        parser.error("--limit must be between 1 and 1000")
    if args.topic and args.all_topics:
        parser.error("Use --topic or --all-topics, not both.")
    selected = args.topic or list(TOPICS)
    if args.mode not in ("topics", "all") and (args.topic or args.all_topics):
        parser.error("--topic/--all-topics can only be used with --mode topics or --mode all.")
    result = run(Path(args.out), selected, args.limit, args.mode)
    print(json.dumps(result, indent=2))
    return 0 if result["models_returned"] or not result["errors"] else 2

if __name__ == "__main__":
    sys.exit(main())
