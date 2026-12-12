import importlib.util,pathlib,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location("preflight",ROOT/"tools/training/per_file_training_preflight.py")
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def row():
 return {"asset_id":"a1","subset_id":"s1","use_type":"train","status":"TRAIN-READY","source_url":"https://x.example/a","rights_holder":"owner","license_name":"CC BY 4.0","rights_evidence_url":"https://x.example/licence","access_lawful":True,"file_level_scope":"exact file/subset","media_origin_country":"China","technology_dependency_origin":"Germany","processing_country":"Thailand","provenance_review":"PASS","privacy_review":"PASS","commercial_use":True,"ai_training_permission":True,"evaluation_permission":True,"derivative_permission":True,"download_permission":True,"file_sha256":"a"*64,"reviewer":"reviewer","reviewed_at_utc":"2026-12-12T10:00:00Z","rights_review":"PASS","technology_exclusion_review":"PASS"}
def fixtures():
 ann={"status":"APPROVED","annotation_quality_review":"PASS"}
 split={"assignments":[{"path":"a.jpg","group_id":"g1","split":"train"},{"path":"b.jpg","group_id":"g2","split":"validation"},{"path":"c.jpg","group_id":"g3","split":"test"}]}
 approval={"approval_status":"APPROVED","approved_by":"founder","approved_at_utc":"2026-12-12T10:00:00Z","purpose":"commercial AI training P01","model_id":"model-v1","dataset_version":"ds-v1","approved_asset_subsets":[{"asset_id":"a1","subset_id":"s1","use_type":"train"}]}
 return ann,split,approval
class PreflightTests(unittest.TestCase):
 def test_complete_preflight_is_ready_but_does_not_start(self):
  ann,split,approval=fixtures();r=m.evaluate([row()],ann,split,approval)
  self.assertEqual(r["status"],"READY_FOR_EXPLICIT_TRAINER_HANDOFF")
  self.assertFalse(r["trainer_started"]);self.assertFalse(r["training_authorized_by_this_tool"])
 def test_no_approval_blocks(self):
  ann,split,approval=fixtures();approval["approval_status"]="PENDING"
  self.assertIn("EXPLICIT_TRAINING_APPROVAL_MISSING",m.evaluate([row()],ann,split,approval)["blockers"])
 def test_test_only_cannot_train(self):
  ann,split,approval=fixtures();x=row();x["status"]="TEST-ONLY";x["use_type"]="test";x["ai_training_permission"]=False
  self.assertTrue(any(x.startswith("NOT_TRAIN_READY") for x in m.evaluate([x],ann,split,approval)["blockers"]))
 def test_leakage_blocks(self):
  ann,split,approval=fixtures();split["assignments"][1]["group_id"]="g1"
  self.assertTrue(any(x.startswith("GROUP_LEAKAGE") for x in m.evaluate([row()],ann,split,approval)["blockers"]))
 def test_approval_must_cover_every_asset_subset(self):
  ann,split,approval=fixtures();approval["approved_asset_subsets"]=[]
  self.assertIn("APPROVAL_DOES_NOT_COVER_ALL_TRAIN_ASSET_SUBSETS",m.evaluate([row()],ann,split,approval)["blockers"])
if __name__=="__main__":unittest.main()
