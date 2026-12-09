import json
import tempfile
import unittest
from pathlib import Path

from tools.data_intake.compute_annotator_agreement import compute_agreement, cohen_kappa


class AnnotatorAgreementTests(unittest.TestCase):
    def setUp(self):
        self.schema = {"tasks": {"stage": {"labels": ["green", "yellow", "brown"]}}}

    def write_rows(self, rows):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / "ann.jsonl"
        path.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
        return path

    def test_perfect_agreement(self):
        k, observed, expected = cohen_kappa(["a", "b"], ["a", "b"])
        self.assertEqual(k, 1.0)
        self.assertEqual(observed, 1.0)

    def test_known_disagreement(self):
        k, observed, _ = cohen_kappa(["a", "a"], ["a", "b"])
        self.assertLess(k, 1.0)
        self.assertEqual(observed, 0.5)

    def test_reports_pairwise_kappa_and_disagreement(self):
        rows = []
        for asset, a, b in [("x", "green", "green"),
                            ("y", "yellow", "brown"),
                            ("z", "brown", "brown")]:
            rows.extend([
                {"asset_id": asset, "task": "stage", "annotator_id": "A", "label": a},
                {"asset_id": asset, "task": "stage", "annotator_id": "B", "label": b},
            ])
        report = compute_agreement(self.write_rows(rows), self.schema)
        pair = report["tasks"]["stage"]["pairwise_comparisons"][0]
        self.assertEqual(pair["paired_asset_count"], 3)
        self.assertEqual(pair["disagreement_count"], 1)
        self.assertEqual(pair["status"], "COMPUTED")

    def test_insufficient_overlap_is_not_scored(self):
        rows = [
            {"asset_id": "x", "task": "stage", "annotator_id": "A", "label": "green"},
            {"asset_id": "y", "task": "stage", "annotator_id": "B", "label": "yellow"},
        ]
        report = compute_agreement(self.write_rows(rows), self.schema)
        self.assertEqual(report["tasks"]["stage"]["pairwise_comparisons"][0]["status"],
                         "INSUFFICIENT_OVERLAP")

    def test_duplicate_annotator_asset_is_flagged(self):
        row = {"asset_id": "x", "task": "stage", "annotator_id": "A", "label": "green"}
        report = compute_agreement(self.write_rows([row, row]), self.schema)
        self.assertEqual(report["errors"][0]["code"], "DUPLICATE_ANNOTATOR_ASSET_TASK")

    def test_invalid_labels_and_json_are_reported(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / "ann.jsonl"
        path.write_text(
            json.dumps({"asset_id":"x","task":"stage","annotator_id":"A","label":"purple"})
            + "\n{bad}\n", encoding="utf-8")
        report = compute_agreement(path, self.schema)
        self.assertEqual(report["error_count"], 2)

    def test_never_approves_training(self):
        report = compute_agreement(self.write_rows([]), self.schema)
        self.assertFalse(report["agreement_review_approved"])
        self.assertFalse(report["training_approved"])


if __name__ == "__main__":
    unittest.main()
