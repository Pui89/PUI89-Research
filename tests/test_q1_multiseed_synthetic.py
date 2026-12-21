"""Tests for five-seed Q1 synthetic execution scheduling and evidence gates."""
from __future__ import annotations

import unittest

from research_tools.run_q1_multiseed_synthetic import allocate_workers


class MultiSeedSchedulingTests(unittest.TestCase):
    def test_worker_budget_is_never_oversubscribed(self):
        allocation = allocate_workers(12, 5)
        self.assertEqual(allocation, [3, 3, 2, 2, 2])
        self.assertEqual(sum(allocation), 12)

    def test_single_worker_budget_is_shared_across_seed_jobs(self):
        self.assertEqual(allocate_workers(1, 5), [1, 0, 0, 0, 0])

    def test_invalid_budgets_fail_closed(self):
        for workers, jobs in ((0, 5), (12, 0), (-1, 5)):
            with self.subTest(workers=workers, jobs=jobs):
                with self.assertRaises(ValueError):
                    allocate_workers(workers, jobs)


if __name__ == "__main__":
    unittest.main()
