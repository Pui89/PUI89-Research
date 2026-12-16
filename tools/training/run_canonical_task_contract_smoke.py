#!/usr/bin/env python3
"""Metadata-only smoke check for the 12 canonical PUI89 task contracts.

This does not generate datasets, train models, compute performance metrics or
authorize training. It verifies only that each topic has a complete, fail-closed
task contract in task_registry.py.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
try:
    from tools.training.task_registry import TASKS
except ModuleNotFoundError:
    from task_registry import TASKS

REQUIRED_FIELDS=("topic_id","product_id","canonical_title","task_type",
                 "required_modalities","primary_metrics","output_fields",
                 "ground_truth_source","candidate_baseline_family")

def run_smoke():
    results=[]; failures=[]
    for topic_id,task in sorted(TASKS.items()):
        missing=[name for name in REQUIRED_FIELDS if not getattr(task,name,None)]
        if task.training_authorized or task.human_annotation_allowed or task.pseudo_labels_allowed:
            missing.append("unsafe_default_policy")
        if task.adapter_status!="NOT_IMPLEMENTED":
            missing.append("unexpected_adapter_status")
        status="CONTRACT_PRESENT" if not missing else "CONTRACT_INVALID"
        results.append({
            "topic_id":topic_id,"product_id":task.product_id,
            "task_type":task.task_type,"required_modalities":list(task.required_modalities),
            "ground_truth_source":task.ground_truth_source,
            "candidate_baseline_family":task.candidate_baseline_family,
            "adapter_status":task.adapter_status,"status":status,"errors":missing
        })
        if missing: failures.append(f"{topic_id}:{','.join(missing)}")
    return {
        "report_type":"CANONICAL_TASK_CONTRACT_SMOKE_NOT_TRAINING",
        "registry_topics":len(TASKS),
        "topics_passed":sum(x["status"]=="CONTRACT_PRESENT" for x in results),
        "topics_failed":sum(x["status"]!="CONTRACT_PRESENT" for x in results),
        "results":results,"failures":failures,
        "training_started":False,"training_authorized":False,
        "limitations":[
            "Metadata and contract completeness only; no dataset generation or model training.",
            "No task-specific model adapters are implemented.",
            "No dataset rights, ground-truth physics, research novelty or product safety is validated."
        ]
    }

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args(argv)
    report=run_smoke()
    rendered=json.dumps(report,ensure_ascii=False,indent=2,sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        with args.output.open("x",encoding="utf-8") as handle: handle.write(rendered+"\n")
    print(rendered)
    return 0 if report["topics_failed"]==0 and report["topics_passed"]==report["registry_topics"] else 1

if __name__=="__main__":
    raise SystemExit(main())
