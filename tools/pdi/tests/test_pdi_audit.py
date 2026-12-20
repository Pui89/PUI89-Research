import json
import tempfile
import unittest
from pathlib import Path
from tools.pdi.pdi_audit import append_record, verify_log, load_key

class AuditLogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.key = b"K" * 32
        self.log = self.root / "events.jsonl"
    def tearDown(self):
        self.temp.cleanup()
    def test_append_and_verify_two_records(self):
        append_record(self.log, {"event": "created"}, self.key)
        append_record(self.log, {"event": "inspected"}, self.key)
        result = verify_log(self.log, self.key)
        self.assertTrue(result["valid"])
        self.assertEqual(result["records"], 2)
    def test_payload_tampering_is_detected(self):
        append_record(self.log, {"event": "created"}, self.key)
        record = json.loads(self.log.read_text())
        record["payload"]["event"] = "forged"
        self.log.write_text(json.dumps(record) + "\n")
        result = verify_log(self.log, self.key)
        self.assertFalse(result["valid"])
        self.assertEqual(result["reason"], "record hash mismatch")
    def test_wrong_key_is_rejected(self):
        append_record(self.log, {"event": "created"}, self.key)
        result = verify_log(self.log, b"Z" * 32)
        self.assertFalse(result["valid"])
        self.assertEqual(result["reason"], "HMAC authentication failed")
    def test_chain_reordering_is_detected(self):
        append_record(self.log, {"event": "one"}, self.key)
        append_record(self.log, {"event": "two"}, self.key)
        lines = self.log.read_text().splitlines()
        self.log.write_text(lines[1] + "\n" + lines[0] + "\n")
        result = verify_log(self.log, self.key)
        self.assertFalse(result["valid"])
        self.assertEqual(result["reason"], "broken hash-chain link")

    def test_append_refuses_invalid_existing_log(self):
        self.log.write_text("not-json\\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            append_record(self.log, {"event": "must-not-append"}, self.key)
        self.assertEqual(self.log.read_text(encoding="utf-8"), "not-json\\n")
\n    def test_short_key_rejected(self):
        key_file = self.root / "short.key"
        key_file.write_bytes(b"short")
        with self.assertRaises(ValueError):
            load_key(key_file)

if __name__ == "__main__":
    unittest.main()
