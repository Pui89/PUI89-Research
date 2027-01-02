#!/usr/bin/env python3
"""Coordinate PUI89's fail-closed Q1 preparation and ten-seed 6x12 pipeline.

Governance, dossier, 72-workstream plan/screen, and the 12-topic synthetic
replicates are coordinated locally. No GitHub Actions, downloads, deployments,
deep-learning training, or physical validation are started by this command.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
GOVERNANCE = ROOT / "research_tools" / "pui89_governance_guard.py"
DOSSIER_VALIDATOR = ROOT / "tools" / "validate_q1_submission_dossiers.py"
CONFIG_VALIDATOR = ROOT / "tools" / "validate_q1_experiment_configs.py"
PLAN_RUNNER = ROOT / "tools" / "shared_ai_core" / "run_fast_track_plan.py"
SCREEN_RUNNER = ROOT / "tools" / "shared_ai_core" / "screen_fast_track.py"
MULTISEED_RUNNER = ROOT / "research_tools" / "run_q1_multiseed_synthetic.py"
DEFAULT_SEEDS = (8901, 18901, 28901, 38901, 48901, 58901, 68901, 78901, 88901, 98901)


def run_stage(name: str, command: list[str], root: Path, timeout: int) -> dict[str, Any]:
    started = time.perf_counter()
    try:
        result = subprocess.run(
            command, cwd=root, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=timeout, check=False,
        )
        return {
            "stage": name, "status": "PASS" if result.returncode == 0 else "FAIL",
            "return_code": result.returncode, "command": command,
            "stdout": result.stdout, "stderr": result.stderr,
            "duration_seconds": round(time.perf_counter() - started, 6),
        }
    except subprocess.TimeoutExpired as exc:
        def clean(value: Any) -> str:
            return value.decode(errors="replace") if isinstance(value, bytes) else (value or "")
        return {
            "stage": name, "status": "TIMEOUT", "return_code": None,
            "command": command, "stdout": clean(exc.stdout), "stderr": clean(exc.stderr),
            "duration_seconds": round(time.perf_counter() - started, 6),
        }
    except OSError as exc:
        return {"stage": name, "status": "ERROR", "return_code": None,
                "command": command, "stdout": "", "stderr": str(exc),
                "duration_seconds": round(time.perf_counter() - started, 6)}


def hash_artifacts(directory: Path) -> dict[str, dict[str, Any]]:
    artifacts: dict[str, dict[str, Any]] = {}
    if not directory.exists():
        return artifacts
    for path in sorted(directory.rglob("*")):
        if not path.is_file() or path.is_symlink():
            continue
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        artifacts[str(path.relative_to(directory))] = {
            "bytes": path.stat().st_size, "sha256": digest.hexdigest(),
        }
    return artifacts


def parse_json_stdout(stage: dict[str, Any]) -> dict[str, Any] | None:
    try:
        value = json.loads(stage.get("stdout", ""))
        return value if isinstance(value, dict) else None
    except (json.JSONDecodeError, TypeError):
        return None


def find_multiseed_stage(stages: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Return the current ten-seed stage, with legacy five-seed fallback."""
    return (next((s for s in stages if s.get("stage") == "TEN_SEED_12_TOPIC_SYNTHETIC_EXECUTION"), None)
            or next((s for s in stages if s.get("stage") == "FIVE_SEED_12_TOPIC_SYNTHETIC_EXECUTION"), None))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("runs/pui89_q1_portfolio"))
    parser.add_argument("--count", type=int, default=1200, help="records per topic per seed")
    parser.add_argument("--seeds", type=int, nargs="+", default=list(DEFAULT_SEEDS))
    parser.add_argument("--workers", type=int, default=min(12, os.cpu_count() or 1),
                        help="total CPU budget shared across concurrent seed runs")
    parser.add_argument("--workstream-workers", type=int, default=72)
    parser.add_argument("--timeout", type=int, default=3600)
    parser.add_argument("--plan-only", action="store_true")
    parser.add_argument("--authorize-synthetic-baseline", action="store_true")
    args = parser.parse_args(argv)
    if args.count < 120 or args.workers < 1 or args.workstream_workers < 1 or args.workstream_workers > 72 or args.timeout < 1:
        parser.error("count >=120, workers >=1, workstream-workers 1-72 and timeout >=1 required")
    if not args.seeds or len(set(args.seeds)) != len(args.seeds):
        parser.error("provide at least one unique seed")
    required = (GOVERNANCE, DOSSIER_VALIDATOR, CONFIG_VALIDATOR, PLAN_RUNNER, SCREEN_RUNNER, MULTISEED_RUNNER)
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    if missing:
        parser.error("required tools missing: " + ", ".join(missing))

    output = args.output_dir.resolve()
    if output.exists() and any(output.iterdir()):
        parser.error(f"output directory is not empty: {output}; choose a new run directory")
    output.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()

    # Run independent fail-closed preflights concurrently.
    preflight_commands = {
        "GOVERNANCE_PREFLIGHT": [sys.executable, str(GOVERNANCE), "--root", str(ROOT)],
        "Q1_DOSSIER_STRUCTURE": [sys.executable, str(DOSSIER_VALIDATOR)],
        "Q1_EXPERIMENT_CONFIGS": [sys.executable, str(CONFIG_VALIDATOR)],
    }
    stages: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {
            pool.submit(run_stage, name, command, ROOT, min(args.timeout, 600)): name
            for name, command in preflight_commands.items()
        }
        preflight = {}
        for future in as_completed(futures):
            result = future.result()
            preflight[result["stage"]] = result
    stages.extend(preflight[name] for name in preflight_commands)

    governance_pass = preflight["GOVERNANCE_PREFLIGHT"]["status"] == "PASS"
    dossier_json = parse_json_stdout(preflight["Q1_DOSSIER_STRUCTURE"])
    dossier_pass = (
        preflight["Q1_DOSSIER_STRUCTURE"]["status"] == "PASS"
        and dossier_json is not None
        and dossier_json.get("status") == "STRUCTURE_PASS"
        and dossier_json.get("topic_count") == 12
    )

    config_json = parse_json_stdout(preflight["Q1_EXPERIMENT_CONFIGS"])
    config_pass = (
        preflight["Q1_EXPERIMENT_CONFIGS"]["status"] == "PASS"
        and config_json is not None
        and config_json.get("status") == "STRUCTURE_PASS"
        and config_json.get("topic_count") == 12
    )

    if governance_pass and dossier_pass and config_pass:
        plan_dir = output / "workstream_plan"
        screen_dir = output / "workstream_screen"
        multiseed_dir = output / "multiseed"
        plan_dir.mkdir(parents=True, exist_ok=True)
        screen_dir.mkdir(parents=True, exist_ok=True)
        plan_command = [
            sys.executable, str(PLAN_RUNNER), "--workers", str(args.workstream_workers),
            "--output", str(plan_dir / "workstream_plan.json"),
        ]
        screen_command = [
            sys.executable, str(SCREEN_RUNNER), "--workers", str(args.workstream_workers),
            "--output", str(screen_dir / "evidence_readiness_report.json"),
        ]
        parallel_jobs = [
            ("72_WORKSTREAM_PLAN", plan_command),
            ("72_WORKSTREAM_EVIDENCE_SCREEN", screen_command),
        ]
        if not args.plan_only:
            multiseed_dir.mkdir(parents=True, exist_ok=True)
            multiseed_command = [
                sys.executable, str(MULTISEED_RUNNER),
                "--output-dir", str(multiseed_dir),
                "--count", str(args.count),
                "--workers", str(args.workers),
                "--timeout", str(args.timeout),
                "--seeds", *[str(seed) for seed in args.seeds],
            ]
            if args.authorize_synthetic_baseline:
                multiseed_command.append("--authorize-synthetic-baseline")
            parallel_jobs.append(("TEN_SEED_12_TOPIC_SYNTHETIC_EXECUTION", multiseed_command))

        with ThreadPoolExecutor(max_workers=len(parallel_jobs)) as pool:
            futures = {
                pool.submit(run_stage, name, command, ROOT, args.timeout * 5 + 180): name
                for name, command in parallel_jobs
            }
            parallel_results = {}
            for future in as_completed(futures):
                result = future.result()
                parallel_results[result["stage"]] = result
        stages.extend(parallel_results[name] for name, _ in parallel_jobs)
    else:
        stages.append({
            "stage": "PORTFOLIO_EXECUTION", "status": "BLOCKED",
            "reason": "Governance, dossier, or experiment-config preflight failed; no workstream execution or synthetic generation started.",
            "governance_pass": governance_pass,
            "dossier_structure_pass": dossier_pass,
            "experiment_config_pass": config_pass,
        })

    plan_result = next((s for s in stages if s["stage"] == "72_WORKSTREAM_PLAN"), None)
    screen_result = next((s for s in stages if s["stage"] == "72_WORKSTREAM_EVIDENCE_SCREEN"), None)
    seed_result = find_multiseed_stage(stages)
    plan_json = parse_json_stdout(plan_result) if plan_result else None
    screen_json = parse_json_stdout(screen_result) if screen_result else None
    seed_json = parse_json_stdout(seed_result) if seed_result else None

    plan_pass = plan_result is not None and plan_result["status"] == "PASS" and plan_json is not None and plan_json.get("workstreams") == 72
    screen_counts = (screen_json or {}).get("status_counts", {})
    screen_manifest_found = (screen_json or {}).get("manifest_found", False)
    screen_pass = (
        screen_result is not None and screen_result["status"] == "PASS"
        and screen_json is not None and screen_json.get("workstreams_screened") == 72
        and screen_json.get("training_started") is False
        and screen_json.get("dataset_download_started") is False
        and screen_counts.get("ADAPTATION_REVIEW_REQUIRED") == 60
        and sum(value for key, value in screen_counts.items() if key != "ADAPTATION_REVIEW_REQUIRED") == 12
        and (
            screen_manifest_found
            or screen_counts.get("SCREENED_BLOCKED_MISSING_EVIDENCE") == 12
        )
    )
    seed_pass = (
        args.plan_only or (
            seed_result is not None and seed_result["status"] == "PASS"
            and seed_json is not None and seed_json.get("status") == "PASS_ALL_SEEDS_SYNTHETIC_ONLY"
            and seed_json.get("completed_seed_count") == len(args.seeds)
            and len(args.seeds) >= 10
            and seed_json.get("seed_count_meets_policy") is True
        )
    )

    if not governance_pass:
        portfolio_status = "HOLD_GOVERNANCE"
    elif not dossier_pass or not config_pass:
        portfolio_status = "HOLD_Q1_SPECIFICATIONS"
    elif args.plan_only and plan_pass and screen_pass:
        portfolio_status = "PLAN_AND_SCREEN_COMPLETE_NOT_EXECUTED"
    elif plan_pass and screen_pass and seed_pass and dossier_pass:
        portfolio_status = "TEN_SEED_SYNTHETIC_EVIDENCE_GENERATED_DOSSIER_STRUCTURE_PASS_NOT_Q1_READY"
    elif plan_pass and screen_pass and seed_pass:
        portfolio_status = "SYNTHETIC_EXECUTION_COMPLETE_DOSSIER_HOLD_NOT_Q1_READY"
    else:
        portfolio_status = "HOLD"

    report = {
        "schema_version": "2.0.0",
        "portfolio_status": portfolio_status,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "portfolio": {"products": 6, "topics": 12, "workstreams": 72},
        "execution": {
            "records_per_topic_per_seed": args.count,
            "seed_count": len(args.seeds),
            "expected_synthetic_records": 0 if args.plan_only else args.count * 12 * len(args.seeds),
            "seeds": args.seeds,
            "total_cpu_workers": args.workers,
            "workstream_workers": args.workstream_workers,
            "plan_only": args.plan_only,
            "synthetic_classical_baseline_authorized": args.authorize_synthetic_baseline,
        },
        "preflight": {"governance_pass": governance_pass, "dossier_structure_pass": dossier_pass,
                      "dossier_result": dossier_json, "experiment_config_pass": config_pass,
                      "experiment_config_result": config_json},
        "workstream_plan": plan_json,
        "workstream_screen": screen_json,
        "workstream_execution_scope": {
            "product_topic_pairs": 72,
            "primary_topic_pipelines": 12,
            "cross_product_adaptation_reviews": 60,
            "separate_72_dataset_or_72_paper_claim": False,
            "adaptation_execution_authorized": False,
            "screening_status_counts": screen_counts,
            "manifest_found": screen_manifest_found,
            "interpretation": "The 72 lanes are a product-topic applicability matrix; only 12 owner-product topics are primary. The 60 adaptation lanes remain review-only until independently approved."
        },
        "multiseed_summary": seed_json,
        "stages": stages,
        "artifacts": hash_artifacts(output),
        "q1_readiness": "NOT_READY_UNTIL_NOVELTY_RIGHTS_INDEPENDENT_GT_LOCKED_TEST_STATISTICS_AND_INDEPENDENT_VALIDATION_ARE_COMPLETE",
        "evidence_boundaries": {
            "synthetic_vs_physical": "KEPT_SEPARATE",
            "human_annotation": False,
            "manual_label_correction": False,
            "ai_pseudo_labels": False,
            "ai_predictions_as_ground_truth": False,
            "unsupported_ground_truth": "UNKNOWN",
            "deep_learning_training": "NOT_PERFORMED",
            "physical_validation": "NOT_PERFORMED",
            "real_world_validation": "NOT_PERFORMED",
            "journal_acceptance": "NOT_GUARANTEED",
        },
        "duration_seconds": round(time.perf_counter() - started, 6),
    }
    report_path = output / "q1_portfolio_execution_report.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
                           encoding="utf-8")
    print(json.dumps({
        "portfolio_status": portfolio_status,
        "products": 6, "topics": 12, "workstreams": 72,
        "governance_pass": governance_pass, "dossier_structure_pass": dossier_pass,
        "experiment_config_pass": config_pass, "plan_pass": plan_pass, "screen_pass": screen_pass,
        "screening_status_counts": screen_counts,
        "adaptation_lanes_authorized": 0,
        "ten_seed_execution_pass": seed_pass,
        "expected_synthetic_records": report["execution"]["expected_synthetic_records"],
        "report": str(report_path),
        "q1_readiness": report["q1_readiness"],
    }, indent=2, ensure_ascii=False))
    return 0 if portfolio_status != "HOLD" and not portfolio_status.startswith("HOLD_") else 1


if __name__ == "__main__":
    raise SystemExit(main())