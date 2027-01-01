import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research_tools"))
from verify_q1_artifact_bundle import audit_rows, sha256_file


class ArtifactAuditTests(unittest.TestCase):
    def row(self, status="KNOWN", value="supported", group="g1", split="train", record_id="r1"):
        return {
            "record_id": record_id,
            "topic_code": "C01",
            "scenario_group_id": group,
            "split": split,
            "inputs": {},
            "ground_truth": {
                "status": status,
                "value": value if status == "KNOWN" else None,
                "source": "simulator",
                "rule": "rule-v1",
                "human_annotation": False,
                "manual_label_correction": False,
                "pseudo_label": False,
                "ai_prediction_used_as_ground_truth": False,
            },
        }

    def test_valid_known_record(self):
        result = audit_rows("C01", [self.row()])
        self.assertEqual(result["issues"], [])
        self.assertEqual(result["ground_truth_status_counts"], {"KNOWN": 1})

    def test_unknown_must_have_null_value(self):
        row = self.row("UNKNOWN")
        row["ground_truth"]["value"] = "unsafe"
        result = audit_rows("C01", [row])
        self.assertIn("unknown_has_value", result["issues"])

    def test_group_must_not_cross_splits(self):
        result = audit_rows("C01", [
            self.row(group="same", split="train"),
            self.row(group="same", split="test", record_id="r2"),
        ])
        self.assertEqual(result["group_split_crossings"], 1)
        self.assertIn("scenario_group_crosses_splits", result["issues"])

    def test_sha256_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.txt"
            path.write_text("pui89", encoding="utf-8")
            self.assertEqual(len(sha256_file(path)), 64)


if __name__ == "__main__":
    unittest.main()
