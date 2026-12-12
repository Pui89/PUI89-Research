#!/usr/bin/env python3
"""Evaluate one PUI89 topic using held-out TEST/EXTERNAL_TEST predictions only."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from tools.shared_ai_core.task_evaluators import evaluate

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--topic",required=True,choices=[f"P{i:02d}" for i in range(1,13)])
    p.add_argument("--split",required=True,choices=["TEST","EXTERNAL_TEST"])
    p.add_argument("--input",required=True,type=Path,help="JSON file containing a non-empty rows array")
    p.add_argument("--output",required=True,type=Path)
    a=p.parse_args()
    try:
        data=json.loads(a.input.read_text(encoding="utf-8"))
        if not isinstance(data,dict) or data.get("split")!=a.split or not isinstance(data.get("rows"),list):
            raise ValueError("input must contain the declared held-out split and rows array")
        result=evaluate(a.topic,a.split,data["rows"])
        result["source_input"]=str(a.input)
        a.output.parent.mkdir(parents=True,exist_ok=True)
        with a.output.open("x",encoding="utf-8") as f: f.write(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
        print(json.dumps(result,indent=2,ensure_ascii=False))
        return 0
    except Exception as exc:
        print(json.dumps({"status":"BLOCKED","error":f"{type(exc).__name__}:{exc}"}),file=sys.stderr)
        return 2
if __name__=="__main__": raise SystemExit(main())
