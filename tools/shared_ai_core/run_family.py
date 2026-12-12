#!/usr/bin/env python3
"""Run one Shared AI Core family validator/evaluator on a JSON payload."""
import argparse, json, sys
from pathlib import Path
from pipeline_families import run_family

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--family",required=True,choices=("PF-01","PF-02","PF-03","PF-04","PF-05","PF-06"))
    parser.add_argument("--input",required=True,type=Path)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    try:
        result=run_family(args.family,json.loads(args.input.read_text(encoding="utf-8")))
        rendered=json.dumps(result,indent=2,ensure_ascii=False)
        if args.output:
            args.output.parent.mkdir(parents=True,exist_ok=True)
            with args.output.open("x",encoding="utf-8") as f: f.write(rendered+"\n")
        print(rendered); return 0
    except (OSError,ValueError,json.JSONDecodeError) as exc:
        print(json.dumps({"status":"BLOCKED","error":str(exc)}),file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
