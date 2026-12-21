import copy
import pytest

from pui89_core.frozen_protocol import build_frozen_experiment_manifest


def _rows():
    return [
        {"record_id": f"r{g}-{i}", "topic_code": "N02", "sequence_id": f"trajectory-{g}",
         "inputs": {"temperature": g + i}, "ground_truth": {"value": g}}
        for g in range(20) for i in range(2 + g % 3)
    ]


def test_manifest_is_reproducible_and_hashes_dataset():
    rows = _rows()
    a = build_frozen_experiment_manifest(rows, seed=89)
    b = build_frozen_experiment_manifest(rows, seed=89)
    assert a == b
    assert len(a["dataset_sha256"]) == 64
    assert a["split_leakage_check"] == "PASS"
    assert a["training_authorized"] is False
    assert a["hyperparameter_selection_authorized"] is False


def test_no_group_or_record_crosses_partitions():
    result = build_frozen_experiment_manifest(_rows())
    partitions = ("train", "validation", "test")
    for i, left in enumerate(partitions):
        for right in partitions[i + 1:]:
            assert set(result["partition_group_ids"][left]).isdisjoint(
                result["partition_group_ids"][right])
            assert set(result["partition_record_ids"][left]).isdisjoint(
                result["partition_record_ids"][right])
    all_ids = [x for p in partitions for x in result["partition_record_ids"][p]]
    assert len(all_ids) == len(set(all_ids)) == len(_rows())


def test_dataset_change_changes_fingerprint():
    rows = _rows()
    first = build_frozen_experiment_manifest(rows)
    changed = copy.deepcopy(rows)
    changed[0]["inputs"]["temperature"] += 0.01
    second = build_frozen_experiment_manifest(changed)
    assert first["dataset_sha256"] != second["dataset_sha256"]


def test_seed_changes_split_but_not_dataset_fingerprint():
    rows = _rows()
    a = build_frozen_experiment_manifest(rows, seed=89)
    b = build_frozen_experiment_manifest(rows, seed=90)
    assert a["dataset_sha256"] == b["dataset_sha256"]
    assert a["partition_group_ids"] != b["partition_group_ids"]


@pytest.mark.parametrize("fractions", [
    (0.8, 0.1), (0.8, 0.1, 0.2), (0, 0.5, 0.5),
    (float("nan"), 0.2, 0.8), (True, 0.2, 0.8),
])
def test_invalid_fractions_are_rejected(fractions):
    with pytest.raises(ValueError):
        build_frozen_experiment_manifest(_rows(), fractions=fractions)


def test_rejects_duplicate_ids_mixed_topics_and_too_few_groups():
    rows = _rows()
    duplicate = copy.deepcopy(rows)
    duplicate[1]["record_id"] = duplicate[0]["record_id"]
    with pytest.raises(ValueError):
        build_frozen_experiment_manifest(duplicate)
    mixed = copy.deepcopy(rows)
    mixed[-1]["topic_code"] = "C01"
    with pytest.raises(ValueError):
        build_frozen_experiment_manifest(mixed)
    few = [{"record_id": str(i), "topic_code": "N02", "sequence_id": "only"}
           for i in range(5)]
    with pytest.raises(ValueError):
        build_frozen_experiment_manifest(few)
