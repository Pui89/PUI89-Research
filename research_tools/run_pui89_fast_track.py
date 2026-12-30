#!/usr/bin/env python3
"""Parallel PUI89 fast-track: 72-workstream planning/screening + 12-topic synthetic pipeline.

The 72 workstreams are planned and evidence-screened only. They are not executed:
rights, provenance, privacy, dataset-hash and ground-truth approvals require
independent evidence. The 12-topic CPU pipeline is a separate synthetic-only run.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN_RUNNER = ROOT / "tools" / "shared_ai_core" / "run_fast_track_plan.py"
SCREEN_RUNNER = ROOT / "tools" / "shared_ai_core" / "screen_fast_track.py"
TOPIC_RUNNER = ROOT / "research_tools" / "run_q1_local_pipeline.py"


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command, cwd=ROOT, capture_output=True, text=True,
        encoding="utf-8", errors="replace",
    )


def parse_summary(stdout: str) -> dict:
    try:
        value = json.loads(stdout)
        return value if isinstance(value, dict) else {"status": "UNPARSEABLE_OUTPUT"}
    except json.JSONDecodeError:
        return {"status": "UNPARSEABLE_OUTPUT", "stdout": stdout[-4000:]}


def write_command_record(path: Path, command: list[str],
                         result: subprocess.CompletedProcess[str]) -> None:
    path.write_text(json.dumps({
        "command": command, "return_code": result.returncode,
        "stdout": result.stdout, "stderr": result.stderr,
    }, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("runs/pui89_fast_track_full"))
    parser.add_argument("--count", type=int, default=1200)
    parser.add_argument("--seed", type=int, default=8901)
    parser.add_argument("--topic-workers", type=int, default=12)
    parser.add_argument("--workstream-workers", type=int, default=72)
    parser.add_argument("--timeout", type=int, default=1800)
    parser.add_argument("--evidence-manifest", type=Path,
                        help="optional declarations for the 72-workstream readiness screen")
    parser.add_argument("--plan-only", action="store_true",
                        help="generate plan and readiness report without generating datasets")
    parser.add_argument("--authorize-synthetic-baseline", action="store_true",
                        help="explicitly authorize classical fitting on SYNTHETIC_ONLY records")
    args = parser.parse_args()

    if args.count < 120 or args.timeout < 1:
        parser.error("--count must be >=120 and --timeout positive")
    if not 1 <= args.topic_workers <= 12:
        parser.error("--topic-workers must be between 1 and 12")
    if not 1 <= args.workstream_workers <= 72:
        parser.error("--workstream-workers must be between 1 and 72")

    out = args.output_dir.resolve()
    if out.exists() and any(out.iterdir()):
        parser.error(f"output directory is not empty: {out}; choose a new run directory")
    out.mkdir(parents=True, exist_ok=True)

    plan_path = out / "workstream_plan.json"
    plan_cmd = [
        sys.executable, str(PLAN_RUNNER), "--workers",
        str(args.workstream_workers), "--output", str(plan_path),
    ]
    screen_path = out / "evidence_readiness_report.json"
    screen_cmd = [
        sys.executable, str(SCREEN_RUNNER), "--workers",
        str(args.workstream_workers), "--output", str(screen_path),
    ]
    if args.evidence_manifest:
        screen_cmd.extend(["--manifest", str(args.evidence_manifest.resolve())])

    topic_cmd = None
    if not args.plan_only:
        data_dir = out / "synthetic_data"
        topic_cmd = [
            sys.executable, str(TOPIC_RUNNER), "--output-dir", str(data_dir),
            "--count", str(args.count), "--seed", str(args.seed),
            "--workers", str(args.topic_workers), "--timeout", str(args.timeout),
        ]
        if args.authorize_synthetic_baseline:
            topic_cmd.append("--authorize-synthetic-baseline")

    # Plan, manifest-only screening and synthetic topic generation are independent.
    # Run concurrently; each stage writes to a separate output path.
    with ThreadPoolExecutor(max_workers=3 if topic_cmd else 2) as pool:
        plan_future = pool.submit(run, plan_cmd)
        screen_future = pool.submit(run, screen_cmd)
        topic_future = pool.submit(run, topic_cmd) if topic_cmd else None
        plan = plan_future.result()
        screening = screen_future.result()
        pipeline = topic_future.result() if topic_future else None

    write_command_record(out / "workstream_plan_command.json", plan_cmd, plan)
    write_command_record(out / "evidence_screen_command.json", screen_cmd, screening)
    if topic_cmd is not None and pipeline is not None:
        write_command_record(out / "topic_pipeline_command.json", topic_cmd, pipeline)

    plan_summary = parse_summary(plan.stdout)
    screening_summary = parse_summary(screening.stdout)
    pipeline_summary = parse_summary(pipeline.stdout) if pipeline is not None else {
        "status": "NOT_RUN_PLAN_ONLY"
    }

    manifest_found = screening_summary.get("manifest_found") is True
    workstreams_planned = plan_summary.get("workstreams", 72)
    workstreams_screened = screening_summary.get("workstreams_screened", 0)
    screen_counts = screening_summary.get("status_counts", {})
    workstream_execution_status = (
        "NOT_EXECUTED_NO_VERIFIED_EVIDENCE_MANIFEST"
        if not manifest_found else
        "NOT_EXECUTED_SCREEN_ONLY_INDEPENDENT_VERIFICATION_REQUIRED"
    )

    stages_ok = plan.returncode == 0 and screening.returncode == 0
    if pipeline is not None:
        stages_ok = stages_ok and pipeline.returncode == 0

    summary = {
        "schema_version": "1.2",
        "status": (
            "PLAN_AND_SCREEN_COMPLETE_NOT_EXECUTED" if args.plan_only and stages_ok else
            "PLAN_SCREEN_AND_SYNTHETIC_PIPELINE_COMPLETE_NOT_WORKSTREAM_EXECUTION"
            if stages_ok else "HOLD_STAGE_FAILURE"
        ),
        "products": 6,
        "topics": 12,
        "workstreams_planned": workstreams_planned,
        "workstreams_screened": workstreams_screened,
        "workstreams_executed": 0,
        "workstream_workers_requested": args.workstream_workers,
        "workstream_plan_status": plan_summary.get("status", "UNKNOWN"),
        "workstream_screen_status": screening_summary.get("status", "UNKNOWN"),
        "workstream_screen_status_counts": screen_counts,
        "evidence_manifest_found": manifest_found,
        "workstream_execution_status": workstream_execution_status,
        "topic_workers": args.topic_workers,
        "records_per_topic": args.count if topic_cmd else 0,
        "expected_records": args.count * 12 if topic_cmd else 0,
        "seed": args.seed,
        "topic_pipeline_status": pipeline_summary.get("status", "NOT_RUN"),
        "topic_pipeline": pipeline_summary,
        "evidence_class": "SYNTHETIC_ONLY",
        "dataset_download_started": False,
        "deep_learning_training": "NOT_PERFORMED",
        "baseline_authorized": args.authorize_synthetic_baseline,
        "physical_validation": "NOT_PERFORMED",
        "workstream_execution_boundary": (
            "The 72-workstream stage creates a plan and screens manifest declarations only. "
            "No workstream execution, external rights/provenance/privacy verification, "
            "dataset download, or product adaptation approval is performed."
        ),
    }
    (out / "unified_execution_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, ensure_ascii=False))

    return 0 if stages_ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
