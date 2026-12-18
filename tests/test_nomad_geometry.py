import json
import pytest

from pui89_core.nomad_geometry import (
    SCENARIOS, build_scenario, generate_dataset, simulate_scenario,
)


@pytest.mark.parametrize("scenario", SCENARIOS)
def test_all_scenarios_are_deterministic_and_synthetic(scenario):
    first = simulate_scenario(scenario)
    second = simulate_scenario(scenario)
    assert first["scenario_sha256"] == second["scenario_sha256"]
    assert first["data_class"] == "SYNTHETIC"
    assert first["ground_truth_policy"]["human_annotation"] is False
    assert first["ground_truth_policy"]["pseudo_labels"] is False
    assert first["ground_truth_policy"]["ai_predictions_used_as_ground_truth"] is False
    assert all(v["hazard_decision"] == "UNKNOWN" for v in first["sectors"].values())


def test_camera_shutter_and_power_cut_disable_camera_observations():
    shutter = simulate_scenario("camera_shutter_closed")
    power = simulate_scenario("camera_power_cut")
    for result in (shutter, power):
        cameras = [s for s in result["sensor_states"] if s["kind"] == "camera"]
        assert cameras and all(not s["available"] for s in cameras)
    assert any(s["available"] for s in shutter["sensor_states"] if s["kind"] == "proximity")


def test_correlated_failure_can_leave_no_eligible_sensors():
    result = simulate_scenario("correlated_power_failure")
    assert not any(s["available"] for s in result["sensor_states"])
    assert all(v["observability"] == "NOT_OBSERVABLE" for v in result["sectors"].values())


def test_occlusion_reduces_front_coverage():
    baseline = simulate_scenario("healthy")
    blocked = simulate_scenario("occluded_front")
    assert blocked["sectors"]["FRONT"]["coverage_fraction"] < baseline["sectors"]["FRONT"]["coverage_fraction"]


def test_hazard_ground_truth_is_geometry_only_and_not_a_model_decision():
    result = simulate_scenario("healthy")
    assert result["sectors"]["FRONT"]["hazard_ground_truth"]["present"] is True
    assert result["sectors"]["FRONT"]["hazard_decision"] == "UNKNOWN"
    assert result["sectors"]["LEFT"]["hazard_ground_truth"]["present"] is True


def test_dataset_manifest_hash_and_record_count(tmp_path):
    result = generate_dataset(tmp_path)
    rows = [json.loads(line) for line in (tmp_path / "nomad_n02_geometry.jsonl").read_text().splitlines()]
    manifest = json.loads((tmp_path / "manifest.json").read_text())
    assert result["record_count"] == len(SCENARIOS) == len(rows)
    assert manifest["training_authorized"] is False
    assert manifest["physical_validation"] is False


@pytest.mark.parametrize("kwargs", [
    {"radius_m": 0}, {"radial_steps": 0}, {"angular_steps": 3},
    {"coverage_threshold": 0}, {"coverage_threshold": 1.1},
])
def test_invalid_configuration_rejected(kwargs):
    with pytest.raises(ValueError):
        simulate_scenario("healthy", **kwargs)


def test_unknown_scenario_rejected():
    with pytest.raises(ValueError):
        build_scenario("invented")
