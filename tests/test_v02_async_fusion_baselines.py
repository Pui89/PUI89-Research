from research_tools.v02_async_fusion_baselines import _decide, _metrics, SENSORS

def _inputs():
    return {"modality_quality":{s:0.9 for s in SENSORS},
            "sensor_timestamp_age_s":{s:0.05 for s in SENSORS},
            "normalized_hazard_estimates":{s:0.8 for s in SENSORS}}

def test_async_fusion_uses_fresh_quality_gated_streams():
    x=_inputs(); label,score=_decide(x,"async_freshness_weighted")
    assert label=="hazard" and score>0.5
    x["sensor_timestamp_age_s"]["imu"]=0.3
    label,score=_decide(x,"async_freshness_weighted")
    assert label=="hazard" and score>0.5

def test_async_fusion_abstains_when_too_few_fresh_modalities():
    x=_inputs()
    for s in ("camera","radar"): x["sensor_timestamp_age_s"][s]=0.3
    label,score=_decide(x,"async_freshness_weighted")
    assert label is None and score is None

def test_async_fusion_abstains_on_sensor_disagreement():
    x=_inputs(); x["normalized_hazard_estimates"]["imu"]=0.1
    label,score=_decide(x,"async_freshness_weighted")
    assert label is None and score is None

def test_false_safe_and_coverage_are_reported_separately():
    m=_metrics(["hazard","no_declared_hazard"],["no_declared_hazard","no_declared_hazard"],10)
    assert m["coverage"]==0.2 and m["false_safe_rate"]==1.0
