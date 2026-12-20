import json, subprocess, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
GEN=ROOT/"research_tools"/"parallel_synthetic_engine.py"
BASE=ROOT/"research_tools"/"synthetic_centroid_baseline.py"

def test_centroid_baseline_runs_on_generated_synthetic_data(tmp_path):
    data=tmp_path/"data"; out=tmp_path/"benchmark.json"
    g=subprocess.run([sys.executable,str(GEN),"generate","--scenarios","50","--variants","2","--seed","8901","--output-dir",str(data)],capture_output=True,text=True)
    assert g.returncode==0,g.stderr
    b=subprocess.run([sys.executable,str(BASE),"--dataset-dir",str(data),"--output",str(out)],capture_output=True,text=True)
    assert b.returncode==0,b.stdout+b.stderr
    result=json.loads(out.read_text())
    assert result["status"]=="COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY"
    assert len(result["topics"])==12
    assert all(0<=v["accuracy"]<=1 for v in result["topics"].values())
