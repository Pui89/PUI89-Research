import unittest
from pc_icer_perception import infer_state,attribute,process,segments
T={"impact_force_n":18.,"airborne_vz_mps":.45,"low_g_mps2":5.,"pitch_rate_rps":.65,"motion_speed_mps":.12,"external_force_n":4.}
def row(**kw):
 d={"time_s":0.,"contact":1,"normal_force_n":0.,"vz_mps":0.,"speed_mps":0.,"pitch_rate_rps":0.,"accel_norm_mps2":9.80665,"external_force_norm_n":0.,"sensor_valid":1};d.update(kw);return d
class TestPCICER(unittest.TestCase):
 def test_rest(self):self.assertEqual(infer_state(row(),T)[0],"SUPPORTED_REST")
 def test_airborne(self):self.assertEqual(infer_state(row(contact=0,vz_mps=.8),T)[0],"LIFTED_OR_AIRBORNE")
 def test_impact(self):self.assertEqual(infer_state(row(normal_force_n=25),T)[0],"IMPACT_CONTACT")
 def test_missing_sensor_unknown(self):self.assertEqual(infer_state(row(sensor_valid=0),T)[0],"UNKNOWN")
 def test_cause_abstains(self):self.assertEqual(attribute(row(normal_force_n=25),"IMPACT_CONTACT",T)[0],"CONTACT_IMPACT_CAUSE_UNRESOLVED")
 def test_segments_cover(self):
  p=process([row(),row(speed_mps=.5),row(sensor_valid=0)]);s=segments(p)
  self.assertEqual(s[0]["start_index"],0);self.assertEqual(s[-1]["end_index"],2)
  self.assertEqual(sum(x["end_index"]-x["start_index"]+1 for x in s),3)
if __name__=="__main__":unittest.main()
