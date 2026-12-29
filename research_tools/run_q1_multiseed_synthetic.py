#!/usr/bin/env python3
"""Run at least ten independent synthetic replicates across all 12 topics.

The total CPU worker budget is shared across seed runs. This prevents a naive
10 seeds x shared CPU workers oversubscription. All outputs are synthetic-only and
remain separate; this script does not train deep networks or claim Q1 readiness.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "research_tools" / "run_q1_fasttrack_parallel.py"
DEFAULT_SEEDS = (8901, 18901, 28901, 38901, 48901, 58901, 68901, 78901, 88901, 98901)


def allocate_workers(total_workers: int, jobs: int) -> list[int]:
    if total_workers < 1 or jobs < 1:
        raise ValueError("total_workers and jobs must be positive")
    if total_workers < jobs:
        # The executor is capped at total_workers, so these one-worker jobs
        # are queued rather than run concurrently; the global CPU budget holds.
        return [1] * jobs
    quotient, remainder = divmod(total_workers, jobs)
    return [quotient + (1 if index < remainder else 0) for index in range(jobs)]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run_seed(seed: int, count: int, workers: int, output: Path,
             timeout: int, authorize_baseline: bool) -> dict[str, Any]:
    if output.exists() and any(output.iterdir()):
        return {"seed": seed, "status": "HOLD", "error": "output directory is not empty"}
    output.mkdir(parents=True, exist_ok=True)
    command = [
        sys.executable, str(RUNNER),
        "--output-dir", str(output),
        "--count", str(count),
        "--seed", str(seed),
        "--workers", str(workers),
        "--timeout", str(timeout),
    ]
    if authorize_baseline:
        command.append("--authorize-synthetic-baseline")
    started = time.perf_counter()
    try:
        process = subprocess.run(
            command, cwd=ROOT, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=timeout * 4 + 120,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        return {
            "seed": seed, "status": "TIMEOUT", "workers": workers,
            "command": command,
            "stdout": exc.stdout.decode(errors="replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""),
            "stderr": exc.stderr.decode(errors="replace") if isinstance(exc.stderr, bytes) else (exc.stderr or ""),
            "duration_seconds": round(time.perf_counter() - started, 6),
        }
    except OSError as exc:
        return {"seed": seed, "status": "ERROR", "workers": workers,
                "command": command, "error": str(exc)}
    summary = None
    try:
        summary = json.loads(process.stdout) if process.stdout.strip() else None
    except json.JSONDecodeError:
        pass
    report_path = output / "parallel_execution_report.json"
    matrix_path = output / "portfolio_6x12_evidence_matrix.json"
    report = None
    if report_path.is_file():
        try:
            report = json.loads(report_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            report = None
    valid = (
        process.returncode == 0
        and isinstance(report, dict)
        and str(report.get("status", "")).startswith("PASS_")
        and report.get("topic_count") == 12
        and report.get("workstream_count") == 72
        and report.get("expected_total_records") == count * 12
        and matrix_path.is_file()
    )
    return {
        "seed": seed,
        "status": "PASS" if valid else "FAIL",
        "workers": workers,
        "return_code": process.returncode,
        "command": command,
        "summary": summary,
        "stdout": process.stdout,
        "stderr": process.stderr,
        "report": str(report_path.relative_to(output.parent)) if report_path.exists() else None,
        "report_sha256": sha256_file(report_path) if report_path.is_file() else None,
        "matrix_sha256": sha256_file(matrix_path) if matrix_path.is_file() else None,
        "duration_seconds": round(time.perf_counter() - started, 6),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("runs/pui89_q1_multiseed"))
    parser.add_argument("--count", type=int, default=1200, help="records per topic per seed")
    parser.add_argument("--seeds", type=int, nargs="+", default=list(DEFAULT_SEEDS))
    parser.add_argument("--workers", type=int, default=min(12, os.cpu_count() or 1),
                        help="total CPU worker budget shared across all seeds")
    parser.add_argument("--timeout", type=int, default=3600)
    baseline = parser.add_mutually_exclusive_group()
    baseline.add_argument("--authorize-synthetic-baseline", dest="authorize_synthetic_baseline",
                          action="store_true",
                          help="explicitly authorize classical baseline fitting on SYNTHETIC_ONLY data")
    baseline.add_argument("--skip-synthetic-baseline", dest="authorize_synthetic_baseline",
                          action="store_false",
                          help="generate and audit synthetic data without fitting classical baselines")
    parser.set_defaults(authorize_synthetic_baseline=False)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.count < 120 or args.workers < 1 or args.timeout < 1:
        parser.error("count >=120, workers >=1 and timeout >=1 required")
    if len(args.seeds) < 10 or len(set(args.seeds)) != len(args.seeds):
        parser.error("provide at least ten unique seeds")
    if not RUNNER.is_file():
        parser.error(f"parallel runner missing: {RUNNER}")
    root = args.output_dir.resolve()
    if root.exists() and any(root.iterdir()):
        parser.error(f"output directory is not empty: {root}; choose a new run directory")
    root.mkdir(parents=True, exist_ok=True)
    worker_allocations = allocate_workers(args.workers, len(args.seeds))
    started = time.perf_counter()
    results: dict[int, dict[str, Any]] = {}
    with ThreadPoolExecutor(max_workers=min(args.workers, len(args.seeds))) as pool:
        futures = {}
        for index, seed in enumerate(args.seeds):
            seed_dir = root / f"seed_{seed}"
            future = pool.submit(
                run_seed, seed, args.count, worker_allocations[index], seed_dir,
                args.timeout, args.authorize_synthetic_baseline,
            )
            futures[future] = seed
        for future in as_completed(futures):
            seed = futures[future]
            try:
                results[seed] = future.result()
            except Exception as exc:
                results[seed] = {"seed": seed, "status": "ERROR", "error": repr(exc)}
    ordered = [results[seed] for seed in args.seeds]
    passed = sum(item.get("status") == "PASS" for item in ordered)
    report = {
        "schema_version": "1.0.0",
        "status": "PASS_ALL_SEEDS_SYNTHETIC_ONLY" if passed == len(args.seeds) else "HOLD",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "portfolio": {"products": 6, "topics": 12, "workstreams": 72},
        "records_per_topic_per_seed": args.count,
        "expected_records_per_seed": args.count * 12,
        "expected_total_records_all_seeds": args.count * 12 * len(args.seeds),
        "seeds": list(args.seeds),
        "minimum_repeated_seeds_policy": 10,
        "seed_count_meets_policy": len(args.seeds) >= 10,
        "total_cpu_worker_budget": args.workers,
        "workers_allocated_per_seed": worker_allocations,
        "classical_baseline_authorized": args.authorize_synthetic_baseline,
        "completed_seed_count": passed,
        "seed_results": ordered,
        "evidence_class": "SYNTHETIC_ONLY",
        "deep_learning_training": "NOT_PERFORMED",
        "physical_validation": "NOT_PERFORMED",
        "real_world_validation": "NOT_PERFORMED",
        "q1_readiness": "NOT_ESTABLISHED_BY_SYNTHETIC_REPLICATES",
        "limitations": [
            "Ten synthetic seeds provide generator-repeatability evidence, not independent physical-world validation.",
            "Synthetic structured records do not establish sim-to-real transfer or physical sensor performance.",
            "The 72-cell matrix includes 12 primary topic lanes and 60 transfer-screen records; transfer experiments are not executed.",
            "Baseline scores, if explicitly enabled, measure agreement with synthetic generator ground truth only.",
            "Novelty, data rights, independent ground truth, locked-test statistics and independent validation remain separate Q1 gates.",
        ],
        "duration_seconds": round(time.perf_counter() - started, 6),
    }
    report_path = root / "q1_multiseed_execution_report.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
                            encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "seed_count": len(args.seeds),
        "completed_seed_count": passed,
        "expected_total_records": report["expected_total_records_all_seeds"],
        "workers_allocated_per_seed": worker_allocations,
        "report": str(report_path),
        "q1_readiness": report["q1_readiness"],
    }, indent=2, ensure_ascii=False))
    return 0 if report["status"] == "PASS_ALL_SEEDS_SYNTHETIC_ONLY" else 1


if __name__ == "__main__":
    raise SystemExit(main())
