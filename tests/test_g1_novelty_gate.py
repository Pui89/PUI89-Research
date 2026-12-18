import unittest
from research_tools.g1_novelty_gate import evaluate, REQUIRED

class G1GateTests(unittest.TestCase):
    def complete_topic(self):
        return {
            "decision":"PASS",
            "evidence":{
                "search_log_refs":["search-log.md#C01"],
                "source_coverage":[
                    {"source_type":"scholarly_metadata","status":"REVIEWED"},
                    {"source_type":"publisher_or_full_text","status":"REVIEWED"},
                    {"source_type":"patent_search","status":"REVIEWED"}],
                "closest_work_full_text_reviews":[{"access_level":"FULL_TEXT_REVIEWED","review_ref":"audit.md#paper-1"}],
                "patent_family_search":[{"search_ref":"patents.md#search-1","jurisdictions":"US, EP, WO"}],
                "claim_to_source_matrix_ref":"matrix.csv#C01",
                "differentiation_and_falsification":"A precise distinction and falsification criterion are documented.",
                "independent_review":"Independent reviewer challenged the claim and documented outcome."
            },
            "approval":{"reviewer":"Independent reviewer","approval_date":"2026-12-19",
                       "decision_note":"Human approval after evidence review.","evidence_refs":["audit.md#decision"]}
        }

    def test_complete_packet_has_no_structural_blockers(self):
        self.assertEqual(evaluate(self.complete_topic()), [])

    def test_hold_is_not_pass(self):
        topic=self.complete_topic()
        topic["decision"]="HOLD"
        self.assertTrue(any("explicitly PASS" in x for x in evaluate(topic)))

    def test_abstract_only_does_not_pass(self):
        topic=self.complete_topic()
        topic["evidence"]["closest_work_full_text_reviews"][0]["access_level"]="ABSTRACT_ONLY"
        self.assertTrue(any("full-text" in x for x in evaluate(topic)))

    def test_missing_patent_jurisdictions_blocks(self):
        topic=self.complete_topic()
        topic["evidence"]["patent_family_search"][0]["jurisdictions"]=""
        self.assertTrue(any("patent search record" in x for x in evaluate(topic)))

    def test_missing_source_category_blocks(self):
        topic=self.complete_topic()
        topic["evidence"]["source_coverage"].pop()
        self.assertTrue(any("source category" in x for x in evaluate(topic)))

if __name__ == "__main__":
    unittest.main()
