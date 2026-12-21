import json

import pytest

from pui89_core.section1_temporal_trajectories import (
    canonical_temporal_jsonl,
    generate_temporal_trajectories,
    temporal_dataset_manifest,
    validate_temporal_trajectories,
)


@pytest.mark.parametrize("topic,count", [("N01", 8), ("N02", 8)])
def test_temporal_trajectories_are_correlated_and_auditable(topic, count):
    rows = generate_temporal_trajectories(topic, count=count, seed=89)
    audit = validate_temporal_trajectories(rows)
    assert audit["status"] == "PASS"
    assert audit["records_checked"] == count
    assert len({row["trajectory_id"] for row in rows}) == count
    manifest = temporal_dataset_manifest(rows)
    assert manifest["trajectory_count"] == count
    assert manifest["training_authorized"] is False
    assert manifest["experiments_executed"] is False
    assert canonical_temporal_jsonl(rows) == canonical_temporal_jsonl(
        generate_temporal_trajectories(topic, count=count, seed=89)
    )


def test_temporal_generator_rejects_unsupported_topics_and_bad_counts():
    with pytest.raises(ValueError):
        generate_temporal_trajectories("C01", count=3)
    with pytest.raises(ValueError):
        generate_temporal_trajectories("N01", count=2)


def test_n01_contact_ground_truth_matches_impulse():
    row = generate_temporal_trajectories("N01", count=3, seed=7)[0]
    assert all(contact == (impulse > 0)
               for contact, impulse in zip(row["inputs"]["contact_event_observed"],
                                           row["inputs"]["contact_impulse_ns_observed"]))


def test_n02_faulted_trajectory_abstains():
    # Search a bounded deterministic seed range for a simulator-injected fault/stale case.
    rows = [generate_temporal_trajectories("N02", count=1, seed=seed)[0] for seed in range(100)]
    faulted = [row for row in rows if row["ground_truth"]["status"] == "UNKNOWN"]
    assert faulted
    assert all(row["ground_truth"]["degradation_state"] is None for row in faulted)
