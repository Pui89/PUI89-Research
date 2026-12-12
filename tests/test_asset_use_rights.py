import importlib.util,pathlib,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location("asset_use_gate",ROOT/"tools/data_intake/validate_asset_use_rights.py")
g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
def rec(**kw):
 r={"asset_id":"a1","subset_id":"s1","use_type":"train","status":"TRAIN-READY","source_url":"https://x.example/a","rights_holder":"owner","license_name":"CC BY 4.0","rights_evidence_url":"https://x.example/licence","access_lawful":True,"file_level_scope":"file and subset","media_origin_country":"China","technology_dependency_origin":"Germany","processing_country":"Thailand","provenance_review":"PASS","privacy_review":"PASS","commercial_use":True,"ai_training_permission":True,"evaluation_permission":True,"derivative_permission":True,"download_permission":True,"file_sha256":"a"*64,"reviewer":"reviewer","reviewed_at_utc":"2026-12-12T10:00:00Z","rights_review":"PASS","technology_exclusion_review":"PASS"};r.update(kw);return r
class GateTests(unittest.TestCase):
 def test_china_media_origin_allowed(self):self.assertEqual(g.validate_record(rec(),1),[])
 def test_china_tech_dependency_blocked(self):self.assertTrue(any("technology dependency" in x for x in g.validate_record(rec(technology_dependency_origin="China"),1)))
 def test_china_processing_blocked(self):self.assertTrue(any("processing prohibited" in x for x in g.validate_record(rec(processing_country="China"),1)))
 def test_sharealike_needs_exact_review(self):self.assertTrue(any("exact-use" in x for x in g.validate_record(rec(license_name="CC BY-SA 4.0"),1)))
 def test_noncommercial_rejected_for_training(self):self.assertTrue(any("non-commercial" in x for x in g.validate_record(rec(license_name="CC BY-NC 4.0"),1)))
 def test_test_only_not_training(self):self.assertEqual(g.validate_record(rec(use_type="test",status="TEST-ONLY",ai_training_permission=False),1),[])
 def test_free_access_not_reuse(self):self.assertTrue(any("access-only" in x for x in g.validate_record(rec(status="FREE-ACCESS-ONLY"),1)))\n def test_free_access_does_not_require_file_hash_or_privacy_clearance(self):\n  x=rec(use_type="access",status="FREE-ACCESS-ONLY");x.pop("file_sha256");x.pop("privacy_review");x.pop("provenance_review")\n  self.assertEqual(g.validate_record(x,1),[])
 def test_download_ready_is_separate_from_quarantine(self):self.assertEqual(g.validate_record(rec(use_type="download",status="DOWNLOAD-READY"),1),[])\n def test_quarantine_needs_download_permission(self):self.assertTrue(any("lawful acquisition" in x for x in g.validate_record(rec(use_type="quarantine",status="QUARANTINE",download_permission=False),1)))
 def test_annotation_needs_derivative_permission(self):self.assertTrue(any("derivative/annotation" in x for x in g.validate_record(rec(use_type="annotate",status="ANNOTATE-READY",derivative_permission=False),1)))
 def test_train_needs_privacy_pass(self):self.assertTrue(any("privacy_review" in x for x in g.validate_record(rec(privacy_review="HOLD"),1)))
if __name__=="__main__":unittest.main()
