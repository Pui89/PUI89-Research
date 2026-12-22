#!/usr/bin/env python3
"""Build a deterministic, offline model-benchmark plan from the PUI89 register.

This tool never downloads models, contacts Hugging Face, or starts training.
It emits one row per topic/model candidate so local CPU/available-free-compute
benchmarks can be planned after the founder approves each exact checkpoint.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

EXPECTED_TOPICS = {"C01", "C02", "S01", "S02", "H01", "H02",
                   "N01", "N02", "V01", "V02", "M01", "M02"}


def load_register(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    ids = [topic.get("id") for topic in data.get("topics", [])]
    if len(ids) != 12 or set(ids) != EXPECTED_TOPICS:
        raise ValueError(f"Expected exactly the canonical 12 topics; got {ids!r}")
    if data.get("policy", {}).get("downloads_authorized") is not False:
        raise ValueError("This planning tool requires downloads_authorized=false.")
    if data.get("policy", {}).get("training_authorized") is not False:
        raise ValueError("This planning tool requires training_authorized=false.")
    return data


def build_rows(data: dict) -> list[dict]:
    candidates = {item["id"]: item for item in data.get("candidates", [])}
    rows = []
    for topic in data["topics"]:
        for model_id, role in topic["models"]:
            record = candidates.get(model_id, {})
            rows.append({
                "topic_id": topic["id"],
                "topic_title": topic["title"],
                "model_id": model_id,
                "role": role,
                "candidate_recorded": bool(record),
                "origin_status": record.get("origin_status", "not_applicable_or_not_recorded"),
                "license_status": record.get("license_status", "not_applicable_or_not_recorded"),
                "checkpoint_revision": record.get("checkpoint_revision") or "",
                "sha256": record.get("sha256") or "",
                "download_approved": bool(record.get("download_approved", False)),
                "training_approved": bool(record.get("training_approved", False)),
                "execution_status": "PLAN_ONLY_NOT_RUN",
            })
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--register", default="config/pui89_non_china_model_register.v1.json")
    parser.add_argument("--out", default="reports/model_benchmark_plan.csv")
    args = parser.parse_args()
    data = load_register(Path(args.register))
    rows = build_rows(data)
    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"PLAN_ONLY: wrote {len(rows)} topic/model rows to {output}")
    print("No downloads, network calls, model loading, or training were performed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
