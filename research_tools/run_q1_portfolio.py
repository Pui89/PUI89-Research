#!/usr/bin/env python3
"""Run PUI89 governance, Q1 dossier and 6x12 fast-track stages locally.

Uses repository tools and the Python standard library only. It does not trigger
GitHub Actions, download data/models, merge pull requests, or deploy. A successful
synthetic run is not a Q1-ready manuscript or physical validation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
GOVERNANCE = ROOT / "research_tools" / "pui89_governance_guard.py"
DOSSIER_VALIDATOR = ROOT / "tools" / "validate_q1_submission_dossiers.py"
FAST_TRACK = ROOT / "research_tools" / "run_pui89_fast_track.py"


def build_fast_track_command(
    python: str,
    root: Path,
    output: Path,
    count: int,
    seed: int,
    topic_workers: int,
    workstream_workers: int,
    timeout: int,
    plan_only: bool = False,
    authorize_synthetic_baseline: bool = False,
) -> list[str]:
    command = [
        python, str(root / "research_tools" / "run_pui89_fast_track.py"),
        "--output-dir", str(output),
        "--count", str(count),
        "--seed", str(seed),
        "--topic-workers", str(topic_workers),
        "--workstream-workers", str(workstream_workers),
        "--timeout", str(timeout),
    ]
    if plan_only:
        command.append("--plan-only")
    if authorize_synthetic_baseline:
        command.append("--authorize-synthetic-baseline")
    return command


def run_stage(name: str, command: list[str], root: Path, timeout: int) -> dict[str, Any]:
    started = time.perf_counter()
    try:
        result = subprocess.run(
            command, cwd=root, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=timeout, check=False,
        )
        return {
            "stage": name,
            "status": "PASS" if result.returncode == 0 else "FAIL",
            "return_code": result.returncode,
            "command": command,
            "stdout": result.stdout,
            "stderr": result.stderr,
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
        return {
            "stage": name, "status": "ERROR", "return_code": None,
            "command": command, "stdout": "", "stderr": str(exc),
            "duration_seconds": round(time.perf_counter() - started, 6),
        }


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
            "bytes": path.stat().st_size,
            "sha256": digest.hexdigest(),
        }
    return artifacts


def write_report(output: Path, report: dict[str, Any]) -> None:
    output.mkdir(parents=True, exist_ok=True)
    path = output / "q1_portfolio_execution_report.json"
    path.write_text(
        json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("runs/pui89_q1_portfolio"))
    parser.add_argument("--count", type=int, default=1200, help="synthetic records per topic")
    parser.add_argument("--seed", type=int, default=8901)
    parser.add_argument("--topic-workers", type=int, default=12)
    parser.add_argument("--workstream-workers", type=int, default=72)
    parser.add_argument("--timeout", type=int, default=1800)
    parser.add_argument("--plan-only", action="store_true", help="run governance and readiness screens only")
    parser.add_argument(
        "--authorize-synthetic-baseline", action="store_true",
        help="explicitly authorize the classical baseline on SYNTHETIC_ONLY data",
    )
    args = parser.parse_args(argv)

    if args.count < 120 or args.timeout < 1:
        parser.error("--count must be >=120 and --timeout positive")
    if not 1 <= args.topic_workers <= 12:
        parser.error("--topic-workers must be between 1 and 12")
    if not 1 <= args.workstream_workers <= 72:
        parser.error("--workstream-workers must be between 1 and 72")
    for required in (GOVERNANCE, DOSSIER_VALIDATOR, FAST_TRACK):
        if not required.is_file():
            parser.error(f"required repository tool is missing: {required.relative_to(ROOT)}")

    output = args.output_dir.resolve()
    if output.exists() and any(output.iterdir()):
        parser.error(f"output directory is not empty: {output}; choose a new run directory")
    output.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    stages: list[dict[str, Any]] = []

    governance = run_stage(
        "GOVERNANCE_PREFLIGHT",
        [sys.executable, str(GOVERNANCE), "--root", str(ROOT)],
        ROOT, min(args.timeout, 600),
    )
    stages.append(governance)

    dossier = run_stage(
        "Q1_DOSSIER_STRUCTURE",
        [sys.executable, str(DOSSIER_VALIDATOR)],
        ROOT, min(args.timeout, 600),
    )
    stages.append(dossier)

    fast_track_summary: dict[str, Any] | None = None
    if governance["status"] == "PASS":
        command = build_fast_track_command(
            sys.executable, ROOT, output / "fast_track", args.count, args.seed,
            args.topic_workers, args.workstream_workers, args.timeout,
            args.plan_only, args.authorize_synthetic_baseline,
        )
        fast_track = run_stage(
            "FAST_TRACK_PLAN_SCREEN" if args.plan_only else "FAST_TRACK_SYNTHETIC_GENERATE_AUDIT",
            command, ROOT, args.timeout * 4 + 120,
        )
        stages.append(fast_track)
        try:
            fast_track_summary = (
                json.loads(fast_track["stdout"]) if fast_track["stdout"].strip() else None
            )
        except json.JSONDecodeError:
            fast_track_summary = {"status": "UNPARSEABLE_OUTPUT"}
    else:
        stages.append({
            "stage": "FAST_TRACK_SYNTHETIC_GENERATE_AUDIT",
            "status": "BLOCKED",
            "reason": "Governance preflight did not pass; no generation was started.",
        })

    dossier_pass = (
        dossier["status"] == "PASS"
        and '"status": "STRUCTURE_PASS"' in dossier["stdout"]
    )
    fast_status = stages[-1]["status"]
    if args.plan_only and fast_status == "PASS":
        portfolio_status = "PLAN_AND_SCREEN_COMPLETE_NOT_EXECUTED"
    elif fast_status == "PASS" and dossier_pass:
        portfolio_status = "SYNTHETIC_PACKAGE_GENERATED_DOSSIER_STRUCTURE_PASS_NOT_Q1_READY"
    elif fast_status == "PASS":
        portfolio_status = "SYNTHETIC_PACKAGE_GENERATED_DOSSIER_HOLD_NOT_Q1_READY"
    else:
        portfolio_status = "HOLD"

    report = {
        "schema_version": "1.0.0",
        "portfolio_status": portfolio_status,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "portfolio": {"products": 6, "topics": 12, "product_topic_cells": 72},
        "execution": {
            "records_per_topic": args.count,
            "expected_synthetic_records": 0 if args.plan_only else args.count * 12,
            "topic_workers": args.topic_workers,
            "workstream_workers": args.workstream_workers,
            "seed": args.seed,
            "plan_only": args.plan_only,
            "synthetic_classical_baseline_authorized": args.authorize_synthetic_baseline,
        },
        "stages": stages,
        "fast_track_summary": fast_track_summary,
        "artifacts": hash_artifacts(output),
        "q1_readiness": (
            "NOT_READY_UNTIL_NOVELTY_RIGHTS_GROUND_TRUTH_BASELINES_LOCKED_TEST_STATISTICS_"
            "AND_INDEPENDENT_VALIDATION_ARE_COMPLETE"
        ),
        "evidence_boundaries": {
            "synthetic_vs_physical": "KEPT_SEPARATE",
            "human_annotation": False,
            "manual_label_correction": False,
            "ai_pseudo_labels": False,
            "ai_predictions_as_ground_truth": False,
            "unsupported_ground_truth": "UNKNOWN",
            "deep_learning_training": "NOT_PERFORMED_BY_THIS_ORCHESTRATOR",
            "physical_validation": "NOT_PERFORMED",
            "real_world_validation": "NOT_PERFORMED",
            "journal_acceptance": "NOT_GUARANTEED",
        },
        "duration_seconds": round(time.perf_counter() - started, 6),
    }
    write_report(output, report)
    print(json.dumps({
        "portfolio_status": portfolio_status,
        "products": 6,
        "topics": 12,
        "workstreams": 72,
        "stages": [
            {"stage": stage["stage"], "status": stage["status"]}
            for stage in stages
        ],
        "report": str(output / "q1_portfolio_execution_report.json"),
        "q1_readiness": report["q1_readiness"],
    }, indent=2, ensure_ascii=False))
    return 0 if portfolio_status != "HOLD" else 1


if __name__ == "__main__":
    raise SystemExit(main())
