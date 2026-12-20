import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "research_tools" / "pui89_parallel_portfolio.py"

def test_portfolio_generates_six_product_twelve_topic_plan(tmp_path):
    output = tmp_path / "parallel_plan.json"
    result = subprocess.run([sys.executable, str(RUNNER), "--output", str(output)],
                            cwd=ROOT, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    summary = json.loads(result.stdout)
    assert summary["products"] == 6
    assert summary["topics"] == 12
    plan = json.loads(output.read_text(encoding="utf-8"))
    assert len(plan["topic_work_packages"]) == 12
    assert len(plan["products"]) == 6
    assert plan["plan_status"] == "PLANNED_NOT_EXECUTED"

def test_manifest_rejects_topic_owner_mismatch(tmp_path):
    manifest = json.loads((ROOT / "research" / "pui89_6_product_12_topic_portfolio.json").read_text(encoding="utf-8"))
    manifest["topics"][0]["product_id"] = "P6"
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(manifest), encoding="utf-8")
    result = subprocess.run([sys.executable, str(RUNNER), "--manifest", str(bad),
                             "--output", str(tmp_path / "should_not_exist.json")],
                            cwd=ROOT, capture_output=True, text=True)
    assert result.returncode == 2
    assert "ownership mismatch" in result.stdout
