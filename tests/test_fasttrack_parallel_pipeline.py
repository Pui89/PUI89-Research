import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RUNNER=ROOT/"research_tools"/"run_q1_fasttrack_parallel.py"

def test_parallel_generation_and_audit_all_topics(tmp_path):
    out=tmp_path/"dataset"
    p=subprocess.run([sys.executable,str(RUNNER),"--output-dir",str(out),
        "--count","120","--workers","3","--seed","8901"],
        cwd=ROOT,capture_output=True,text=True,check=False)
    assert p.returncode==0,p.stdout+p.stderr
    result=json.loads(p.stdout)
    assert result["topic_lanes"]==12 and result["total_records"]==1440
    assert [s["status"] for s in result["stages"]]==["PASS","PASS","NOT_AUTHORIZED"]
    manifest=json.loads((out/"manifest.json").read_text(encoding="utf-8"))
    assert manifest["topic_count"]==12 and manifest["parallel_workers"]==3
    audit=json.loads((out/"audit_report.json").read_text(encoding="utf-8"))
    assert audit["status"]=="PASS" and audit["records_audited"]==1440

def test_parallel_classical_baseline_requires_explicit_authorization(tmp_path):
    out=tmp_path/"dataset"
    p=subprocess.run([sys.executable,str(RUNNER),"--output-dir",str(out),
        "--count","120","--workers","3","--authorize-synthetic-baseline"],
        cwd=ROOT,capture_output=True,text=True,check=False)
    assert p.returncode==0,p.stdout+p.stderr
    report=json.loads((out/"integrated_baseline_report.json").read_text(encoding="utf-8"))
    assert report["topic_count"]==12 and report["execution"]=="parallel_per_topic"
    assert report["physical_validated"] is False

def test_runner_never_overwrites_existing_evidence(tmp_path):
    out=tmp_path/"dataset";out.mkdir()
    marker=out/"keep.txt";marker.write_text("keep",encoding="utf-8")
    p=subprocess.run([sys.executable,str(RUNNER),"--output-dir",str(out),
        "--count","120","--workers","2"],cwd=ROOT,capture_output=True,text=True)
    assert p.returncode==2 and marker.read_text(encoding="utf-8")=="keep"
