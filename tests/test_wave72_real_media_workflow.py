import csv,hashlib,importlib.util,json,tempfile,unittest
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
 spec=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
acq=load("zenodo_acquirer","tools/data_intake/zenodo_public_file_acquirer.py")
trainer=load("real_image_trainer","tools/training/train_approved_real_image_baseline.py")

class RealMediaWorkflowTests(unittest.TestCase):
 def test_probe_rejects_non_numeric_record_id(self):
  with self.assertRaises(ValueError): acq.probe_record("../../etc/passwd")
 def test_acquisition_fails_closed_without_download_ready(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"approval.json";p.write_text(json.dumps({"status":"HOLD"}))
   with self.assertRaises(ValueError): acq.acquire(p,Path(d)/"q")
 def test_acquisition_rejects_non_zenodo_host(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"approval.json"
   p.write_text(json.dumps({"asset_id":"A","file_name":"x.mp4","download_url":"https://evil.example/api/records/1234/files/x.mp4/content","source_url":"https://zenodo.org/records/1234","rights_evidence_url":"https://zenodo.org/records/1234","license_name":"CC BY 4.0","expected_md5":"0"*32,"status":"DOWNLOAD-READY","access_lawful":True,"download_permission":True,"commercial_use":True,"license_review":"PASS","rights_review":"PASS","technology_exclusion_review":"PASS","processing_country":"Thailand","approved_by":"Founder","approved_at_utc":"2026-12-12T18:00:00Z"}))
   with self.assertRaises(PermissionError): acq.acquire(p,Path(d)/"q")
 def _make_training_fixture(self,root):
  rows=[]; source_sha="a"*64
  for split,n in (("train",6),("validation",2),("test",2)):
   for i in range(n):
    label="normal" if i%2==0 else "anomaly";name=f"{split}_{i}.png"
    color=(220,20,20) if label=="normal" else (20,20,220)
    Image.new("RGB",(24,24),color).save(root/name)
    image_sha=hashlib.sha256((root/name).read_bytes()).hexdigest()
    rows.append({"image_path":name,"label":label,"asset_id":"INT-X","subset_id":"subset-1",
     "source_sha256":source_sha,"image_sha256":image_sha,"capture_group_id":f"{split}-group-{i}","split":split,
     "annotator_id":"human-1","review_status":"APPROVED","annotation_version":"v1","rights_record_id":"rights-1"})
  ann=root/"annotations.csv"
  with ann.open("w",newline="",encoding="utf-8") as f:
   w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
  base={"asset_id":"INT-X","subset_id":"subset-1","source_url":"https://zenodo.org/records/12345",
   "rights_holder":"dataset author","license_name":"CC BY 4.0","rights_evidence_url":"https://zenodo.org/records/12345",
   "access_lawful":True,"file_level_scope":"exact source file","media_origin_country":"Türkiye",
   "technology_dependency_origin":"Germany","processing_country":"Thailand","commercial_use":True,
   "ai_training_permission":True,"evaluation_permission":True,"derivative_permission":True,"download_permission":True,
   "file_sha256":source_sha,"reviewer":"reviewer","reviewed_at_utc":"2026-12-12T18:00:00Z",
   "rights_review":"PASS","license_review":"PASS","privacy_review":"PASS","provenance_review":"PASS",
   "technology_exclusion_review":"PASS"}
  rights=[{**base,"use_type":"annotate","status":"ANNOTATE-READY"},{**base,"use_type":"train","status":"TRAIN-READY"}]
  rights_path=root/"rights.jsonl";rights_path.write_text("\n".join(json.dumps(x) for x in rights))
  approval={"approval_status":"APPROVED","approval_id":"founder-approval-001","approved_by":"Founder",
   "approved_at_utc":"2026-12-13T00:00:00Z",
   "approved_asset_subsets":[{"asset_id":"INT-X","subset_id":"subset-1","use_type":"train"}]}
  approval_path=root/"approval.json";approval_path.write_text(json.dumps(approval))
  return ann,rights_path,approval_path
 def test_real_image_train_eval_requires_annotation_and_train_rights(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);ann,rights,approval=self._make_training_fixture(root)
   metrics=trainer.run(ann,rights,approval,root/"model.joblib",root/"metrics.json")
   self.assertEqual(metrics["status"],"REAL_DATA_BASELINE_TRAINED_AND_EVALUATED")
   self.assertEqual(metrics["dataset_annotation_rows"],10)
   self.assertEqual(metrics["verified_image_sha256_count"],10)
   self.assertTrue((root/"model.joblib").is_file());self.assertTrue((root/"metrics.json").is_file())
 def test_training_blocks_tampered_image_bytes(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);ann,rights,approval=self._make_training_fixture(root)
   Image.new("RGB",(24,24),(0,255,0)).save(root/"train_0.png")
   with self.assertRaisesRegex(ValueError,"image file SHA-256 mismatch"):
    trainer.run(ann,rights,approval,root/"model.joblib",root/"metrics.json")
 def test_training_blocks_path_traversal(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);ann,rights,approval=self._make_training_fixture(root)
   rows=list(csv.DictReader(ann.open(encoding="utf-8")))
   rows[0]["image_path"]="../outside.png"
   with ann.open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
   with self.assertRaisesRegex(PermissionError,"escapes annotation directory"):
    trainer.run(ann,rights,approval,root/"model.joblib",root/"metrics.json")
 def test_train_is_blocked_if_annotation_use_is_not_cleared(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d)
   ann=root/"annotations.csv"
   ann.write_text("image_path,label,asset_id,subset_id,source_sha256,image_sha256,capture_group_id,split,annotator_id,review_status,annotation_version,rights_record_id\n")
   rights=root/"rights.jsonl";rights.write_text("")
   approval=root/"approval.json";approval.write_text(json.dumps({"approval_status":"APPROVED","approval_id":"x","approved_by":"Founder","approved_at_utc":"2026-12-13T00:00:00Z","approved_asset_subsets":[]}))
   with self.assertRaises(PermissionError): trainer.run(ann,rights,approval,root/"m.joblib",root/"metrics.json")

if __name__=="__main__": unittest.main()
