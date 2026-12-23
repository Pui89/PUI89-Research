import json
import tempfile
import unittest
from pathlib import Path
try:
    from .generate_section1_physics_v21 import run
    from .audit_section1_physics_v21 import audit
except ImportError:
    from generate_section1_physics_v21 import run
    from audit_section1_physics_v21 import audit

class CrossTopicAuditTests(unittest.TestCase):
    def test_clean_small_portfolio_is_conditional_not_scientific_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            data=Path(tmp)/"data"; run(data,scenarios=1,frames=3,fps=3,seed=89)
            result=audit(data)
            self.assertEqual(result["status"],"CONDITIONAL")
            self.assertEqual(result["counts"]["FAIL"],0)
            self.assertGreater(result["counts"]["PASS"],0)
            self.assertGreater(result["counts"]["NOT_TESTABLE"],0)

    def test_detects_missing_frame(self):
        with tempfile.TemporaryDirectory() as tmp:
            data=Path(tmp)/"data"; run(data,scenarios=1,frames=2,fps=2,seed=89)
            frame=next((data/"c01"/"frames").glob("*/*.ppm")); frame.unlink()
            result=audit(data)
            self.assertEqual(result["status"],"FAIL")
            self.assertTrue(any("modality_files" in x["check"] for x in result["findings"]))

    def test_detects_label_corruption(self):
        with tempfile.TemporaryDirectory() as tmp:
            data=Path(tmp)/"data"; run(data,scenarios=1,frames=2,fps=2,seed=89)
            csv_path=next((data/"c01"/"signals").glob("*.csv"))
            content=csv_path.read_text()
            content=content.replace("appearance_group_","corrupted_",1)
            csv_path.write_text(content)
            result=audit(data)
            self.assertEqual(result["status"],"FAIL")
            self.assertTrue(any("label_recomputation" in x["check"] for x in result["findings"]))

    def test_detects_manifest_hash_corruption(self):
        with tempfile.TemporaryDirectory() as tmp:
            data=Path(tmp)/"data"; run(data,scenarios=1,frames=1,fps=1,seed=89)
            p=data/"portfolio_manifest.json"; m=json.loads(p.read_text())
            m["topics"]["C01"]["sha256_rendered_modalities"]="0"*64
            p.write_text(json.dumps(m))
            result=audit(data)
            self.assertEqual(result["status"],"FAIL")
            self.assertTrue(any("rendered_hash" in x["check"] for x in result["findings"]))

    def test_missing_dataset_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            result=audit(Path(tmp)/"missing")
            self.assertEqual(result["status"],"FAIL")

if __name__=="__main__":
    unittest.main()
