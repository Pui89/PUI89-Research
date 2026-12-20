#!/usr/bin/env python3
"""Process-parallel generator for PUI89's 12 deterministic synthetic topic datasets."""
from __future__ import annotations
import argparse, json, os, sys, tempfile
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))\nsys.path.insert(0, str(ROOT / "src"))
from pui89_core.topic_generators import TOPIC_PRODUCTS
from research_tools.generate_audit_12topic_dataset import build_topic_artifacts

def _worker(task):
    topic, count, seed = task
    payload, artifact = build_topic_artifacts(topic, count, seed)
    return topic, payload, artifact

def generate(out, count, seed, workers):
    if count < 120:
        raise ValueError("count must be >=120")
    out = Path(out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    if any(out.iterdir()):
        raise FileExistsError(f"output directory is not empty: {out}")
    tasks = [(topic, count, seed + i * 100003) for i, topic in enumerate(TOPIC_PRODUCTS)]
    completed = {}
    with ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool:
        futures = {pool.submit(_worker, task): task[0] for task in tasks}
        for future in as_completed(futures):
            completed[futures[future]] = future.result()
    topics, total = {}, 0
    for topic in TOPIC_PRODUCTS:
        _, payload, meta = completed[topic]
        fd, tmp = tempfile.mkstemp(prefix=f".{topic}.", suffix=".tmp", dir=out)
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(tmp, out / f"{topic}.jsonl")
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
        meta["path"] = f"{topic}.jsonl"
        meta["bytes"] = len(payload)
        topics[topic] = meta
        total += meta["record_count"]
    manifest = {
        "manifest_version": 1, "pipeline_version": "1.0.0-parallel",
        "generator_version": next(iter(topics.values())).get("generator_version"),
        "seed": seed, "records_per_topic": count, "total_records": total,
        "topic_count": len(topics), "topics": topics,
        "label_policy": {"human_annotation": False, "manual_label_correction": False,
                         "ai_pseudo_labels": False, "unsupported_ground_truth": "UNKNOWN"},
        "evidence_boundary": "Structured synthetic only; not physical sensor or real-world validation.",
        "training_authorized": False, "physical_validation": "NOT_PERFORMED",
        "model_training": "NOT_PERFORMED", "parallel_workers": min(workers, len(tasks))}
    tmp = out / ".manifest.json.tmp"
    tmp.write_text(json.dumps(manifest, sort_keys=True, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, out / "manifest.json")
    return manifest

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--count", type=int, default=1200)
    p.add_argument("--seed", type=int, default=8901)
    p.add_argument("--workers", type=int, default=min(12, os.cpu_count() or 1))
    p.add_argument("--output-dir", type=Path, required=True)
    a = p.parse_args()
    if a.workers < 1:
        p.error("--workers must be >=1")
    try:
        m = generate(a.output_dir, a.count, a.seed, a.workers)
    except (OSError, ValueError, KeyError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps({"status": "GENERATED", "topic_count": m["topic_count"],
        "total_records": m["total_records"], "workers": m["parallel_workers"]}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
