import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INTAKE = ROOT / "datasets" / "intake-manifests" / "PUI89_72_WORKSTREAM_INTAKE_MATRIX_v2.0.csv"
REVIEW = ROOT / "reports" / "shared_ai_core" / "PUI89_72_WORKSTREAM_ADAPTATION_REVIEW_20270101.csv"


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


class WorkstreamAdaptationReviewTests(unittest.TestCase):
    def test_canonical_intake_matrix_has_exactly_72_unique_pairs(self):
        rows = read_rows(INTAKE)
        self.assertEqual(len(rows), 72)
        self.assertEqual(len({row["workstream_id"] for row in rows}), 72)
        self.assertEqual(sum(row["applicability"] == "PRIMARY" for row in rows), 12)
        self.assertEqual(sum(row["applicability"] == "ADAPTATION_REVIEW_REQUIRED" for row in rows), 60)

    def test_all_60_adaptation_lanes_have_explicit_review_dispositions(self):
        rows = read_rows(REVIEW)
        self.assertEqual(len(rows), 72)
        self.assertEqual(len({row["workstream_id"] for row in rows}), 72)
        decisions = {}
        for row in rows:
            decisions[row["review_decision"]] = decisions.get(row["review_decision"], 0) + 1
        self.assertEqual(decisions.get("PRIMARY_TOPIC_PIPELINE"), 12)
        self.assertEqual(decisions.get("CONDITIONAL_METHOD_TRANSFER_ONLY"), 12)
        self.assertEqual(decisions.get("NOT_APPLICABLE_CURRENT_SCOPE"), 48)
        self.assertEqual(sum(row["execution_status"] == "NOT_APPROVED_FOR_IMPLEMENTATION" for row in rows), 12)
        self.assertEqual(sum(row["execution_status"] == "CLOSED_AS_NOT_APPLICABLE" for row in rows), 48)

    def test_primary_topics_keep_canonical_owner_pairings(self):
        intake = read_rows(INTAKE)
        review = read_rows(REVIEW)
        for source, disposition in zip(intake, review):
            if source["applicability"] == "PRIMARY":
                self.assertEqual(source["product"], source["topic_owner_product"])
                self.assertEqual(disposition["review_decision"], "PRIMARY_TOPIC_PIPELINE")
            else:
                self.assertNotEqual(source["product"], source["topic_owner_product"])


if __name__ == "__main__":
    unittest.main()