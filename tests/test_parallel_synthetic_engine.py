import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "research_tools" / "parallel_synthetic_engine.py"

def test_generation_and_audit_all_topics(tmp_path):
    out=tmp_path/"synthetic"
    run=subprocess.run([sys.executable,str(SCRIPT),"generate","--scenarios","30","--variants","2","--seed","89","--output-dir",str(out)],capture_output=True,text=True)
    assert run.returncode==0, run.stderr
    manifest=json.loads((out/"manifest.json").read_text())
    assert len(manifest["topics"])==12
    assert manifest["total_records"]==12*30*2
    audit=subprocess.run([sys.executable,str(SCRIPT),"audit","--dataset-dir",str(out)],capture_output=True,text=True)
    assert audit.returncode==0, audit.stdout+audit.stderr
    assert json.loads(audit.stdout)["status"]=="PASS"

def test_generation_is_deterministic(tmp_path):
    a=tmp_path/"a"; b=tmp_path/"b"
    for out in (a,b):
        r=subprocess.run([sys.executable,str(SCRIPT),"generate","--scenarios","20","--variants","1","--seed","123","--output-dir",str(out)],capture_output=True,text=True)
        assert r.returncode==0, r.stderr
    ma=json.loads((a/"manifest.json").read_text()); mb=json.loads((b/"manifest.json").read_text())
    for topic in ma["topics"]:
        assert ma["topics"][topic]["sha256"]==mb["topics"][topic]["sha256"]

def test_splits_are_grouped_not_sample_randomized(tmp_path):
    out=tmp_path/"data"
    subprocess.run([sys.executable,str(SCRIPT),"generate","--scenarios","20","--variants","3","--output-dir",str(out)],check=True,capture_output=True,text=True)
    for p in out.glob("*.jsonl"):
        groups={}
        for line in p.read_text().splitlines():
            row=json.loads(line); groups.setdefault(row["scenario_group_id"],set()).add(row["split"])
        assert all(len(s)==1 for s in groups.values())
