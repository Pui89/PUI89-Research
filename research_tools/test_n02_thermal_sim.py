import unittest
from n02_thermal_sim import simulate, generate, Scenario

class ThermalSimulatorTests(unittest.TestCase):
    def scenario(self, fault='healthy', **kw):
        base=dict(group_id='g1',seed=1,fault=fault,ambient_c=25.0,workload_w=15.0,
                  battery_heat_w=4.0,fault_severity=0.0,sensor_bias_c=0.0,stale_after_s=None)
        base.update(kw); return Scenario(**base)
    def test_healthy_temperature_rises_above_ambient(self):
        r=simulate(self.scenario()); self.assertGreater(r['peak_hot_temp_c'],25.0); self.assertTrue(r['known'])
    def test_fan_degradation_increases_peak_temperature(self):
        h=simulate(self.scenario()); f=simulate(self.scenario('fan_degradation',fault_severity=0.5))
        self.assertGreater(f['peak_hot_temp_c'],h['peak_hot_temp_c'])
    def test_airflow_blockage_increases_peak_temperature(self):
        h=simulate(self.scenario()); f=simulate(self.scenario('airflow_blockage',fault_severity=0.5))
        self.assertGreater(f['peak_hot_temp_c'],h['peak_hot_temp_c'])
    def test_nominal_model_residual_detects_fan_degradation(self):
        h=simulate(self.scenario()); f=simulate(self.scenario('fan_degradation',fault_severity=0.5))
        self.assertLess(h['mean_abs_nominal_model_residual_c'],1e-12)
        self.assertGreater(f['mean_abs_nominal_model_residual_c'],0.1)
        self.assertFalse(f['residual_uses_hidden_ground_truth'])
    def test_nominal_model_residual_detects_airflow_blockage(self):
        h=simulate(self.scenario()); f=simulate(self.scenario('airflow_blockage',fault_severity=0.5))
        self.assertLess(h['mean_abs_nominal_model_residual_c'],1e-12)
        self.assertGreater(f['mean_abs_nominal_model_residual_c'],0.1)
    def test_stale_sensor_is_unknown(self):
        r=simulate(self.scenario('stale_sensor',stale_after_s=400))
        self.assertFalse(r['known']); self.assertLess(r['mean_sensor_valid_fraction'],1.0)
    def test_sensor_bias_does_not_change_hidden_temperature(self):
        a=simulate(self.scenario()); b=simulate(self.scenario('sensor_bias',sensor_bias_c=4.0))
        self.assertAlmostEqual(a['peak_hot_temp_c'],b['peak_hot_temp_c'],places=10)
        self.assertGreater(b['mean_abs_sensor_residual_c'],a['mean_abs_sensor_residual_c'])
    def test_seeded_generator_is_reproducible_and_grouped(self):
        a=generate(7,2); b=generate(7,2)
        self.assertEqual(a,b); self.assertEqual(len(a),10)
        self.assertEqual(len({r['group_id'] for r in a}),10)
    def test_unknown_fault_is_rejected(self):
        with self.assertRaises(ValueError): simulate(self.scenario('unmodelled_fault'))

if __name__=='__main__': unittest.main()
