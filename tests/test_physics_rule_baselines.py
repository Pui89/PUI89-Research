from research_tools.physics_rule_baselines import _direct_decision, _interval_decision, _metrics

def test_s01_rule_uses_observed_geometry_only():
    x={'geometry_known':True,'slope_deg':10,'roughness_index':.2,'step_height_m':.05,'footprint_clearance_m':.3,'friction_coefficient':.6}
    assert _direct_decision('S01',x)=='traversable'
    x['step_height_m']=.3
    assert _direct_decision('S01',x)=='non_traversable'

def test_v01_ttc_and_water_hazard_rule():
    x={'usable_modality_count':3,'hazard_distance_measurement_m':10,'ego_speed_measurement_mps':10,'water_depth_measurement_mm':50,'road_friction_estimate':.6}
    assert _direct_decision('V01',x)=='hazard'
    x.update({'hazard_distance_measurement_m':80,'ego_speed_measurement_mps':10})
    assert _direct_decision('V01',x)=='no_declared_hazard'

def test_m01_hazard_rule_and_reference_gate():
    x={'water_surface_reference_known':True,'camera_quality':.9,'rider_view_water_depth_estimate_mm':150,'water_current_estimate_mps':.1,'surface_visibility_estimate':.9}
    assert _direct_decision('M01',x)=='hazard'
    x['water_surface_reference_known']=False
    assert _direct_decision('M01',x) is None

def test_interval_rule_abstains_near_s01_threshold():
    x={'geometry_known':True,'slope_deg':24,'roughness_index':.3,'step_height_m':.1,'footprint_clearance_m':.3,'friction_coefficient':.6}
    assert _interval_decision('S01',x) is None

def test_false_safe_is_counted_as_missed_hazard():
    m=_metrics(['hazard','no_declared_hazard'],['no_declared_hazard','no_declared_hazard'])
    assert m['false_safe_rate']==1.0
    assert m['false_alarm_rate']==0.0
