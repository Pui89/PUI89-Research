#!/usr/bin/env python3
"""Run CPU-only native structured synthetic generation and categorical baselines.

This is a software-pipeline screen, not a physical-world benchmark. It generates
1200 records/topic/seed by default, checks hashes/provenance/group splits, and
runs the leakage-aware nearest-centroid baseline. No paid services or GPU are used.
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
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GENERATOR = ROOT / "research_tools" / "parallel_synthetic_engine.py"
BASELINE = ROOT / "research_tools" / "integrated_synthetic_baseline.py"
DEFAULT_SEEDS = (8901, 18901, 28901, 38901, 48901)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run_seed(seed: int, scenarios: int, variants: int, output: Path,
             timeout: int) -> dict:
    dataset = output / "dataset"
    dataset.mkdir(parents=True, exist_ok=False)
    generation_command = [
        sys.executable, str(GENERATOR), "generate",
        "--scenarios", str(scenarios), "--variants", str(variants),
        "--seed", str(seed), "--output-dir", str(dataset),
    ]
    started = time.perf_counter()
    try:
        generated = subprocess.run(
            generation_command, cwd=ROOT, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=timeout, check=False,
        )
        if generated.returncode != 0:
            return {"seed": seed, "status": "GENERATION_FAILED",
                    "stderr": generated.stderr, "stdout": generated.stdout}
        generation_summary = json.loads(generated.stdout)
        if generation_summary.get("total_records") != scenarios * variants * 12:
            return {"seed": seed, "status": "GENERATION_COUNT_MISMATCH",
                    "generation_summary": generation_summary}
        audit_command = [
            sys.executable, str(GENERATOR), "audit",
            "--dataset-dir", str(dataset),
        ]
        audited = subprocess.run(
            audit_command, cwd=ROOT, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=timeout, check=False,
        )
        if audited.returncode != 0:
            return {"seed": seed, "status": "GENERATOR_AUDIT_FAILED",
                    "stdout": audited.stdout, "stderr": audited.stderr}
        audit_report = json.loads(audited.stdout)
        if (audit_report.get("status") != "PASS"
                or audit_report.get("topics") != 12
                or audit_report.get("records_audited") != generation_summary["total_records"]):
            return {"seed": seed, "status": "GENERATOR_AUDIT_INCOMPLETE",
                    "audit_report": audit_report}
        baseline_path = output / "baseline_report.json"
        baseline_command = [
            sys.executable, str(BASELINE),
            "--dataset-dir", str(dataset),
            "--output", str(baseline_path),
            "--authorize-synthetic-baseline",
        ]
        evaluated = subprocess.run(
            baseline_command, cwd=ROOT, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=timeout, check=False,
        )
        if evaluated.returncode != 0 or not baseline_path.is_file():
            return {"seed": seed, "status": "BASELINE_FAILED",
                    "stdout": evaluated.stdout, "stderr": evaluated.stderr}
        report = json.loads(baseline_path.read_text(encoding="utf-8"))
        topics = report.get("topics", {})
        complete = (
            report.get("topic_count") == 12
            and set(topics) == {f"C0{i}" for i in (1, 2)}
                | {f"S0{i}" for i in (1, 2)}
                | {f"H0{i}" for i in (1, 2)}
                | {f"N0{i}" for i in (1, 2)}
                | {f"V0{i}" for i in (1, 2)}
                | {f"M0{i}" for i in (1, 2)}
            and all(value.get("status") == "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY"
                    for value in topics.values())
        )
        return {
            "seed": seed,
            "status": "PASS_SYNTHETIC_ONLY" if complete else "HOLD_TOPIC_BASELINE",
            "records": generation_summary["total_records"],
            "generator_manifest_sha256": sha256(dataset / "manifest.json"),
            "generator_audit_status": audit_report["status"],
            "generator_audit_records": audit_report["records_audited"],
            "baseline_report_sha256": sha256(baseline_path),
            "generator_duration_seconds": generation_summary.get("duration_seconds"),
            "baseline_duration_seconds": report.get("duration_seconds"),
            "topic_results": topics,
            "limitations": report.get("limitations", []),
            "duration_seconds": round(time.perf_counter() - started, 6),
        }
    except subprocess.TimeoutExpired:
        return {"seed": seed, "status": "TIMEOUT",
                "duration_seconds": round(time.perf_counter() - started, 6)}
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        return {"seed": seed, "status": "ERROR", "error": repr(exc)}


def aggregate(results: list[dict], seeds: list[int]) -> dict:
    successful = [item for item in results if item.get("status") == "PASS_SYNTHETIC_ONLY"]
    summary = {}
    for topic in ("C01", "C02", "S01", "S02", "H01", "H02",
                  "N01", "N02", "V01", "V02", "M01", "M02"):
        values = [item["topic_results"][topic] for item in successful]
        summary[topic] = {}
        for metric in ("accuracy", "macro_f1", "test_label_coverage", "numeric_mae", "occupied_f1"):
            numbers = [float(value[metric]) for value in values if metric in value]
            summary[topic][metric] = {
                "per_seed": numbers,
                "mean": round(statistics.mean(numbers), 6) if numbers else None,
                "sd": round(statistics.stdev(numbers), 6) if len(numbers) > 1 else None,
                "successful_seed_count": len(numbers),
            }
    return summary


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("runs/native_structured_12topic"))
    parser.add_argument("--scenarios", type=int, default=400)
    parser.add_argument("--variants", type=int, default=3)
    parser.add_argument("--seeds", type=int, nargs="+", default=list(DEFAULT_SEEDS))
    parser.add_argument("--workers", type=int, default=min(5, os.cpu_count() or 1))
    parser.add_argument("--timeout", type=int, default=1800)
    args = parser.parse_args(argv)
    if args.scenarios < 20 or args.variants < 1 or args.workers < 1 or args.timeout < 1:
        parser.error("scenarios >=20, variants >=1, workers >=1 and timeout >=1 required")
    if not args.seeds or len(set(args.seeds)) != len(args.seeds):
        parser.error("provide at least one unique seed")
    missing = [str(path) for path in (GENERATOR, BASELINE) if not path.is_file()]
    if missing:
        parser.error("required tools missing: " + ", ".join(missing))
    output = args.output_dir.resolve()
    if output.exists() and any(output.iterdir()):
        parser.error(f"output directory is not empty: {output}")
    output.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    results = {}
    with ThreadPoolExecutor(max_workers=min(args.workers, len(args.seeds))) as pool:
        futures = {}
        for seed in args.seeds:
            seed_dir = output / f"seed_{seed}"
            futures[pool.submit(run_seed, seed, args.scenarios, args.variants,
                                seed_dir, args.timeout)] = seed
        for future in as_completed(futures):
            seed = futures[future]
            try:
                results[seed] = future.result()
            except Exception as exc:
                results[seed] = {"seed": seed, "status": "ERROR", "error": repr(exc)}
    ordered = [results[seed] for seed in args.seeds]
    passed = sum(item.get("status") == "PASS_SYNTHETIC_ONLY" for item in ordered)
    report = {
        "schema_version": "1.0.0",
        "status": "PASS_ALL_SEEDS_SYNTHETIC_ONLY" if passed == len(args.seeds) else "HOLD",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "portfolio": {"products": 6, "topics": 12},
        "records_per_topic_per_seed": args.scenarios * args.variants,
        "expected_total_records": args.scenarios * args.variants * 12 * len(args.seeds),
        "seeds": list(args.seeds),
        "workers": min(args.workers, len(args.seeds)),
        "completed_seed_count": passed,
        "seed_results": ordered,
        "aggregate_metrics": aggregate(ordered, args.seeds),
        "evidence_class": "SYNTHETIC_ONLY",
        "deep_learning_training": "NOT_PERFORMED",
        "physical_validation": "NOT_PERFORMED",
        "real_world_validation": "NOT_PERFORMED",
        "q1_readiness": "NOT_ESTABLISHED_BY_SYNTHETIC_CLASSICAL_BASELINES",
        "limitations": [
            "The nearest-centroid outputs are software-pipeline screening results against deterministic synthetic labels only.",
            "C02 visibility classification does not evaluate metric 3D reconstruction error.",
            "N02 cooling-state classification does not evaluate energy-aware control performance.",
            "Other continuous-state, geometry, uncertainty, calibration and safety metrics still require topic-specific experiments.",
            "Five generator seeds do not constitute independent physical-world validation or prove novelty.",
            "No model weights, deep-learning training, physical tests or real-world tests are produced.",
        ],
        "duration_seconds": round(time.perf_counter() - started, 6),
    }
    path = output / "native_12topic_baseline_execution_report.json"
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
                    encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "completed_seed_count": passed,
        "seed_count": len(args.seeds),
        "expected_total_records": report["expected_total_records"],
        "report": str(path),
        "q1_readiness": report["q1_readiness"],
    }, indent=2, ensure_ascii=False))
    return 0 if passed == len(args.seeds) else 1


if __name__ == "__main__":
    raise SystemExit(main())
