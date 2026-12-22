#!/usr/bin/env python3
"""Audit a generated PUI89 topic JSONL file for topic-specific GT consistency."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pui89_core.synthetic_semantics import validate_semantic_records

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsonl", type=Path, help="one-topic JSONL file from generate_topic_records")
    args = parser.parse_args()
    rows = []
    with args.jsonl.open("r", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as exc:
                print(json.dumps({"status":"FAIL","line":line_number,"error":str(exc)}), file=sys.stderr)
                return 2
    report = validate_semantic_records(rows)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["status"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
