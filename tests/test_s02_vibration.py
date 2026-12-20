from pui89_core.s02_vibration import generate_s02_dataset, generate_s02_episode


def test_s02_episode_is_deterministic_and_source_components_reconstruct_signal():
    a = generate_s02_episode(8901, 4, robot_fault="actuator_imbalance", terrain_type="step")
    b = generate_s02_episode(8901, 4, robot_fault="actuator_imbalance", terrain_type="step")
    assert a == b
    inputs = a["inputs"]
    latent = a["ground_truth"]["simulator_latent_truth_audit_only"]
    measured = inputs["measured_base_vertical_acceleration_mps2"]
    reconstructed = [
        round(
            latent["gait_component_mps2"][i]
            + latent["terrain_component_mps2"][i]
            + latent["robot_anomaly_component_mps2"][i]
            + latent["sensor_noise_component_mps2"][i],
            7,
        )
        for i in range(len(measured))
    ]
    assert all(abs(a - b) <= 1e-6 for a, b in zip(measured, reconstructed))
    assert a["ground_truth"]["status"] == "KNOWN"


def test_s02_counterfactual_changes_terrain_source_not_robot_or_gait():
    flat = generate_s02_episode(
        12, 7, robot_fault="joint_friction_increase", terrain_type="flat"
    )["ground_truth"]["simulator_latent_truth_audit_only"]
    step = generate_s02_episode(
        12, 7, robot_fault="joint_friction_increase", terrain_type="step"
    )["ground_truth"]["simulator_latent_truth_audit_only"]
    assert flat["gait_component_mps2"] == step["gait_component_mps2"]
    assert flat["robot_anomaly_component_mps2"] == step["robot_anomaly_component_mps2"]
    assert flat["terrain_component_mps2"] != step["terrain_component_mps2"]


def test_s02_sensor_corruption_forces_unknown():
    for mode in ("bias", "drift", "dropout", "saturation"):
        row = generate_s02_episode(7, 3, sensor_fault=mode)
        assert row["ground_truth"]["status"] == "UNKNOWN"
        assert row["ground_truth"]["value"] is None
        assert row["inputs"]["sensor_quality_indicator"] == "DEGRADED"


def test_s02_model_inputs_do_not_expose_latent_source_components():
    row = generate_s02_episode(9, 1)
    assert "terrain_component_mps2" not in row["inputs"]
    assert "robot_anomaly_component_mps2" not in row["inputs"]
    assert row["inputs"]["robot_fault_type_provided_to_model"] is False
    assert row["inputs"]["terrain_source_components_provided_to_model"] is False


def test_s02_dataset_hash_and_family_splits_are_reproducible():
    a = generate_s02_dataset(120, 89)
    b = generate_s02_dataset(120, 89)
    assert a["sha256_jsonl"] == b["sha256_jsonl"]
    assert len(a["records"]) == 120
    assert a["training_authorized"] is False
    assignments = {}
    for row in a["records"]:
        family = row["episode_family_id"]
        assignments.setdefault(family, row["split"])
        assert assignments[family] == row["split"]
    assert any(row["ground_truth"]["status"] == "UNKNOWN" for row in a["records"])


def test_s02_rejects_invalid_parameters():
    import pytest

    with pytest.raises(ValueError):
        generate_s02_episode(1, 0, robot_fault="unknown")
    with pytest.raises(ValueError):
        generate_s02_episode(1, 0, sample_rate_hz=10)


def test_s02_counterfactual_variants_share_one_split_family():
    flat = generate_s02_episode(
        42, 11, robot_fault="actuator_imbalance", terrain_type="flat"
    )
    step = generate_s02_episode(
        42, 11, robot_fault="actuator_imbalance", terrain_type="step"
    )
    assert flat["episode_family_id"] == step["episode_family_id"]
    assert flat["counterfactual_pair_id"] == step["counterfactual_pair_id"]
    assert flat["episode_family_id"] == "S02-PAIR-42-000011"


def test_s02_distinct_episode_pairs_do_not_share_family_id():
    first = generate_s02_episode(42, 11)
    second = generate_s02_episode(42, 12)
    assert first["episode_family_id"] != second["episode_family_id"]


def test_s02_dataset_audit_passes_for_generated_dataset():
    from pui89_core.s02_vibration import audit_s02_dataset

    dataset = generate_s02_dataset(80, 123)
    report = audit_s02_dataset(dataset)
    assert report["status"] == "PASS"
    assert all(report["checks"].values())
    assert report["scientific_validity_established"] is False
    assert report["training_authorized"] is False


def test_s02_dataset_audit_detects_tampered_record_hash():
    from pui89_core.s02_vibration import audit_s02_dataset

    dataset = generate_s02_dataset(20, 123)
    dataset["records"][0]["inputs"]["measured_base_vertical_acceleration_mps2"][0] += 1
    report = audit_s02_dataset(dataset)
    assert report["status"] == "FAIL"
    assert report["checks"]["sha256_matches"] is False


def test_s02_dataset_audit_detects_counterfactual_family_split_leakage():
    from pui89_core.s02_vibration import audit_s02_dataset

    dataset = generate_s02_dataset(20, 123)
    family = dataset["records"][0]["episode_family_id"]
    dataset["records"][1]["episode_family_id"] = family
    dataset["records"][1]["split"] = (
        "test" if dataset["records"][0]["split"] != "test" else "train"
    )
    # The record mutation also invalidates the digest; the family check is
    # independently asserted so leakage cannot hide behind hash validation.
    report = audit_s02_dataset(dataset)
    assert report["checks"]["family_split_consistent"] is False
