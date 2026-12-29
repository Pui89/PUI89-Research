"""Tests for multi-seed Q1 synthetic execution scheduling and evidence gates."""
from __future__ import annotations

import unittest

from research_tools.run_q1_multiseed_synthetic import allocate_workers, build_parser


class MultiSeedSchedulingTests(unittest.TestCase):
    def test_synthetic_baseline_requires_explicit_opt_in(self):
        self.assertFalse(build_parser().parse_args([]).authorize_synthetic_baseline)
        self.assertTrue(build_parser().parse_args(["--authorize-synthetic-baseline"]).authorize_synthetic_baseline)
        self.assertFalse(build_parser().parse_args(["--skip-synthetic-baseline"]).authorize_synthetic_baseline)

    def test_worker_budget_is_never_oversubscribed(self):
        allocation = allocate_workers(12, 5)
        self.assertEqual(allocation, [3, 3, 2, 2, 2])
        self.assertEqual(sum(allocation), 12)

    def test_small_budget_queues_seed_jobs_one_worker_at_a_time(self):
        allocation = allocate_workers(1, 5)
        self.assertEqual(allocation, [1, 1, 1, 1, 1])
        self.assertEqual(min(1, len(allocation)), 1)

    def test_invalid_budgets_fail_closed(self):
        for workers, jobs in ((0, 5), (12, 0), (-1, 5)):
            with self.subTest(workers=workers, jobs=jobs):
                with self.assertRaises(ValueError):
                    allocate_workers(workers, jobs)


if __name__ == "__main__":
    unittest.main()
