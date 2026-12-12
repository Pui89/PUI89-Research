import json
from pathlib import Path

from tools.training.intake_registry_validator import validate_registry

REGISTRY = Path(__file__).parents[1] / "intake_registry.json"


def load_registry():
    return json.loads(REGISTRY.read_text(encoding="utf-8"))


def test_intake_registry_covers_six_products_and_twelve_workstreams():
    data = load_registry()
    assert len(data["products"]) == 6
    assert len(data["workstream_status"]) == 12
    assert {w["workstream_id"] for w in data["workstream_status"]} == {
        f"T{i:02d}" for i in range(1, 13)
    }
    assert all(len(p["workstreams"]) == 2 for p in data["products"])
    assert validate_registry(data) == []


def test_no_dataset_is_marked_training_approved_at_intake():
    data = load_registry()
    assert all(d["training_status"] == "NOT_APPROVED" for d in data["datasets"])
    assert all(d["quarantine_status"] == "NOT_DOWNLOADED" for d in data["datasets"])


def test_simulation_is_not_real_world_evidence():
    data = load_registry()
    tartan = next(d for d in data["datasets"] if d["dataset_id"] == "TARTANGROUND_VOXEL51")
    assert tartan["real_world"] is False


def test_validator_rejects_duplicate_or_missing_workstream_mapping():
    data = load_registry()
    data["products"][0]["workstreams"] = ["T01", "T01"]
    assert any("exactly two unique" in e for e in validate_registry(data))


def test_validator_rejects_unknown_dataset_workstream():
    data = load_registry()
    data["datasets"][0]["intended_workstreams"].append("T99")
    assert any("unknown workstreams" in e for e in validate_registry(data))


def test_validator_rejects_training_approval_before_quarantine():
    data = load_registry()
    data["datasets"][0]["training_status"] = "APPROVED"
    assert any("before quarantine" in e for e in validate_registry(data))
