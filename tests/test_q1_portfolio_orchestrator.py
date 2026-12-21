"""Unit tests for the PUI89 Q1 portfolio orchestrator."""
from __future__ import annotations

import hashlib
import tempfile
import unittest
from pathlib import Path

from research_tools.run_q1_portfolio import (
    build_fast_track_command,
    hash_artifacts,
)


class Q1PortfolioOrchestratorTests(unittest.TestCase):
    def test_fast_track_command_uses_full_parallelism_and_explicit_baseline_flag(self):
        command = build_fast_track_command(
            "python", Path("/repo"), Path("/out"), 1200, 8901, 12, 72, 1800,
            plan_only=False, authorize_synthetic_baseline=True,
        )
        self.assertEqual(command[command.index("--topic-workers") + 1], "12")
        self.assertEqual(command[command.index("--workstream-workers") + 1], "72")
        self.assertIn("--authorize-synthetic-baseline", command)
        self.assertNotIn("--plan-only", command)

    def test_plan_only_does_not_authorize_baseline(self):
        command = build_fast_track_command(
            "python", Path("/repo"), Path("/out"), 1200, 8901, 12, 72, 1800,
            plan_only=True, authorize_synthetic_baseline=False,
        )
        self.assertIn("--plan-only", command)
        self.assertNotIn("--authorize-synthetic-baseline", command)

    def test_artifact_hashing_records_regular_files_and_skips_symlinks(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            sample = root / "sample.txt"
            sample.write_text("pui89", encoding="utf-8")
            result = hash_artifacts(root)
            self.assertEqual(result["sample.txt"]["bytes"], 5)
            self.assertEqual(result["sample.txt"]["sha256"], hashlib.sha256(b"pui89").hexdigest())
            link = root / "linked.txt"
            try:
                link.symlink_to(sample)
            except (OSError, NotImplementedError):
                pass
            self.assertNotIn("linked.txt", hash_artifacts(root))


if __name__ == "__main__":
    unittest.main()
