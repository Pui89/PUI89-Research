import unittest
from pui89_registry_validate import validate
import json
from pathlib import Path

REGISTRY = Path(__file__).resolve().parents[1] / "config" / "pui89_12x6_workstreams.json"

class RegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(REGISTRY.read_text(encoding="utf-8"))

    def test_canonical_portfolio_counts(self):
        result = validate(self.data)
        self.assertEqual(result["status"], "PASS", result["errors"])
        self.assertEqual(result["products"], 6)
        self.assertEqual(result["topics"], 12)

    def test_annotation_and_pseudo_labels_are_prohibited(self):
        for field in ("human_annotation", "pseudo_labels", "manual_label_correction"):
            altered = json.loads(json.dumps(self.data))
            altered["programme"][field] = True
            self.assertEqual(validate(altered)["status"], "FAIL")

    def test_missing_topic_is_rejected(self):
        altered = json.loads(json.dumps(self.data))
        altered["topics"].pop()
        self.assertEqual(validate(altered)["status"], "FAIL")

    def test_wrong_product_mapping_is_rejected(self):
        altered = json.loads(json.dumps(self.data))
        altered["topics"][0]["product_id"] = "S"
        self.assertEqual(validate(altered)["status"], "FAIL")

if __name__ == "__main__":
    unittest.main()
