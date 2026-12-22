import unittest

from tools.training.grouped_split import assign_group, plan


class GroupedSplitTests(unittest.TestCase):
    def test_same_group_never_crosses_splits(self):
        result = plan({"files": [
            {"path": "a/1.jpg", "group_id": "orchard-1/tree-4"},
            {"path": "a/2.jpg", "group_id": "orchard-1/tree-4"},
            {"path": "b/1.jpg", "group_id": "orchard-2/tree-1"},
        ]})
        by_group = {}
        for row in result["assignments"]:
            by_group.setdefault(row["group_id"], set()).add(row["split"])
        self.assertTrue(all(len(splits) == 1 for splits in by_group.values()))

    def test_deterministic_for_same_seed(self):
        group = "vehicle-drive-2026-01"
        self.assertEqual(assign_group(group, "seed-a", .7, .15),
                         assign_group(group, "seed-a", .7, .15))

    def test_seed_can_change_assignment(self):
        # The function is deterministic; different seeds are allowed to differ.
        outputs = {assign_group("group-1", f"seed-{i}", .7, .15)
                   for i in range(100)}
        self.assertGreaterEqual(len(outputs), 2)

    def test_rejects_missing_group(self):
        with self.assertRaisesRegex(ValueError, "group_id"):
            plan({"files": [{"path": "x.jpg"}]})

    def test_rejects_duplicate_and_unsafe_paths(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            plan({"files": [
                {"path": "x.jpg", "group_id": "g1"},
                {"path": "x.jpg", "group_id": "g2"},
            ]})
        with self.assertRaisesRegex(ValueError, "unsafe"):
            plan({"files": [{"path": "../x.jpg", "group_id": "g1"}]})

    def test_never_approves_training(self):
        result = plan({"files": [{"path": "x.jpg", "group_id": "g1"}]})
        self.assertIs(result["training_approved"], False)


if __name__ == "__main__":
    unittest.main()
