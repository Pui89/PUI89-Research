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

from tools.training.training_gate import validate_training_manifest_data
class TrainingManifestGateTests(unittest.TestCase):
 def test_missing_founder_approval_blocks(self):
  self.assertIn("founder_approval",validate_training_manifest_data({}))
 def test_non_train_ready_asset_blocks(self):
  data={k:True for k in ("rights_reviewed","commercial_ml_cleared","asset_provenance_reviewed","privacy_reviewed","training_approved","founder_approval","annotation_approved","split_approved","origin_control_passed","zero_cost_compute_approved")}
  data["files"]=[{"status":"HOLD","sha256":"a"*64,"commercial_use_permission":"verified","training_permission":"verified"}]
  self.assertIn("file_0_not_train_ready",validate_training_manifest_data(data))
 def test_china_processing_blocks(self):
  data={k:True for k in ("rights_reviewed","commercial_ml_cleared","asset_provenance_reviewed","privacy_reviewed","training_approved","founder_approval","annotation_approved","split_approved","origin_control_passed","zero_cost_compute_approved")}
  data["files"]=[{"status":"TRAIN-READY","sha256":"a"*64,"commercial_use_permission":"verified","training_permission":"verified","processing_country":"China"}]
  self.assertIn("file_0_prohibited_processing_country",validate_training_manifest_data(data))

if __name__=="__main__": unittest.main()
