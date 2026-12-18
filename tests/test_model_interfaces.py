import unittest

from pui89_core.model_interfaces import (
    ActionProposal, ModelArtifact, require_model_clearance,
)


class TestModelInterfaces(unittest.TestCase):
    def test_uncleared_model_is_blocked(self):
        artifact = ModelArtifact(name="tiny-vision", version="candidate")
        with self.assertRaises(PermissionError):
            require_model_clearance(artifact)

    def test_fully_cleared_model_passes_metadata_gate(self):
        artifact = ModelArtifact(
            name="tiny-vision", version="v1",
            code_license_verified=True, weights_license_verified=True,
            commercial_use_approved=True, provenance_verified=True,
            runtime_budget_verified=True,
        )
        require_model_clearance(artifact)

    def test_action_proposal_validation(self):
        proposal = ActionProposal("notify", "test-model", 0.8)
        self.assertEqual(proposal.action, "notify")
        with self.assertRaises(ValueError):
            ActionProposal("notify", "test-model", 1.2)


if __name__ == "__main__":
    unittest.main()
