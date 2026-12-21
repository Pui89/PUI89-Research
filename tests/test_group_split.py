import pytest
from pui89_core.group_split import build_group_split

def _rows():
    return [{"record_id": f"r{g}-{i}", "topic_code": "V01", "sequence_id": f"scene-{g}"}
            for g in range(12) for i in range(3)]

def test_group_split_is_deterministic_and_keeps_groups_intact():
    rows = _rows()
    a = build_group_split(rows, seed=17, test_fraction=0.25)
    assert a == build_group_split(rows, seed=17, test_fraction=0.25)
    assert a["group_overlap_count"] == 0
    assert set(a["train_group_ids"]).isdisjoint(a["test_group_ids"])
    test_ids = set(a["test_record_ids"])
    for group in {r["sequence_id"] for r in rows}:
        destinations = {r["record_id"] in test_ids for r in rows if r["sequence_id"] == group}
        assert len(destinations) == 1

def test_group_split_seed_changes_assignment():
    assert build_group_split(_rows(), seed=17)["test_group_ids"] != build_group_split(_rows(), seed=18)["test_group_ids"]

@pytest.mark.parametrize("kwargs", [
    {"seed": True}, {"test_fraction": float("nan")},
    {"test_fraction": float("inf")}, {"test_fraction": 0.01},
    {"test_fraction": 0.9},
])
def test_group_split_rejects_invalid_parameters(kwargs):
    with pytest.raises(ValueError):
        build_group_split(_rows(), **kwargs)

def test_group_split_rejects_empty_mixed_topic_and_single_group():
    with pytest.raises(ValueError):
        build_group_split([])
    mixed = _rows()
    mixed[-1]["topic_code"] = "C01"
    with pytest.raises(ValueError):
        build_group_split(mixed)
    with pytest.raises(ValueError):
        build_group_split([
            {"record_id": "a", "topic_code": "V01", "sequence_id": "only"},
            {"record_id": "b", "topic_code": "V01", "sequence_id": "only"},
        ])
