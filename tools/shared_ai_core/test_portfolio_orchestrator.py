import unittest
from tools.shared_ai_core.portfolio_orchestrator import build_plan, evaluate_scalar_records, asset_ready, d7_ready

class PortfolioOrchestratorTests(unittest.TestCase):
    def test_fail_closed_without_assets_or_approval(self):
        registry={"workstreams":[{"workstream_id":"PR01-P01","product_id":"PR01","topic_id":"P01",
          "model_adapter_status":"REGISTERED","trainer_status":"IMPLEMENTED","model_candidate_status":"APPROVED"}]}
        plan=build_plan(registry)
        self.assertEqual(plan["workstreams"],1)
        self.assertEqual(plan["trainable_workstreams"],0)
        self.assertEqual(plan["rows"][0]["training_status"],"BLOCKED")

    def test_d7_is_scoped_to_workstream(self):
        approval={"approval_id":"D7-1","approver":"Founder","approved_at_utc":"2026-12-13T00:00:00Z",
                  "approved_workstreams":["PR01-P01"]}
        self.assertTrue(d7_ready(approval,"PR01-P01")[0])
        self.assertFalse(d7_ready(approval,"PR01-P02")[0])

    def test_scalar_regression_metrics(self):
        result=evaluate_scalar_records([{"y_true":1,"y_pred":2},{"y_true":3,"y_pred":3}],"regression")
        self.assertEqual(result["mae"],0.5)
        self.assertAlmostEqual(result["rmse"],2**-0.5)

    def test_scalar_classification_metrics(self):
        result=evaluate_scalar_records([{"y_true":"a","y_pred":"a"},{"y_true":"b","y_pred":"a"}],"classification")
        self.assertEqual(result["accuracy"],0.5)
        self.assertEqual(result["per_class"]["a"]["precision"],0.5)

    def test_asset_requires_every_gate(self):
        ok,reason=asset_ready({"decision":"PASS"})
        self.assertFalse(ok)
        self.assertIn("d2_rights",reason)

if __name__=="__main__": unittest.main()
