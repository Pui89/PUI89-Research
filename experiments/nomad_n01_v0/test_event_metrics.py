import unittest
import event_metrics

class EventMetricTests(unittest.TestCase):
    def rows(self, truth, pred):
        rows=[]
        for i,(g,p) in enumerate(zip(truth,pred)):
            rows.append({"episode_id":"ep1","split":"test","timestamp_s":str(i*.1),
                "event_gt":g,"_pred":p})
        return rows

    def test_perfect_segment_has_zero_boundary_error(self):
        rows=self.rows(["IDLE","ROLLING","ROLLING","IDLE"],
                       ["IDLE","ROLLING","ROLLING","IDLE"])
        # Inject the prediction function's sensor fields so the module can derive
        # predictions independently from labels; this test uses a patched rule.
        for r in rows:
            r.update({"imu_valid":"1","contact_valid":"1","ax_m_s2":"0","ay_m_s2":"0",
              "az_m_s2":"9.80665","gx_rad_s":"0","gy_rad_s":"0","gz_rad_s":"0",
              "contact_force_n":"0","wheel_speed_m_s":"0.6" if r["event_gt"]=="ROLLING" else "0"})
        result=event_metrics.score_event_segments(rows)
        rolling=result["per_event"]["ROLLING"]
        self.assertEqual(rolling["tp"],1)
        self.assertEqual(rolling["onset_mae_s"],0)
        self.assertEqual(rolling["offset_mae_s"],0)

    def test_no_prediction_counts_false_negative(self):
        rows=self.rows(["IDLE","ROLLING","ROLLING","IDLE"],
                       ["IDLE","IDLE","IDLE","IDLE"])
        for r in rows:
            r.update({"imu_valid":"1","contact_valid":"1","ax_m_s2":"0","ay_m_s2":"0",
              "az_m_s2":"9.80665","gx_rad_s":"0","gy_rad_s":"0","gz_rad_s":"0",
              "contact_force_n":"0","wheel_speed_m_s":"0"})
        result=event_metrics.score_event_segments(rows)
        self.assertEqual(result["per_event"]["ROLLING"]["fn"],1)

if __name__=="__main__": unittest.main()
