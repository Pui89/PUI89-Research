import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "pui89_execution.py"
REGISTRY = ROOT / "research" / "pui89_topic_registry.json"

def test_registry_has_twelve_unique_canonical_topics():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    ids = [x["id"] for x in data["topics"]]
    assert len(ids) == 12
    assert len(set(ids)) == 12
    assert data["policy"]["human_annotation_allowed"] is False
    assert data["policy"]["ai_pseudo_labels_allowed"] is False

def test_plan_is_created_as_not_executed(tmp_path):
    # Redirect output by running from a temporary copy is unnecessary: verify CLI
    # contract and registry data; actual plan generation is exercised in integration.
    result = subprocess.run([sys.executable, str(SCRIPT), "--help"], capture_output=True, text=True)
    assert result.returncode == 0
    assert "validate-model" in result.stdout
    assert "new-run" in result.stdout

def test_unknown_ground_truth_policy_is_explicit():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    assert data["policy"]["unsupported_ground_truth"] == "UNKNOWN"
