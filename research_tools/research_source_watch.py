#!/usr/bin/env python3
"""Discover papers and datasets relevant to PUI89 topics; metadata only.

No files, datasets, model weights, or third-party code are downloaded.
Search results are leads for human review, not novelty or rights decisions.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import time
from concurrent.futures import ThreadPoolExecutor
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

OPENALEX = "https://api.openalex.org/works"
HF_DATASETS = "https://huggingface.co/api/datasets"
USER_AGENT = "PUI89-Research-Source-Watcher/0.1 (metadata-only)"

TOPICS: dict[str, dict[str, Any]] = {
    "C01": {"title": "Automatic Coconut Appearance-Group Classification under Visual Variations", "queries": ["coconut fruit image classification", "fruit appearance classification illumination occlusion"]},
    "C02": {"title": "Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction", "queries": ["occlusion aware 3D object localization", "multi view 3D reconstruction fruit"]},
    "S01": {"title": "Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation", "queries": ["quadruped robot terrain traversability", "uncertainty aware terrain perception robotics"]},
    "S02": {"title": "Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies", "queries": ["robot vibration anomaly detection terrain", "IMU vibration fault diagnosis robot"]},
    "H01": {"title": "Privacy-Preserving Identity-Free Occupancy Estimation", "queries": ["privacy preserving indoor occupancy estimation", "identity free occupancy sensor fusion"]},
    "H02": {"title": "Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment", "queries": ["smart home hazard detection sensor fault", "multimodal hazard detection sensor degradation"]},
    "N01": {"title": "Luggage Handling-Event Reconstruction from Multimodal Sensor Data", "queries": ["luggage handling event recognition IMU", "multimodal inertial contact event reconstruction"]},
    "V01": {"title": "Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions", "queries": ["vehicle road water hazard perception", "flood water depth estimation road scene"]},
    "V02": {"title": "Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention", "queries": ["asynchronous multimodal sensor fusion vehicle", "fault aware vehicle risk estimation"]},
    "M01": {"title": "Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment", "queries": ["rider view flood depth estimation", "two wheeler flood road hazard perception"]},
    "M02": {"title": "Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults", "queries": ["motorcycle stability anomaly detection IMU", "two wheeler dynamics sensor fault diagnosis"]},
}


def get_json(url: str, timeout: int = 25, retries: int = 3) -> Any:
    for attempt in range(retries + 1):
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            retryable = exc.code == 429 or 500 <= exc.code <= 599
            if not retryable or attempt >= retries:
                raise
            retry_after = exc.headers.get("Retry-After", "")
            try:
                delay = min(8.0, max(0.5, float(retry_after)))
            except (TypeError, ValueError):
                delay = min(8.0, 0.5 * (2 ** attempt))
            time.sleep(delay)
        except (urllib.error.URLError, TimeoutError):
            if attempt >= retries:
                raise
            time.sleep(min(8.0, 0.5 * (2 ** attempt)))
    raise RuntimeError("Request retry loop ended unexpectedly")


def search_openalex(query: str, limit: int) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode({"search": query, "per-page": limit, "sort": "publication_date:desc"})
    payload = get_json(f"{OPENALEX}?{params}")
    results = payload.get("results", []) if isinstance(payload, dict) else []
    rows = []
    for item in results:
        if not isinstance(item, dict):
            continue
        rows.append({
            "source": "OpenAlex", "record_id": item.get("id"),
            "title": item.get("title"), "date": item.get("publication_date"),
            "doi": item.get("doi"), "url": item.get("doi") or item.get("id"),
            "venue": (item.get("primary_location") or {}).get("source", {}).get("display_name")
                     if isinstance(item.get("primary_location"), dict) else None,
            "license": None, "license_status": "NOT_ASSESSED",
            "topic_match_query": query,
        })
    return rows



def search_crossref(query: str, limit: int) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode({"query.bibliographic": query, "rows": limit,
                                     "sort": "published", "order": "desc"})
    payload = get_json(f"https://api.crossref.org/works?{params}")
    items = (payload.get("message") or {}).get("items", []) if isinstance(payload, dict) else []
    rows = []
    for item in items:
        if not isinstance(item, dict):
            continue
        titles = item.get("title") or []
        doi = item.get("DOI")
        rows.append({
            "source": "Crossref", "record_id": doi or item.get("URL"),
            "title": titles[0] if titles else None,
            "date": "-".join(str(x) for x in (((item.get("published") or {}).get("date-parts") or [[]])[0] or [])),
            "doi": f"https://doi.org/{doi}" if doi else None,
            "url": f"https://doi.org/{doi}" if doi else item.get("URL"),
            "venue": (item.get("container-title") or [None])[0],
            "license": None, "license_status": "NOT_ASSESSED",
            "topic_match_query": query,
        })
    return rows


def search_datacite(query: str, limit: int) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode({"query": query, "page[size]": limit, "sort": "-published"})
    payload = get_json(f"https://api.datacite.org/dois?{params}")
    items = payload.get("data", []) if isinstance(payload, dict) else []
    rows = []
    for item in items:
        if not isinstance(item, dict):
            continue
        attrs = item.get("attributes") or {}
        doi = attrs.get("doi")
        types = attrs.get("types") or {}
        rows.append({
            "source": "DataCite", "record_id": doi or item.get("id"),
            "title": (attrs.get("titles") or [{}])[0].get("title"),
            "date": attrs.get("publicationYear") or attrs.get("created"),
            "doi": f"https://doi.org/{doi}" if doi else None,
            "url": f"https://doi.org/{doi}" if doi else None,
            "venue": types.get("resourceTypeGeneral") or types.get("resourceType"),
            "license": (attrs.get("rightsList") or [{}])[0].get("rights"),
            "license_status": "NOT_ASSESSED",
            "topic_match_query": query,
        })
    return rows


def search_zenodo(query: str, limit: int) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode({"q": query, "size": limit, "sort": "mostrecent"})
    payload = get_json(f"https://zenodo.org/api/records/?{params}")
    hits = (payload.get("hits") or {}).get("hits", []) if isinstance(payload, dict) else []
    rows = []
    for item in hits:
        if not isinstance(item, dict):
            continue
        metadata = item.get("metadata") or {}
        doi = metadata.get("doi") or item.get("doi")
        rows.append({
            "source": "Zenodo", "record_id": str(item.get("id") or doi or ""),
            "title": metadata.get("title"), "date": metadata.get("publication_date") or item.get("created"),
            "doi": f"https://doi.org/{doi}" if doi else None,
            "url": (item.get("links") or {}).get("html") or item.get("doi_url"),
            "venue": metadata.get("resource_type", {}).get("title"),
            "license": (metadata.get("license") or {}).get("id"),
            "license_status": "NOT_ASSESSED",
            "topic_match_query": query,
        })
    return rows


def search_hf_datasets(query: str, limit: int) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode({"search": query, "sort": "lastModified", "direction": "-1", "limit": limit})
    payload = get_json(f"{HF_DATASETS}?{params}")
    if not isinstance(payload, list):
        raise ValueError("Unexpected Hugging Face datasets API response")
    rows = []
    for item in payload:
        if not isinstance(item, dict):
            continue
        dataset_id = item.get("id") or item.get("author", "") + "/" + item.get("name", "")
        rows.append({
            "source": "Hugging Face Datasets", "record_id": dataset_id,
            "title": dataset_id, "date": item.get("lastModified"),
            "doi": None, "url": f"https://huggingface.co/datasets/{dataset_id}" if dataset_id else None,
            "venue": None, "license": None, "license_status": "NOT_ASSESSED",
            "topic_match_query": query,
        })
    return rows


def run(output_dir: Path, limit: int = 10, source: str = "all",
        selected_topics: list[str] | None = None, workers: int = 5) -> dict[str, Any]:
    if not 1 <= limit <= 100:
        raise ValueError("limit must be between 1 and 100")
    if not 1 <= workers <= 8:
        raise ValueError("workers must be between 1 and 8")
    if source not in ("all", "papers", "datasets"):
        raise ValueError("source must be all, papers, or datasets")
    topics = selected_topics or list(TOPICS)
    unknown = sorted(set(topics) - set(TOPICS))
    if unknown:
        raise ValueError(f"unknown topic IDs: {', '.join(unknown)}")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Each task is one topic-query-catalog request. map() preserves input order,
    # so merging and output remain deterministic despite concurrent requests.
    source_jobs = [
        ("papers", "OpenAlex", search_openalex),
        ("papers", "Crossref", search_crossref),
        ("datasets", "Hugging Face Datasets", search_hf_datasets),
        ("datasets", "DataCite", search_datacite),
        ("datasets", "Zenodo", search_zenodo),
    ]
    tasks = [
        (topic_id, query, kind, catalog, fn)
        for topic_id in topics
        for query in TOPICS[topic_id]["queries"]
        for kind, catalog, fn in source_jobs
        if source == "all" or source == kind
    ]

    endpoint_by_catalog = {
        "OpenAlex": OPENALEX,
        "Crossref": "https://api.crossref.org/works",
        "Hugging Face Datasets": HF_DATASETS,
        "DataCite": "https://api.datacite.org/dois",
        "Zenodo": "https://zenodo.org/api/records/",
    }

    def fetch(task: tuple[str, str, str, str, Any]) -> tuple[str, str, str, list[dict[str, Any]] | None, str | None, dict[str, Any]]:
        topic_id, query, kind, catalog, fn = task
        started = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()
        try:
            rows = fn(query, limit)
            log = {
                "topic_id": topic_id, "catalog": catalog, "query": query,
                "endpoint": endpoint_by_catalog[catalog], "requested_limit": limit,
                "search_started_at_utc": started, "status": "SUCCESS",
                "result_count": len(rows), "error": None,
                "filters_and_sort": {
                    "OpenAlex": "sort=publication_date:desc",
                    "Crossref": "sort=published;order=desc",
                    "Hugging Face Datasets": "sort=lastModified;direction=-1",
                    "DataCite": "sort=-published",
                    "Zenodo": "sort=mostrecent",
                }[catalog],
            }
            return topic_id, query, catalog, rows, None, log
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            log = {
                "topic_id": topic_id, "catalog": catalog, "query": query,
                "endpoint": endpoint_by_catalog[catalog], "requested_limit": limit,
                "search_started_at_utc": started, "status": "ERROR",
                "result_count": 0, "error": error, "filters_and_sort": None,
            }
            return topic_id, query, catalog, None, error, log

    found: dict[tuple[str, str], dict[str, Any]] = {}
    errors: list[dict[str, str]] = []
    search_log: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=workers, thread_name_prefix="pui89-source") as pool:
        for topic_id, query, catalog, rows, error, log_entry in pool.map(fetch, tasks):
            search_log.append(log_entry)
            if error is not None:
                errors.append({"topic_id": topic_id, "source": catalog,
                               "query": query, "error": error})
                continue
            for row in rows or []:
                key = (row["source"], row["record_id"] or row["title"] or "")
                if key not in found:
                    row.update({
                        "related_topic_ids": [topic_id],
                        "topic_titles": [TOPICS[topic_id]["title"]],
                        "discovery_status": "DISCOVERED",
                        "review_status": "REVIEW_REQUIRED",
                        "collision_status": "NOT_ASSESSED",
                        "rights_status": "NOT_ASSESSED",
                        "provenance_status": "NOT_ASSESSED",
                    })
                    found[key] = row
                elif topic_id not in found[key]["related_topic_ids"]:
                    found[key]["related_topic_ids"].append(topic_id)
                    found[key]["topic_titles"].append(TOPICS[topic_id]["title"])

    records = sorted(found.values(), key=lambda r: (r.get("date") or ""), reverse=True)
    generated = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()
    report = {
        "schema_version": "1.2", "generated_at_utc": generated,
        "source_catalog": ["OpenAlex", "Crossref", "Hugging Face Datasets", "DataCite", "Zenodo"],
        "source_mode": source, "topic_ids": topics,
        "workers": workers, "requests_attempted": len(tasks),
        "records_returned": len(records), "records": records, "errors": errors,
        "search_log": search_log, "successful_searches": sum(1 for x in search_log if x["status"] == "SUCCESS"),
        "interpretation": {
            "scope": "Search-based metadata discovery across five public catalogs; not exhaustive. Aggregators may index overlapping records.",
            "rights": "A missing or displayed licence is not legal approval. Verify dataset files, terms, commercial use, AI-training rights, privacy and provenance independently.",
            "novelty": "Search results are prior-art leads only. No automatic novelty or non-duplication decision.",
            "downloads": "No dataset files, model weights, papers or third-party code are downloaded.",
            "concurrency": "Bounded concurrent metadata requests; retry and Retry-After handling are applied per request.",
        },
    }
    stamp = generated.replace(":", "").replace("-", "")
    (output_dir / f"research_source_discovery_{stamp}.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (output_dir / "latest.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\\n", encoding="utf-8")
    csv_path = output_dir / "research_source_review_queue.csv"
    fields = ["related_topic_ids", "source", "record_id", "title", "date", "doi", "url",
              "venue", "license", "license_status", "collision_status", "rights_status",
              "provenance_status", "review_status", "topic_match_query"]
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in records:
            writer.writerow({**row, "related_topic_ids": ";".join(row["related_topic_ids"])})
    return {"records_returned": len(records), "requests_attempted": len(tasks),
            "jobs_attempted": len(tasks), "successful_searches": sum(1 for x in search_log if x["status"] == "SUCCESS"),
            "errors": len(errors), "workers": workers,
            "latest_path": str(output_dir / "latest.json"),
            "review_queue_path": str(csv_path), "source_mode": source}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="artifacts/research-source-watch")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--source", choices=["all", "papers", "datasets"], default="all",
                        help="Search OpenAlex + Crossref for papers; Hugging Face Datasets + DataCite + Zenodo for dataset records.")
    parser.add_argument("--topic", action="append", choices=sorted(TOPICS))
    parser.add_argument("--workers", type=int, default=5, help="Concurrent requests (1-8; default: 5).")
    args = parser.parse_args()
    result = run(Path(args.out), args.limit, args.source, args.topic, args.workers)
    print(json.dumps(result, indent=2))
    return 0 if not result["errors"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
