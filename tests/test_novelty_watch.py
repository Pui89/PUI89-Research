import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from research_tools.novelty_watch import MODES, TOPICS, load_seen, normalize, run


class NoveltyWatcherTests(unittest.TestCase):
    def test_registry_mapping_has_exactly_eleven_active_topics(self):
        self.assertEqual(set(TOPICS), {"C01", "C02", "S01", "S02", "H01", "H02",
                                      "N01", "V01", "V02", "M01", "M02"})

    def test_broad_discovery_modes_exist(self):
        self.assertTrue({"perception", "action", "tiny", "robotics", "multimodal",
                         "vision3d", "edge"}.issubset(MODES))

    def test_normalize_marks_tiny_candidate_as_heuristic(self):
        row = normalize({"modelId": "example/tiny-model", "sha": "abc123", "tags": []},
                        "tiny model", None, "tiny")
        self.assertTrue(row["tiny_candidate"])
        self.assertEqual(row["size_evidence"], "name_or_tag_keyword")
        self.assertEqual(row["collision_status"], "NOT_ASSESSED")
        self.assertEqual(row["review_status"], "REVIEW_REQUIRED")

    def test_parameter_count_is_used_for_tiny_candidate(self):
        row = normalize({"modelId": "example/model", "safetensors": {"parameters": {"F32": 450000000}}, "tags": []},
                        "compact model", None, "tiny")
        self.assertEqual(row["parameter_count"], 450000000)
        self.assertTrue(row["tiny_candidate"])
        self.assertEqual(row["size_evidence"], "parameter_count")

    def test_run_deduplicates_model_and_preserves_topic_matches(self):
        fake = [{"modelId": "example/model", "lastModified": "2026-12-19T00:00:00Z",
                 "sha": "abc123", "tags": []}]
        with tempfile.TemporaryDirectory() as tmp:
            with patch("research_tools.novelty_watch.fetch_models", return_value=fake):
                result = run(Path(tmp), ["S01", "H02"], 5, "topics")
            report = json.loads(Path(result["latest_path"]).read_text(encoding="utf-8"))
            self.assertEqual(report["topic_ids"], ["S01", "H02"])
            self.assertEqual(report["models_returned"], 1)
            self.assertEqual(report["models"][0]["related_topic_ids"], ["S01", "H02"])
            self.assertEqual(len(report["review_queue"]), 1)
            self.assertTrue(Path(result["review_queue_path"]).exists())
            self.assertTrue((Path(tmp) / "model_first_seen.json").exists())

    def test_all_mode_includes_global_latest_and_category_modes(self):
        fake = [{"modelId": "example/latest", "lastModified": "2026-12-19T00:00:00Z",
                 "sha": "abc123", "tags": []}]
        with tempfile.TemporaryDirectory() as tmp:
            with patch("research_tools.novelty_watch.fetch_models", return_value=fake) as mocked:
                result = run(Path(tmp), list(TOPICS), 2, "all")
            report = json.loads(Path(result["latest_path"]).read_text(encoding="utf-8"))
            self.assertGreater(result["jobs_attempted"], len(TOPICS))
            self.assertIn("latest_global", report["by_discovery_mode"])
            self.assertIn("robotics", report["by_discovery_mode"])
            self.assertIn("action", report["by_discovery_mode"])
            self.assertEqual(report["models_returned"], 1)
            self.assertGreater(mocked.call_count, 1)

    def test_load_seen_handles_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(load_seen(Path(tmp) / "missing.json"), {})


if __name__ == "__main__":
    unittest.main()
