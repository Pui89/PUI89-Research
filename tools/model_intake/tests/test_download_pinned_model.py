import argparse
import unittest

from tools.model_intake.download_pinned_model import MODEL, require_attestations


def args(**overrides):
    values = dict(
        rights_review_id="RR-1",
        commercial_training_rights_evidence="evidence-1",
        origin_control_review_id="OC-1",
        source_country="Germany",
        beneficial_owner_country="France",
        processing_country="Thailand",
        founder_approval=True,
    )
    values.update(overrides)
    return argparse.Namespace(**values)


class IntakeTests(unittest.TestCase):
    def test_pinned_revision_and_digest_are_present(self):
        self.assertEqual(len(MODEL["sha256"]), 64)
        self.assertEqual(len(MODEL["revision"]), 40)

    def test_missing_evidence_blocks(self):
        with self.assertRaises(SystemExit):
            require_attestations(args(rights_review_id=""))

    def test_china_origin_blocks(self):
        with self.assertRaises(SystemExit):
            require_attestations(args(source_country="China"))

    def test_missing_founder_approval_blocks(self):
        with self.assertRaises(SystemExit):
            require_attestations(args(founder_approval=False))

    def test_complete_non_china_evidence_passes_metadata_gate(self):
        require_attestations(args())


if __name__ == "__main__":
    unittest.main()
