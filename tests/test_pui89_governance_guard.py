import unittest

from research_tools.pui89_governance_guard import table_contract


class GovernanceTableContractTests(unittest.TestCase):
    def test_canonical_registry_table_checks_product_and_title(self):
        lines = [
            "| ID | Product | Canonical working title | Scope |",
            "|---|---|---|---|",
            "| C01 | Coconut Harvest AI | Canonical title | scope |",
        ]
        self.assertEqual(table_contract(lines, 2), (True, True))

    def test_working_focus_table_checks_product_but_allows_shortened_focus(self):
        lines = [
            "| ID | Product | Working research focus | Novelty question |",
            "|---|---|---|---|",
            "| C01 | Coconut Harvest AI | Short display focus | question |",
        ]
        self.assertEqual(table_contract(lines, 2), (True, False))

    def test_combined_product_and_scope_column_is_not_product_only(self):
        lines = [
            "| ID | Product / approved study | Method upgrade |",
            "|---|---|---|",
            "| C01 | Coconut — appearance classification | Method |",
        ]
        self.assertEqual(table_contract(lines, 2), (False, False))

    def test_discovery_table_is_not_mistaken_for_product_registry(self):
        lines = [
            "| Topic | Candidate lead | Relevance to screen | Source |",
            "|---|---|---|---|",
            "| C01 | Paper A | Candidate overlap | DOI |",
        ]
        self.assertEqual(table_contract(lines, 2), (False, False))

    def test_topic_rows_without_explicit_table_header_are_ignored(self):
        lines = ["Intro text", "| C01 | Some text |"]
        self.assertEqual(table_contract(lines, 1), (False, False))


if __name__ == "__main__":
    unittest.main()
