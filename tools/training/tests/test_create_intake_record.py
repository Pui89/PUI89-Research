"""Offline tests for the HOLD-by-default local intake helper; stdlib only."""
import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "create_intake_record.py"

class IntakeHelperTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.asset = self.root / "asset.bin"
        self.asset.write_bytes(b"PUI89 intake test asset")
        self.output = self.root / "intake.jsonl"

    def tearDown(self):
        self.tmp.cleanup()

    def command(self, **overrides):
        args = {
            "sample_id":"sample-01", "product_id":"coconut-harvest-ai",
            "workstream_id":"C01", "source_url":"https://example.org/source",
            "source_owner":"Example legal owner", "licence_name":"Example licence",
            "rights_evidence_url":"https://example.org/licence",
            "origin_country":"Thailand", "beneficial_owner_country":"Thailand",
            "processing_country":"Thailand", "group_id":"site-01-session-01",
            "output":str(self.output)
        }
        args.update(overrides)
        cmd=[sys.executable,str(SCRIPT),str(self.asset)]
        for key,value in args.items():
            flag="--topic-id" if key=="workstream_id" else "--"+key.replace("_","-")
            cmd.extend([flag,str(value)])
        return subprocess.run(cmd,capture_output=True,text=True)

    def test_creates_record_with_hash_and_default_hold(self):
        result=self.command()
        self.assertEqual(result.returncode,0,result.stderr)
        record=json.loads(self.output.read_text(encoding="utf-8").strip())
        self.assertEqual(record["asset_sha256"],hashlib.sha256(self.asset.read_bytes()).hexdigest())
        self.assertEqual(record["topic_id"],"C01")
        self.assertEqual(record["workstream_id"],record["topic_id"])
        self.assertIs(record["commercial_training"],False)
        self.assertIs(record["commercial_deployment"],False)
        self.assertEqual(record["rights_review"],"hold")
        self.assertEqual(record["privacy_review"],"hold")
        self.assertEqual(record["china_control_review"],"hold")

    def test_refuses_to_overwrite_output(self):
        self.output.write_text("keep",encoding="utf-8")
        result=self.command()
        self.assertNotEqual(result.returncode,0)
        self.assertEqual(self.output.read_text(encoding="utf-8"),"keep")

    def test_rejects_invalid_source_url(self):
        result=self.command(source_url="javascript:alert(1)")
        self.assertNotEqual(result.returncode,0)
        self.assertFalse(self.output.exists())

    def test_rejects_missing_asset(self):
        missing=self.root/"missing.bin"
        cmd=self.command()
        cmd_args=cmd.args
        cmd_args[1]=str(missing)
        result=subprocess.run(cmd_args,capture_output=True,text=True)
        self.assertNotEqual(result.returncode,0)
        self.assertFalse(self.output.exists())

    def test_rejects_product_topic_mismatch(self):
        result=self.command(product_id="global-suv")
        self.assertNotEqual(result.returncode,0)
        self.assertFalse(self.output.exists())

    def test_rejects_legacy_p01_topic_identifier(self):
        result=self.command(workstream_id="P01")
        self.assertNotEqual(result.returncode,0)
        self.assertFalse(self.output.exists())

if __name__ == "__main__":
    unittest.main()
