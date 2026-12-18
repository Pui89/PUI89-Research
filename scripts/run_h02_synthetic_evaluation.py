"""Run the H02 synthetic evaluation offline and write an auditable report.

Example:
    PYTHONPATH=src python scripts/run_h02_synthetic_evaluation.py --repeats 100 --seed 89 --out artifacts/h02
No network, external model, dataset, or paid service is used.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from pui89_core.h02_simulator import generate_scenarios
from pui89_core.h02_evaluation import evaluate_records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repeats", type=int, default=10)
    parser.add_argument("--seed", type=int, default=89)
    parser.add_argument("--out", default="artifacts/h02")
    args = parser.parse_args()
    if args.repeats < 1:
        parser.error("--repeats must be >= 1")

    output = Path(args.out)
    output.mkdir(parents=True, exist_ok=True)
    records = generate_scenarios(seed=args.seed, repeats=args.repeats)
    result = evaluate_records(records)

    dataset_path = output / "synthetic_records.jsonl"
    with dataset_path.open("w", encoding="utf-8", newline="\n") as stream:
        for record in records:
            stream.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")

    report_path = output / "evaluation_report.json"
    report = {
        "study": "PUI89 AI HOME H02 synthetic-only pipeline smoke evaluation",
        "seed": args.seed,
        "repeats_per_scenario": args.repeats,
        "dataset_file": dataset_path.name,
        "summary": result["summary"],
        "limitations": [
            "Synthetic scenario states are the only ground-truth source.",
            "Thresholds are illustrative and are not calibrated alarm limits.",
            "This is not a trained AI model or a physical sensor experiment.",
            "Metrics are not evidence of real-world safety or product readiness.",
            "UNKNOWN is counted separately and is not silently treated as correct.",
        ],
    }
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n",
                           encoding="utf-8")
    print(json.dumps({
        "dataset": str(dataset_path),
        "report": str(report_path),
        "summary": result["summary"],
        "status": "SYNTHETIC_PIPELINE_EXECUTED_NOT_REAL_WORLD_VALIDATED",
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
