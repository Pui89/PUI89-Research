import unittest
import baseline_rules as baseline

class BaselineTests(unittest.TestCase):
    def row(self, **kwargs):
        r={"imu_valid":"1","contact_valid":"1","ax_m_s2":"0","ay_m_s2":"0",
           "az_m_s2":"9.80665","gx_rad_s":"0","gy_rad_s":"0","gz_rad_s":"0",
           "contact_force_n":"0","wheel_speed_m_s":"0"}
        r.update(kwargs)
        return r

    def test_abstains_when_both_modalities_invalid(self):
        self.assertEqual(baseline.predict_row(self.row(imu_valid="0",contact_valid="0")),"UNKNOWN")
    def test_impact_threshold_precedes_other_contact_event(self):
        self.assertEqual(baseline.predict_row(self.row(contact_force_n="14")),"IMPACT")
    def test_contact_threshold_detects_stacking_contact(self):
        self.assertEqual(baseline.predict_row(self.row(contact_force_n="7")),"STACKING_CONTACT")
    def test_rolling_uses_wheel_telemetry(self):
        self.assertEqual(baseline.predict_row(self.row(wheel_speed_m_s="0.6")),"ROLLING")
    def test_prediction_does_not_depend_on_ground_truth(self):
        a=self.row(event_gt="IMPACT"); b=self.row(event_gt="ROLLING")
        self.assertEqual(baseline.predict_row(a),baseline.predict_row(b))

if __name__=="__main__": unittest.main()
