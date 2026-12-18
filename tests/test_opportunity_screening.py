import unittest

from pui89_opportunity_screening import SCORES, assess


def candidate(**overrides):
    row = {
        "candidate_id": "TEST-01",
        "title": "Test candidate",
        **{field: "2" for field in SCORES},
        "prior_art_refs": "doi:example",
        "closest_work_comparison": "docs/comparison.md",
        "rights_evidence": "docs/rights.md",
        "protocol_evidence": "docs/protocol.md",
    }
    row.update(overrides)
    return row


class ScreeningTests(unittest.TestCase):
    def test_complete_candidate_is_only_prioritized_for_human_review(self):
        result = assess(candidate())
        self.assertEqual(result["decision"], "PRIORITIZE_FOR_HUMAN_REVIEW")
        self.assertEqual(result["score_percent"], 100.0)
        self.assertEqual(result["novelty_status"], "NOT_ESTABLISHED")
        self.assertEqual(result["q1_status"], "NOT_ASSESSED")

    def test_missing_novelty_evidence_forces_hold(self):
        result = assess(candidate(novelty_evidence="1"))
        self.assertEqual(result["decision"], "HOLD_FOR_EVIDENCE")
        self.assertIn("novelty_evidence", result["hard_blockers"])

    def test_score_of_two_without_citation_still_holds(self):
        result = assess(candidate(prior_art_refs=""))
        self.assertEqual(result["decision"], "HOLD_FOR_EVIDENCE")
        self.assertIn("prior_art_refs", result["missing_evidence"])

    def test_missing_score_holds(self):
        result = assess(candidate(rq_clarity=""))
        self.assertEqual(result["decision"], "HOLD_FOR_EVIDENCE")
        self.assertIn("rq_clarity", result["missing_scores"])

    def test_invalid_score_is_rejected(self):
        result = assess(candidate(problem_importance="3"))
        self.assertEqual(result["decision"], "INVALID_INPUT")
        self.assertIn("problem_importance", result["invalid_scores"])

    def test_low_score_is_not_prioritized(self):
        row = candidate(**{field: "1" for field in SCORES})
        # Keep the mandatory novelty/rights gates complete; lower other dimensions.
        row.update(novelty_evidence="2", contribution_distinctness="2", rights_clearance="2")
        result = assess(row)
        self.assertEqual(result["decision"], "LOWER_PRIORITY_REVIEW")


if __name__ == "__main__":
    unittest.main()
