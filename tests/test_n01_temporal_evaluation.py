import pytest
from pui89_core.section1_temporal_trajectories import generate_n01_trajectory
from research_tools.evaluate_n01_trajectory_baselines import _features, run


def test_n01_feature_extractor_uses_observable_inputs_only():
    row=generate_n01_trajectory(89,1)
    values=_features(row)
    assert values and all(isinstance(v,float) for v in values.values())
    assert not any("event_type" in k or "ground_truth" in k for k in values)


def test_n01_experiment_requires_explicit_synthetic_authorization(tmp_path):
    with pytest.raises(PermissionError):
        run(tmp_path/"report.json",300,[8901]*10,False)


def test_n01_experiment_requires_ten_unique_seeds(tmp_path):
    with pytest.raises(ValueError):
        run(tmp_path/"report.json",300,[8901]*9,True)
