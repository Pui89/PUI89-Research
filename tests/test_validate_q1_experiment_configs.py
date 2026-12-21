import unittest
from pathlib import Path

from tools.validate_q1_experiment_configs import (
    ROOT, TOPICS, canonical_registry, validate, validate_config,
)


class Q1ExperimentConfigTests(unittest.TestCase):
    def test_all_twelve_configs_match_registry_and_have_dossiers(self):
        result = validate(ROOT)
        self.assertEqual(result["status"], "STRUCTURE_PASS", result["errors"])
        self.assertEqual(result["topic_count"], 12)

    def test_canonical_title_drift_is_rejected(self):
        canonical = canonical_registry(ROOT / "docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md")
        text = (ROOT / "config/q1_experiments/C01.yaml").read_text(encoding="utf-8")
        text = text.replace(canonical["C01"]["title"], "Incorrect title", 1)
        errors = validate_config("C01", text, canonical)
        self.assertTrue(any("canonical_title differs" in error for error in errors))

    def test_human_annotation_or_pseudo_labels_cannot_be_enabled(self):
        canonical = canonical_registry(ROOT / "docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md")
        text = (ROOT / "config/q1_experiments/C01.yaml").read_text(encoding="utf-8")
        text = text.replace("      pseudo_labels: false", "      pseudo_labels: true", 1)
        errors = validate_config("C01", text, canonical)
        self.assertTrue(any("pseudo_labels must be false" in error for error in errors))

    def test_n02_novelty_hold_is_preserved(self):
        canonical = canonical_registry(ROOT / "docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md")
        text = (ROOT / "config/q1_experiments/N02.yaml").read_text(encoding="utf-8")
        text = text.replace('novelty_status: "HOLD"', 'novelty_status: "CLEARED"', 1)
        errors = validate_config("N02", text, canonical)
        self.assertTrue(any("novelty_status must remain HOLD" in error for error in errors))

    def test_random_frame_split_is_rejected(self):
        canonical = canonical_registry(ROOT / "docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md")
        text = (ROOT / "config/q1_experiments/C01.yaml").read_text(encoding="utf-8")
        text = text.replace("random_frame_split_as_primary: false", "random_frame_split_as_primary: true", 1)
        errors = validate_config("C01", text, canonical)
        self.assertTrue(any("random_frame_split_as_primary" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
