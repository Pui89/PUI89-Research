from pathlib import Path
import json,pytest
from pui89_core.physics_simulator import simulate_physics_sequence

@pytest.mark.parametrize("topic",["C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02"])
def test_deterministic_policy_safe_sequences(tmp_path,topic):
    a=simulate_physics_sequence(topic,5,89,.02,4,tmp_path/"a")
    b=simulate_physics_sequence(topic,5,89,.02,4,tmp_path/"b")
    assert a["manifest_sha256"]==b["manifest_sha256"] and a["training_authorized"] is False
    root=Path(a["output_dir"]); rows=[json.loads(x) for x in (root/"physics_states.jsonl").read_text().splitlines()]
    manifest=json.loads((root/"manifest.json").read_text())
    assert len(rows)==5 and manifest["human_annotation"] is False and manifest["pseudo_labels"] is False
    assert all(r["data_class"]=="SYNTHETIC" and r["ground_truth"]["ai_prediction_used_as_ground_truth"] is False for r in rows)
    assert all(r["ground_truth"]["source"] == "deterministic_semi_implicit_euler_dynamics_and_contact_rule" for r in rows)
    assert all(r["assumptions"]["mass_kg"] > 0 and r["assumptions"]["friction_coefficient"] > 0 for r in rows)
    assert all(len(r["state"]["position_xy_m"]) == 2 and len(r["state"]["velocity_xy_mps"]) == 2 for r in rows)
    assert manifest["training_authorized"] is False

def test_finite_state_with_small_timestep(tmp_path):
    r=simulate_physics_sequence("M02",4,123,.01,8,tmp_path)
    rows=[json.loads(x) for x in (Path(r["output_dir"])/"physics_states.jsonl").read_text().splitlines()]
    assert all(abs(v)<1e9 for row in rows for v in row["state"]["position_xy_m"]+row["state"]["velocity_xy_mps"])

@pytest.mark.parametrize("kw", [{"dt_s":0.0},{"dt_s":.5},{"substeps":0},{"substeps":21}])
def test_invalid_solver_settings_rejected(tmp_path,kw):
    with pytest.raises(ValueError): simulate_physics_sequence("S01",3,89,out_dir=tmp_path,**kw)
