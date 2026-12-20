"""Unit tests for the read-only CLI-Anything preflight."""
import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch

MODULE_PATH = Path(__file__).with_name("preflight.py")
SPEC = importlib.util.spec_from_file_location("pui89_cli_preflight", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class PreflightTests(unittest.TestCase):
    def test_locate_finds_path_command(self):
        with patch.object(MODULE.shutil, "which", return_value="/usr/bin/blender"):
            result = MODULE.locate("blender", ["blender"])
        self.assertEqual(result["status"], "FOUND")
        self.assertEqual(result["path"], "/usr/bin/blender")

    def test_locate_reports_missing_command(self):
        with patch.object(MODULE.shutil, "which", return_value=None):
            with patch.object(MODULE.os, "name", "posix"):
                result = MODULE.locate("blender", ["blender"])
        self.assertEqual(result["status"], "NOT_FOUND")
        self.assertIsNone(result["path"])

    def test_registry_contains_four_target_applications(self):
        expected = {"blender", "gimp", "freecad", "libreoffice"}
        self.assertTrue(expected.issubset(set(MODULE.TOOLS)))

    def test_script_has_no_install_or_network_tool_entry(self):
        self.assertNotIn("pip_install", MODULE.TOOLS)
        self.assertNotIn("network", MODULE.TOOLS)


if __name__ == "__main__":
    unittest.main()
