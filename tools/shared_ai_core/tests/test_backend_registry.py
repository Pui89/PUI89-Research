import unittest
from tools.shared_ai_core.backend_registry import BackendRegistry, validate_family_training_records
from tools.shared_ai_core.pipeline_contracts import PipelineBlocked
class BackendGateTests(unittest.TestCase):
 def test_video_backend_requires_sampling_metadata(self):
  with self.assertRaises(PipelineBlocked): validate_family_training_records("video",[{}])
 def test_temporal_backend_requires_causal_split_controls(self):
  with self.assertRaises(PipelineBlocked): validate_family_training_records("temporal",[{"clip_sampling":True}])
 def test_unknown_family_fails_closed(self):
  with self.assertRaises(PipelineBlocked): validate_family_training_records("unknown",[{}])
 def test_unverified_model_rights_cannot_register(self):
  class Fake:
   descriptor=type("D",(),{"family":"video","backend_id":"fake","commercial_use_verified":False,"origin_control_verified":True,"model_revision":"1","model_license":"MIT"})()
  with self.assertRaises(PipelineBlocked): BackendRegistry().register(Fake())
if __name__=="__main__": unittest.main()
