import hashlib, json, tempfile, unittest
from pathlib import Path
from tools.shared_ai_core.intake_pipeline import screen, check_gates, ingest, workstream_ids

class IntakeTests(unittest.TestCase):
    def test_72_workstreams(self):
        self.assertEqual(len(workstream_ids()),72)
    def test_noncommercial_rejected(self):
        c={"decision":"PASS","license":"CC BY-NC-SA 4.0"}
        self.assertEqual(screen(c)[0],"REJECT")
    def test_unclear_terms_conditional(self):
        c={"decision":"PASS","license":"UNKNOWN"}
        self.assertEqual(screen(c)[0],"CONDITIONAL")
    def test_media_origin_not_rejection(self):
        c={"decision":"PASS","license":"CC BY 4.0","commercial_ai_training":True,
           "adaptation_allowed":True,"rights_evidence_ref":"evidence://licence",
           "privacy_status":"NOT_PERSONAL_DATA","provenance_ref":"source://origin",
           "media_origin_country":"China"}
        self.assertEqual(screen(c)[0],"PASS")
    def test_gate_fail_closed(self):
        self.assertTrue(check_gates({"asset_id":"a"}))
    def test_ingest_requires_copy_permission(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"a.jpg"; f.write_bytes(b"image")
            with self.assertRaises(ValueError):
                ingest({"decision":"PASS","quarantine_copy_allowed":False,"candidate_id":"c"},str(f),str(Path(d)/"q"))
    def test_ingest_hash_and_quarantine(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"a.jpg"; f.write_bytes(b"image")
            c={"decision":"CONDITIONAL","quarantine_copy_allowed":True,"candidate_id":"c"}
            r=ingest(c,str(f),str(Path(d)/"q"))
            self.assertEqual(r["sha256"],hashlib.sha256(b"image").hexdigest())
            self.assertFalse(r["training_authorized"])
            self.assertTrue(Path(r["quarantine_path"]).exists())
if __name__=="__main__": unittest.main()
