import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class FastTrackCLIImportTests(unittest.TestCase):
    def test_fast_track_plan_cli_imports_from_repository_root(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "tools/shared_ai_core/run_fast_track_plan.py"), "--help"],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("execution plan", result.stdout.lower())

    def test_fast_track_screen_cli_imports_from_repository_root(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "tools/shared_ai_core/screen_fast_track.py"), "--help"],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("evidence-readiness", result.stdout.lower())


if __name__ == "__main__":
    unittest.main()
