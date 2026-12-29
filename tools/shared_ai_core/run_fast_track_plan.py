"""Emit a deterministic, fail-closed execution plan for all 72 PUI89 workstreams.

This command plans screening only. It never downloads data, approves rights, renders,
trains, or validates a physical product.
"""
from __future__ import annotations

import argparse
import json
import os
import tempfile
import sys
from pathlib import Path

from tools.shared_ai_core.fast_track_coordinator import build_execution_blueprint

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
DEFAULT_PORTFOLIO = ROOT / "tools" / "shared_ai_core" / "portfolio_12x6.json"


def build_plan(portfolio_path: Path, workers: int) -> dict:
    if not 1 <= workers <= 72:
        raise ValueError("workers must be between 1 and 72")
    portfolio = json.loads(portfolio_path.read_text(encoding="utf-8"))
    plan = build_execution_blueprint(portfolio, max_workers=workers)
    plan["execution_mode"] = "PLAN_ONLY"
    plan["requested_workers"] = workers
    plan["workstream_execution_started"] = False
    plan["dataset_download_started"] = False
    plan["model_training_started"] = False
    plan["evidence_status"] = "PLAN_GENERATED_NOT_EXECUTED"
    return plan


def write_json_atomic(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(payload, stream, ensure_ascii=False, indent=2, sort_keys=True)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, path)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--portfolio", type=Path, default=DEFAULT_PORTFOLIO)
    parser.add_argument("--output", type=Path, default=Path("runs/pui89_fast_track/plan.json"))
    parser.add_argument("--workers", type=int, default=min(12, os.cpu_count() or 1))
    args = parser.parse_args()
    try:
        plan = build_plan(args.portfolio, args.workers)
        write_json_atomic(args.output, plan)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    print(json.dumps({
        "status": "PLAN_GENERATED_NOT_EXECUTED",
        "products": plan["products"],
        "topics": plan["topics"],
        "workstreams": plan["workstreams"],
        "workers": plan["requested_workers"],
        "lanes": plan["lanes"],
        "output": str(args.output),
        "dataset_download_started": False,
        "model_training_started": False,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
