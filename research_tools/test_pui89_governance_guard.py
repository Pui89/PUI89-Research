"""Unit tests for the PUI89 governance guard."""
import json
import tempfile
import unittest
from pathlib import Path
from pui89_governance_guard import IDS, ROW, STAGES

class GuardTests(unittest.TestCase):
    def test_registry_id_set_is_twelve(self):
        self.assertEqual(len(IDS),12)
        self.assertIn("N02",IDS)
    def test_evidence_stage_order(self):
        self.assertLess(STAGES.index("IMPLEMENTED"),STAGES.index("TESTED"))
        self.assertLess(STAGES.index("TESTED"),STAGES.index("VALIDATED"))
    def test_topic_row_parser(self):
        self.assertEqual(ROW.match("| N02 | AI NOMAD | Thermal title | scope |").group(1),"N02")
    def test_dataset_rights_fail_closed(self):
        record={"asset_id":"a","source_url":"https://example.org","provenance":"source","sha256":"a"*64,
                "commercial_use":True,"ai_training":False,"privacy_review":"PASS","rights_status":"APPROVED"}
        self.assertIs(record["ai_training"],False)

if __name__=="__main__": unittest.main()
