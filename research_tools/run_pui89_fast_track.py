#!/usr/bin/env python3
"""Unified PUI89 fast-track: 72-workstream plan/screen + 12-topic local CPU pipeline."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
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
        return json.loads(stdout)
    except json.JSONDecodeError:
        return {"status": "UNPARSEABLE_OUTPUT", "stdout": stdout[-4000:]}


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
    plan = run(plan_cmd)
    (out / "workstream_plan_command.json").write_text(json.dumps({
        "command": plan_cmd, "return_code": plan.returncode,
        "stdout": plan.stdout, "stderr": plan.stderr,
    }, indent=2) + "\n", encoding="utf-8")
    if plan.returncode:
        print(plan.stdout, file=sys.stdout)
        print(plan.stderr, file=sys.stderr)
        return plan.returncode

    screen_path = out / "evidence_readiness_report.json"
    screen_cmd = [
        sys.executable, str(SCREEN_RUNNER), "--workers",
        str(args.workstream_workers), "--output", str(screen_path),
    ]
    if args.evidence_manifest:
        screen_cmd.extend(["--manifest", str(args.evidence_manifest.resolve())])
    screening = run(screen_cmd)
    (out / "evidence_screen_command.json").write_text(json.dumps({
        "command": screen_cmd, "return_code": screening.returncode,
        "stdout": screening.stdout, "stderr": screening.stderr,
    }, indent=2) + "\n", encoding="utf-8")
    if screening.returncode:
        print(screening.stdout, file=sys.stdout)
        print(screening.stderr, file=sys.stderr)
        return screening.returncode
    screening_summary = parse_summary(screening.stdout)

    if args.plan_only:
        summary = {
            "status": "PLAN_AND_SCREEN_COMPLETE_NOT_EXECUTED",
            "products": 6, "topics": 12, "workstreams": 72,
            "workstream_workers": args.workstream_workers,
            "screening": screening_summary,
            "datasets_generated": False,
            "model_training": "NOT_PERFORMED",
            "physical_validation": "NOT_PERFORMED",
        }
        (out / "unified_execution_summary.json").write_text(
            json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        return 0

    data_dir = out / "synthetic_data"
    cmd = [
        sys.executable, str(TOPIC_RUNNER), "--output-dir", str(data_dir),
        "--count", str(args.count), "--seed", str(args.seed),
        "--workers", str(args.topic_workers), "--timeout", str(args.timeout),
    ]
    if args.authorize_synthetic_baseline:
        cmd.append("--authorize-synthetic-baseline")
    pipeline = run(cmd)
    (out / "topic_pipeline_command.json").write_text(json.dumps({
        "command": cmd, "return_code": pipeline.returncode,
        "stdout": pipeline.stdout, "stderr": pipeline.stderr,
    }, indent=2) + "\n", encoding="utf-8")
    pipeline_summary = parse_summary(pipeline.stdout)
    summary = {
        "schema_version": "1.1",
        "products": 6, "topics": 12, "workstreams": 72,
        "workstream_workers": args.workstream_workers,
        "topic_workers": args.topic_workers,
        "records_per_topic": args.count,
        "expected_records": args.count * 12,
        "seed": args.seed,
        "plan_status": "PASS",
        "evidence_readiness_screen": screening_summary,
        "topic_pipeline": pipeline_summary,
        "evidence_class": "SYNTHETIC_ONLY",
        "physical_validation": "NOT_PERFORMED",
        "deep_learning_training": "NOT_PERFORMED",
        "baseline_authorized": args.authorize_synthetic_baseline,
    }
    (out / "unified_execution_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return pipeline.returncode


if __name__ == "__main__":
    raise SystemExit(main())
