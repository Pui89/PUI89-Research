import json
from pathlib import Path

REGISTRY = Path(__file__).parents[1] / "intake_registry.json"

def test_intake_registry_covers_six_products_and_twelve_workstreams():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    assert len(data["products"]) == 6
    assert len(data["workstream_status"]) == 12
    assert {w["workstream_id"] for w in data["workstream_status"]} == {
        f"T{i:02d}" for i in range(1, 13)
    }
    assert all(len(p["workstreams"]) == 2 for p in data["products"])

def test_no_dataset_is_marked_training_approved_at_intake():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    assert all(d["training_status"] == "NOT_APPROVED" for d in data["datasets"])
    assert all(d["quarantine_status"] == "NOT_DOWNLOADED" for d in data["datasets"])

def test_simulation_is_not_real_world_evidence():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    tartan = next(d for d in data["datasets"] if d["dataset_id"] == "TARTANGROUND_VOXEL51")
    assert tartan["real_world"] is False
