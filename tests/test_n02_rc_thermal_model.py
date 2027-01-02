from prototypes.n02_rc_thermal_prototype_20270103.n02_rc_thermal_model import make_episode, fan_command, simulate

def test_fan_controller_output_is_bounded():
    rpm,integ=fan_command('energy_aware_pi',80,0)
    assert 0<=rpm<=4200

def test_episode_ground_truth_is_one_of_declared_degradations():
    e=make_episode(8901,0)
    assert e['degradation'] in {'healthy','heatsink_resistance_increase','fan_efficiency_loss','airflow_obstruction'}
    assert len(e['ambient'])==600 and len(e['workload'])==600

def test_healthy_rc_episode_returns_finite_thermal_metrics():
    e=make_episode(8901,0)
    r=simulate(e,'thermostat',observer=True)
    assert r['energy_wh']>=0 and r['max_temperature_c']>0 and len(r['residuals'])==600

def test_rc_residual_observer_detects_a_degraded_episode_but_not_healthy_reference():
    healthy=make_episode(8901,0)
    degraded=make_episode(8901,1)
    assert simulate(healthy,'thermostat',observer=True)['detection_time_s'] is None
    assert simulate(degraded,'thermostat',observer=True)['detection_time_s'] is not None
