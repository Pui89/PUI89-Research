from tools.training.train_infer_eval_cli import run_payload

def row(sample, split, group, target, vector):
    return {
        "sample_id":sample,"workstream_id":"coconut-topic-01","group_id":group,
        "split":split,"feature_vector":vector,"target":target,
        "commercial_training":True,"rights_review":"approved",
        "provenance_review":"verified","china_control_review":"pass",
        "privacy_review":"pass","control_country":"United States",
        "beneficial_owner_country":"United States","processing_country":"Germany",
    }

def payload():
    return {
        "workstream_id":"coconut-topic-01","mode":"classification","target_key":"target",
        "training_manifest":{"synthetic_only":True,"synthetic_data_only_approval":True,"files":[]},
        "rows":[
            row("a","train","g1","green",[0.0,0.0]),
            row("b","train","g2","ripe",[5.0,5.0]),
            row("c","validation","g3","green",[0.1,0.0]),
            row("d","validation","g4","ripe",[4.9,5.0]),
            row("e","test","g5","green",[0.2,0.0]),
            row("f","test","g6","ripe",[5.1,5.0]),
        ],
    }

def test_end_to_end_synthetic_cpu_train_infer_eval():
    result=run_payload(payload(),allow_synthetic=True)
    assert result["status"]=="COMPLETED_CPU_NUMERIC_FEATURE_BASELINE"
    assert result["heldout_test_metrics"]["accuracy"]==1.0
    assert len(result["test_predictions"])==2

def test_training_manifest_gate_fails_closed():
    data=payload()
    data["training_manifest"]={"synthetic_only":True,"files":[]}
    try:
        run_payload(data,allow_synthetic=True)
    except ValueError as exc:
        assert "TRAINING_GATE_BLOCKED" in str(exc)
    else:
        raise AssertionError("unapproved synthetic manifest was accepted")

def test_group_leakage_is_blocked():
    data=payload()
    data["rows"][2]["group_id"]="g1"
    try:
        run_payload(data,allow_synthetic=True)
    except ValueError as exc:
        assert "GROUP_LEAKAGE" in str(exc)
    else:
        raise AssertionError("group leakage was accepted")
