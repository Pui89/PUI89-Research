"""CLI for zero-cost deterministic Section 1 candidate-sensor experiments."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .section1_sensor_experiments import (
    analyze_experiment_portfolio,
    audit_experiment_portfolio,
    run_portfolio_experiments,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=100)
    parser.add_argument("--seed", type=int, default=8901)
    parser.add_argument("--noise-scale", type=float, default=1.0)
    parser.add_argument("--dropout-rate", type=float, default=0.0)
    parser.add_argument("--max-workers", type=int, default=12)
    parser.add_argument("--output", type=Path, default=Path("section1_sensor_experiments"))
    args = parser.parse_args()
    result = run_portfolio_experiments(args.samples, args.seed, args.noise_scale, args.dropout_rate, args.max_workers)
    analysis = analyze_experiment_portfolio(result)
    audit = audit_experiment_portfolio(result)
    args.output.mkdir(parents=True, exist_ok=True)
    for name, payload in (("experiments.json", result), ("analysis.json", analysis), ("audit.json", audit)):
        (args.output / name).write_text(
            json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n",
            encoding="utf-8",
        )
    print(json.dumps({
        "audit_status": audit["status"],
        "products_checked": audit["products_checked"],
        "topics_checked": audit["topics_checked"],
        "matrix_cells_checked": audit["matrix_cells_checked"],
        "workstream_count": result["workstream_count"],
        "records_checked": audit["records_checked"],
        "output": str(args.output),
        "evidence_status": "SYNTHETIC_PROXY_ONLY_NOT_PHYSICALLY_VALIDATED",
    }, indent=2))
    return 0 if audit["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
