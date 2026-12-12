import sys,unittest,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from training_preflight import check, write_report
class GateTests(unittest.TestCase):
 def test_report_writer_uses_real_trailing_newline(self):
  with tempfile.TemporaryDirectory() as tmp:
   path=Path(tmp)/"report.json"
   write_report(path, "{\\"status\\": \\"BLOCKED\\"}")
   self.assertTrue(path.read_bytes().endswith(b"\\n"))
 def test_empty_manifest_blocked(self):
  self.assertTrue(check({"assets":[]},"PR01-P01",{"workstreams":[]}))
 def test_missing_d7_blocked(self):
  asset={k:"evidence" for k in ("asset_id","sha256","rights_evidence_ref","privacy_evidence_ref","provenance_evidence_ref","annotation_version","split","reviewer","decision")}
  asset.update({"sha256":"a"*64,"split":"TRAIN","decision":"PASS","d2_rights":True,"d3_privacy":True,"d4_integrity":True,"d5_annotation":True,"d6_split":True,"d7_training_authorized":False})
  reg={"workstreams":[{"workstream_id":"PR01-P01","trainer_status":"REGISTERED","model_adapter_status":"REGISTERED"}]}
  self.assertTrue(check({"assets":[asset]},"PR01-P01",reg))
 def test_all_gates_and_registered_trainer(self):
  asset={"asset_id":"A1","sha256":"a"*64,"rights_evidence_ref":"R","privacy_evidence_ref":"P","provenance_evidence_ref":"V","annotation_version":"v1","split":"TRAIN","reviewer":"reviewer","decision":"PASS","d2_rights":True,"d3_privacy":True,"d4_integrity":True,"d5_annotation":True,"d6_split":True,"d7_training_authorized":True}
  reg={"workstreams":[{"workstream_id":"PR01-P01","trainer_status":"REGISTERED","model_adapter_status":"REGISTERED"}]}
  self.assertEqual(check({"assets":[asset]},"PR01-P01",reg),[])
if __name__=="__main__":unittest.main()
