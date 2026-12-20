"""Tests for read-only CLI-Anything package metadata screening."""
import unittest
from unittest.mock import Mock

from package_metadata_screen import collect, normalize


def fake_dist(name, version="0.1.0", requires=None, direct_url=None):
    dist = Mock()
    dist.metadata.get.side_effect = lambda key, default=None: (
        name if key == "Name" else default
    )
    dist.metadata.get_all.return_value = ["License :: OSI Approved :: MIT License"]
    dist.version = version
    dist.requires = requires or []
    dist.read_text.return_value = direct_url
    return dist


class PackageMetadataScreenTests(unittest.TestCase):
    def test_normalizes_python_distribution_names(self):
        self.assertEqual(normalize("CLI_Anything.Hub"), "cli-anything-hub")

    def test_reports_matching_installed_package(self):
        report = collect([fake_dist("cli-anything-hub", "1.2.3")])
        self.assertEqual(len(report["installed_candidates"]), 1)
        self.assertEqual(report["installed_candidates"][0]["version"], "1.2.3")
        self.assertIn("cli-anything-blender", report["not_found"])

    def test_reports_dependencies_and_direct_url_metadata(self):
        dist = fake_dist(
            "cli-anything-blender",
            requires=["example-dependency>=1"],
            direct_url='{"url":"file:///local/source"}',
        )
        report = collect([dist])
        item = report["installed_candidates"][0]
        self.assertEqual(item["requires_dist"], ["example-dependency>=1"])
        self.assertTrue(item["direct_url_metadata_present"])

    def test_does_not_mark_metadata_as_approval(self):
        report = collect([fake_dist("cli-anything-gimp")])
        self.assertIn("not proof", report["installed_candidates"][0]["screening_note"])
        self.assertFalse(report["policy"]["network_access"])
        self.assertFalse(report["policy"]["package_imports"])
        self.assertFalse(report["policy"]["install_actions"])

    def test_ignores_unrelated_distributions(self):
        report = collect([fake_dist("requests")])
        self.assertEqual(report["installed_candidates"], [])
        self.assertEqual(len(report["not_found"]), 3)


if __name__ == "__main__":
    unittest.main()
