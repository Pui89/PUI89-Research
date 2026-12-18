import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from research_tools.novelty_watch import TOPICS, load_seen, normalize, run


class NoveltyWatcherTests(unittest.TestCase):
    def test_registry_mapping_has_exactly_eleven_active_topics(self):
        self.assertEqual(set(TOPICS), {"C01", "C02", "S01", "S02", "H01", "H02",
                                      "N01", "V01", "V02", "M01", "M02"})

    def test_normalize_preserves_topic_and_requires_collision_review(self):
        row = normalize({"modelId": "example/model", "sha": "abc123", "tags": []},
                        "robot terrain", "S01")
        self.assertEqual(row["topic_id"], "S01")
        self.assertEqual(row["revision"], "abc123")
        self.assertEqual(row["collision_status"], "NOT_ASSESSED")
        self.assertEqual(row["review_status"], "REVIEW_REQUIRED")

    def test_run_writes_topic_report_and_review_queue(self):
        fake = [{"modelId": "example/model", "lastModified": "2026-12-19T00:00:00Z",
                 "sha": "abc123", "tags": []}]
        with tempfile.TemporaryDirectory() as tmp:
            with patch("research_tools.novelty_watch.fetch_models", return_value=fake):
                result = run(Path(tmp), ["S01", "H02"], 5)
            report = json.loads(Path(result["latest_path"]).read_text(encoding="utf-8"))
            self.assertEqual(report["topic_ids"], ["S01", "H02"])
            self.assertEqual(report["models_returned"], 2)
            self.assertEqual(len(report["review_queue"]), 2)
            self.assertTrue(Path(result["review_queue_path"]).exists())
            self.assertTrue((Path(tmp) / "model_first_seen.json").exists())

    def test_load_seen_handles_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(load_seen(Path(tmp) / "missing.json"), {})


if __name__ == "__main__":
    unittest.main()
