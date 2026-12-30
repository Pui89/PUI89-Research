#!/usr/bin/env python3
"""Run the canonical PUI89 all-topic CPU runner across five fixed seeds.

This orchestration preserves each seed's raw outputs and refuses to summarize a
seed whose runner exits non-zero, whose topic count is incomplete, or whose
JSONL hash does not match its manifest. It uses only the Python standard library.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import statistics
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

CANONICAL_SEEDS = (8901, 18901, 28901, 38901, 48901)
EXPECTED_TOPICS = ("C01", "C02", "S01", "S02", "H01", "H02", "N01", "N02", "V01", "V02", "M01", "M02")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_seed_output(out_dir: Path, seed: int, count: int) -> dict:
    summary_path = out_dir / "portfolio_summary.json"
    if not summary_path.is_file():
        raise RuntimeError(f"seed {seed}: portfolio_summary.json missing")
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    if summary.get("seed") != seed or summary.get("requested_records_per_topic") != count:
        raise RuntimeError(f"seed {seed}: summary metadata mismatch")
    results = summary.get("results", {})
    if tuple(sorted(results)) != tuple(sorted(EXPECTED_TOPICS)):
        raise RuntimeError(f"seed {seed}: expected exactly 12 topic results")
    topic_audits = {}
    for topic in EXPECTED_TOPICS:
        item = results[topic]
        if item.get("generated") != count:
            raise RuntimeError(f"seed {seed} {topic}: generated record count mismatch")
        if item.get("structural_validation", {}).get("status") != "PASS":
            raise RuntimeError(f"seed {seed} {topic}: structural validation did not PASS")
        if item.get("semantic_validation", {}).get("status") != "PASS":
            raise RuntimeError(f"seed {seed} {topic}: semantic validation did not PASS")
        data_path = out_dir / f"{topic}.jsonl"
        manifest_path = out_dir / f"{topic}.manifest.json"
        if not data_path.is_file() or not manifest_path.is_file():
            raise RuntimeError(f"seed {seed} {topic}: dataset or manifest missing")
        actual = sha256_file(data_path)
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        with data_path.open("rb") as stream:
            actual_records = sum(1 for line in stream if line.strip())
        if actual_records != count:
            raise RuntimeError(f"seed {seed} {topic}: JSONL record count mismatch")
        if actual != manifest.get("sha256_jsonl") or actual != item.get("dataset_sha256"):
            raise RuntimeError(f"seed {seed} {topic}: SHA-256 mismatch")
        topic_audits[topic] = {
            "records": item.get("generated"),
            "known": item.get("known"),
            "unknown": item.get("unknown"),
            "sha256": actual,
            "training_status": item.get("training", {}).get("status"),
            "holdout_gate": item.get("holdout_gate", {}).get("status", "NOT_RUN"),
        }
    return {"seed": seed, "status": "PASS", "topics": topic_audits}


def summarize_metrics(seed_summaries: list[dict]) -> dict:
    aggregate = {}
    for topic in EXPECTED_TOPICS:
        values = {"accuracy": [], "macro_f1": []}
        for run in seed_summaries:
            test = run["summary"]["results"][topic].get("holdout", {}).get("test", {})
            for metric in values:
                value = test.get(metric)
                if isinstance(value, (int, float)) and math.isfinite(value):
                    values[metric].append(float(value))
        aggregate[topic] = {}
        for metric, observed in values.items():
            aggregate[topic][metric] = {
                "n_seeds_scored": len(observed),
                "mean": statistics.mean(observed) if observed else None,
                "sample_sd": statistics.stdev(observed) if len(observed) > 1 else (0.0 if observed else None),
                "seed_values": observed,
            }
    return aggregate


def maximum_worker_budget(cpu_count: int | None = None) -> int:
    """Cap nested process/thread fan-out to protect memory-constrained hosts."""
    detected = cpu_count if cpu_count is not None else (os.cpu_count() or 1)
    return max(1, min(8, detected))


def default_worker_budget(cpu_count: int | None = None) -> tuple[int, int]:
    """Return (parallel seeds, topic workers per seed) within the safe CPU budget."""
    budget = maximum_worker_budget(cpu_count)
    seed_workers = min(len(CANONICAL_SEEDS), max(1, budget // 2))
    topic_workers = max(1, min(4, budget // seed_workers))
    return seed_workers, topic_workers


def run_seed(seed: int, args: argparse.Namespace) -> dict:
    seed_dir = args.out / f"seed-{seed}"
    command = [
        sys.executable, str(args.runner), "--count", str(args.count),
        "--seed", str(seed), "--workers", str(args.topic_workers),
        "--out", str(seed_dir),
    ]
    completed = subprocess.run(
        command, text=True, capture_output=True, check=False,
        cwd=Path(__file__).resolve().parents[1],
    )
    (args.out / f"seed-{seed}.stdout.log").write_text(completed.stdout, encoding="utf-8")
    (args.out / f"seed-{seed}.stderr.log").write_text(completed.stderr, encoding="utf-8")
    if completed.returncode != 0:
        return {
            "seed": seed, "status": "FAIL", "returncode": completed.returncode,
            "reason": "runner returned non-zero; inspect preserved logs",
        }
    try:
        audit = validate_seed_output(seed_dir, seed, args.count)
        summary = json.loads((seed_dir / "portfolio_summary.json").read_text(encoding="utf-8"))
        return {"seed": seed, "status": "PASS", "audit": audit, "summary": summary}
    except Exception as exc:
        return {
            "seed": seed, "status": "FAIL",
            "reason": f"{type(exc).__name__}: {exc}",
        }


def main() -> int:
    default_seed_workers, default_topic_workers = default_worker_budget()
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=1200)
    parser.add_argument("--out", type=Path, default=Path("artifacts/pui89-five-seed"))
    parser.add_argument("--runner", type=Path, default=Path("scripts/run_all_topics.py"))
    parser.add_argument("--seed-workers", type=int, default=default_seed_workers,
                        help="parallel seeds; bounded by the detected CPU budget (1-5)")
    parser.add_argument("--topic-workers", type=int, default=default_topic_workers,
                        help="parallel topic processes per seed (1-12)")
    args = parser.parse_args()
    if not 100 <= args.count <= 100000:
        parser.error("--count must be between 100 and 100000")
    if not 1 <= args.seed_workers <= len(CANONICAL_SEEDS):
        parser.error(f"--seed-workers must be between 1 and {len(CANONICAL_SEEDS)}")
    if not 1 <= args.topic_workers <= 12:
        parser.error("--topic-workers must be between 1 and 12")
    worker_total = args.seed_workers * args.topic_workers
    worker_budget = maximum_worker_budget()
    if worker_total > worker_budget:
        parser.error(
            f"nested worker count ({worker_total}) exceeds the safe host budget "
            f"({worker_budget}); reduce --seed-workers or --topic-workers"
        )
    repo_root = Path(__file__).resolve().parents[1]
    if not args.runner.is_absolute():
        args.runner = (repo_root / args.runner).resolve()
    if not args.runner.is_file():
        parser.error(f"runner file does not exist: {args.runner}")
    args.out = args.out.expanduser().resolve()
    args.out.mkdir(parents=True, exist_ok=True)

    completed_by_seed = {}
    with ThreadPoolExecutor(max_workers=args.seed_workers) as pool:
        futures = {pool.submit(run_seed, seed, args): seed for seed in CANONICAL_SEEDS}
        for future in as_completed(futures):
            seed = futures[future]
            try:
                completed_by_seed[seed] = future.result()
            except Exception as exc:
                completed_by_seed[seed] = {
                    "seed": seed, "status": "FAIL",
                    "reason": f"{type(exc).__name__}: {exc}",
                }

    ordered = [completed_by_seed[seed] for seed in CANONICAL_SEEDS]
    runs = [
        {"audit": item["audit"], "summary": item["summary"]}
        for item in ordered if item["status"] == "PASS"
    ]
    failures = [
        {key: value for key, value in item.items() if key not in {"audit", "summary"}}
        for item in ordered if item["status"] != "PASS"
    ]
    result = {
        "protocol": "pui89_gpt_first_five_seed_cpu_v2_parallel",
        "canonical_seeds": list(CANONICAL_SEEDS),
        "requested_records_per_topic": args.count,
        "execution_config": {
            "seed_workers": args.seed_workers,
            "topic_workers_per_seed": args.topic_workers,
            "maximum_concurrent_topic_workers": args.seed_workers * args.topic_workers,
            "detected_cpu_count": os.cpu_count() or 1,
        },
        "completed_seed_count": len(runs),
        "failed_seeds": failures,
        "seed_audits": [run["audit"] for run in runs],
        "per_topic_test_metric_summary": summarize_metrics(runs),
        "evidence_scope": "synthetic_only; exploratory CPU baseline; not physical validation, safety evidence, novelty clearance, or publication acceptance",
    }
    (args.out / "five_seed_portfolio_summary.json").write_text(
        json.dumps(result, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))
    return 0 if len(runs) == len(CANONICAL_SEEDS) and not failures else 2


if __name__ == "__main__":
    raise SystemExit(main())
