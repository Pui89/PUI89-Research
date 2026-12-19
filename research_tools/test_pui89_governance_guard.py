"""Unit tests for the PUI89 governance guard."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from pui89_governance_guard import IDS, ROW, STAGES, main

PRODUCTS = {
 "C01":"Coconut Harvest AI","C02":"Coconut Harvest AI",
 "S01":"PUI89 Sentinel","S02":"PUI89 Sentinel",
 "H01":"AI HOME","H02":"AI HOME",
 "N01":"AI NOMAD","N02":"AI NOMAD",
 "V01":"PUI89 AI Global SUV","V02":"PUI89 AI Global SUV",
 "M01":"AI Step-Through Scooter","M02":"AI Step-Through Scooter",
}
TITLES = {k:f"Canonical title {k}" for k in IDS}

def make_repo(root):
    reg=root/"docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md"
    reg.parent.mkdir(parents=True)
    rows=["| ID | Product | Title | Scope |","|---|---|---|---|"]
    for topic in sorted(IDS):
        rows.append(f"| {topic} | {PRODUCTS[topic]} | {TITLES[topic]} | scope |")
    reg.write_text("\n".join(rows),encoding="utf-8")
    return reg

class GuardTests(unittest.TestCase):
    def test_registry_has_exactly_twelve_ids(self):
        self.assertEqual(len(IDS),12)
        self.assertIn("N02",IDS)
        self.assertEqual(len(STAGES),8)

    def test_valid_repo_passes_structural_preflight(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            make_repo(root)
            out=io.StringIO()
            with contextlib.redirect_stdout(out):
                code=main(["--root",str(root),"--skip-links"])
            self.assertEqual(code,0,out.getvalue())

    def test_incorrect_topic_title_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            make_repo(root)
            (root/"other.md").write_text(
                "| N02 | AI NOMAD | Incorrect alternate title | scope |",
                encoding="utf-8")
            out=io.StringIO()
            with contextlib.redirect_stdout(out):
                code=main(["--root",str(root),"--skip-links"])
            self.assertEqual(code,1)
            self.assertIn("N02 title mismatch",out.getvalue())

    def test_tested_stage_requires_test_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            make_repo(root)
            evidence=root/"evidence.json"
            evidence.write_text(json.dumps({
                "topic_id":"N01","stage":"TESTED","artifact_refs":["commit:abc"],
                "approval_or_gate_ref":"gate:1"
            }),encoding="utf-8")
            out=io.StringIO()
            with contextlib.redirect_stdout(out):
                code=main(["--root",str(root),"--skip-links","--evidence",str(evidence)])
            self.assertEqual(code,1)
            self.assertIn("test_command and test_result",out.getvalue())

    def test_dataset_without_ai_training_rights_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            make_repo(root)
            manifest=root/"dataset.json"
            manifest.write_text(json.dumps({"assets":[{
                "asset_id":"a","source_url":"https://example.org/data",
                "provenance":"publisher","sha256":"a"*64,
                "commercial_use":True,"ai_training":False,
                "privacy_review":"PASS","rights_status":"APPROVED"
            }]}),encoding="utf-8")
            out=io.StringIO()
            with contextlib.redirect_stdout(out):
                code=main(["--root",str(root),"--skip-links","--dataset-manifest",str(manifest)])
            self.assertEqual(code,1)
            self.assertIn("ai_training must be explicitly approved",out.getvalue())

if __name__=="__main__":
    unittest.main()
