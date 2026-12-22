"""CLI for Section 1 robustness and independent-GT diagnostics."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .section1_validation import run_section1_validation_suite


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=100)
    parser.add_argument("--seed", type=int, default=8901)
    parser.add_argument("--max-workers", type=int, default=12)
    parser.add_argument("--output", type=Path, default=Path("section1_validation"))
    args = parser.parse_args()
    result = run_section1_validation_suite(
        samples=args.samples, seed=args.seed, max_workers=args.max_workers)
    args.output.mkdir(parents=True, exist_ok=True)
    output_file = args.output / "validation_suite.json"
    output_file.write_text(
        json.dumps(result, indent=2, sort_keys=True, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "status": result["status"],
        "output": str(output_file),
        "topics": result["ground_truth_invariance"]["topics_checked"],
        "stress_conditions": result["robustness_sweep"]["condition_count"],
    }, indent=2))
    if result["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
