#!/usr/bin/env python3
"""Run PUI89's local, zero-cost, fail-closed real-media pipeline.

Stages: repository tests -> asset intake/quarantine -> approved CPU baseline
training + held-out inference/evaluation. No GitHub Actions, cloud GPU, paid
service, model-weight download, or automatic legal approval is used.
"""
from __future__ import annotations
import argparse, json, subprocess, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
PY=sys.executable

def run(label, command):
    print(f"\n=== {label} ===",flush=True)
    return subprocess.run(command,cwd=ROOT,check=False).returncode

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--stage",choices=("tests","intake","train","all"),default="all")
    p.add_argument("--intake-manifest",type=Path,default=Path("datasets/sources/internal_media_manifest.json"))
    p.add_argument("--quarantine",type=Path,default=Path("../PUI89-quarantine"))
    p.add_argument("--download-approved",action="store_true",help="Download only exact assets with valid PUI89 human-review records.")
    p.add_argument("--machine-labels",type=Path,help="CSV of traceable targets from the five approved automatic sources; no human labels or pseudo-labels.")
    p.add_argument("--rights",type=Path)
    p.add_argument("--approval",type=Path)
    p.add_argument("--model",type=Path,default=Path("../PUI89-artifacts/approved_real_image_baseline.joblib"))
    p.add_argument("--metrics",type=Path,default=Path("../PUI89-reports/approved_real_image_metrics.json"))
    p.add_argument("--topic-evaluation",type=Path,help="Optional JSON input for one topic evaluator; must be held-out TEST/EXTERNAL_TEST.")
    p.add_argument("--topic",choices=[f"P{i:02d}" for i in range(1,13)])
    p.add_argument("--topic-split",choices=("TEST","EXTERNAL_TEST"),default="TEST")
    p.add_argument("--topic-output",type=Path,default=Path("../PUI89-reports/topic_metrics.json"))
    a=p.parse_args()
    report={"pipeline":"PUI89_LOCAL_CPU_REAL_MEDIA","stages":{},"network_downloads_enabled":bool(a.download_approved),
            "github_actions_used":False,"cloud_gpu_used":False}
    if a.stage in ("tests","all"):
        suites=[("scripts",["-m","unittest","discover","-s","scripts","-p","test_*.py"]),
                ("training",["-m","unittest","discover","-s","tools/training","-p","test_*.py"]),
                ("shared_ai_core",["-m","unittest","discover","-s","tools/shared_ai_core","-p","test_*.py"])]
        for name,args in suites:
            code=run("TESTS "+name,[PY,*args])
            report["stages"]["tests_"+name]={"exit_code":code,"status":"PASS" if code==0 else "FAIL"}
            if code!=0:
                print(json.dumps(report,indent=2)); return code
    if a.stage in ("intake","all"):
        cmd=[PY,"scripts/internal_media_intake.py","--manifest",str(a.intake_manifest),
             "--out",str(a.quarantine)]
        if a.download_approved: cmd.append("--download-approved")
        code=run("INTAKE / QUARANTINE",cmd)
        report["stages"]["intake"]={"exit_code":code,"status":"COMPLETED" if code==0 else "FAIL"}
        if code!=0: print(json.dumps(report,indent=2)); return code
    if a.stage in ("train","all"):
        if not all((a.machine_labels,a.rights,a.approval)):
            report["stages"]["training"]={"status":"BLOCKED","reason":"Provide a machine-label manifest from the five approved sources, rights JSONL, and Founder approval JSON. Human annotations and pseudo-labels are prohibited."}
            if a.stage=="train": print(json.dumps(report,indent=2)); return 2
        else:
            cmd=[PY,"tools/training/train_approved_real_image_baseline.py",
                 "--machine-labels",str(a.machine_labels),"--rights",str(a.rights),
                 "--approval",str(a.approval),"--model",str(a.model),"--metrics",str(a.metrics)]
            code=run("CPU TRAIN + HELD-OUT INFERENCE + EVALUATION",cmd)
            report["stages"]["training_inference_evaluation"]={"exit_code":code,"status":"COMPLETED" if code==0 else "BLOCKED"}
            if code!=0: print(json.dumps(report,indent=2)); return code
    if a.topic_evaluation:
        if not a.topic:
            p.error("--topic is required with --topic-evaluation")
        cmd=[PY,"tools/shared_ai_core/evaluate_topic_predictions.py","--topic",a.topic,
             "--split",a.topic_split,"--input",str(a.topic_evaluation),"--output",str(a.topic_output)]
        code=run("TOPIC HELD-OUT EVALUATION "+a.topic,cmd)
        report["stages"]["topic_evaluation"]={"exit_code":code,"status":"COMPLETED" if code==0 else "BLOCKED"}
        if code!=0: print(json.dumps(report,indent=2)); return code
    report["status"]="PIPELINE_STAGES_FINISHED_WITH_GATES_ENFORCED"
    print("\n=== PIPELINE REPORT ===")
    print(json.dumps(report,indent=2,ensure_ascii=False))
    return 0
if __name__=="__main__": raise SystemExit(main())
