#!/usr/bin/env python3
"""Unified PUI89 fast-track launcher: 72-workstream plan + 12-topic local CPU pipeline."""
from __future__ import annotations
import argparse, json, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN_RUNNER = ROOT / "tools" / "shared_ai_core" / "run_fast_track_plan.py"
TOPIC_RUNNER = ROOT / "research_tools" / "run_q1_local_pipeline.py"

def run(command):
    return subprocess.run(command, cwd=ROOT, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("runs/pui89_fast_track_full"))
    parser.add_argument("--count", type=int, default=1200)
    parser.add_argument("--seed", type=int, default=8901)
    parser.add_argument("--topic-workers", type=int, default=12,
                        help="parallel topic generator processes, 1-12; default 12")
    parser.add_argument("--workstream-workers", type=int, default=72,
                        help="parallelism ceiling recorded in 72-pair screening plan, 1-72")
    parser.add_argument("--timeout", type=int, default=1800)
    parser.add_argument("--plan-only", action="store_true",
                        help="generate the 72-workstream plan without generating datasets")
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
    plan_cmd = [sys.executable, str(PLAN_RUNNER), "--workers",
                str(args.workstream_workers), "--output", str(plan_path)]
    plan = run(plan_cmd)
    if plan.returncode:
        print(plan.stdout, file=sys.stdout)
        print(plan.stderr, file=sys.stderr)
        return plan.returncode
    (out / "workstream_plan_command.json").write_text(json.dumps({
        "command": plan_cmd, "stdout": plan.stdout, "stderr": plan.stderr
    }, indent=2) + "\n", encoding="utf-8")
    if args.plan_only:
        print(json.dumps({"status": "PLAN_GENERATED_NOT_EXECUTED",
                          "products": 6, "topics": 12, "workstreams": 72,
                          "workstream_workers": args.workstream_workers,
                          "datasets_generated": False, "model_training": "NOT_PERFORMED",
                          "plan": str(plan_path)}, indent=2))
        return 0

    data_dir = out / "synthetic_data"
    cmd = [sys.executable, str(TOPIC_RUNNER), "--output-dir", str(data_dir),
           "--count", str(args.count), "--seed", str(args.seed),
           "--workers", str(args.topic_workers), "--timeout", str(args.timeout)]
    if args.authorize_synthetic_baseline:
        cmd.append("--authorize-synthetic-baseline")
    pipeline = run(cmd)
    (out / "topic_pipeline_command.json").write_text(json.dumps({
        "command": cmd, "return_code": pipeline.returncode,
        "stdout": pipeline.stdout, "stderr": pipeline.stderr
    }, indent=2) + "\n", encoding="utf-8")
    try:
        pipeline_summary = json.loads(pipeline.stdout)
    except json.JSONDecodeError:
        pipeline_summary = {"status": "UNPARSEABLE_OUTPUT"}
    summary = {
        "schema_version": "1.0", "products": 6, "topics": 12,
        "workstreams": 72, "workstream_workers": args.workstream_workers,
        "topic_workers": args.topic_workers, "records_per_topic": args.count,
        "expected_records": args.count * 12, "seed": args.seed,
        "plan_status": "PASS" if plan.returncode == 0 else "FAIL",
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
