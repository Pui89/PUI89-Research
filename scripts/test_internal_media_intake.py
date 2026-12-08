import unittest

from internal_media_intake import (
    download_authorized,
    human_review_is_approved,
    license_allowed,
    validate_asset,
)


def valid_asset():
    return {
        "id": "sample-001",
        "product": "coconut_harvest_ai",
        "media_type": "image",
        "license": "CC BY 4.0",
        "commercial_permission": True,
        "china_origin": False,
        "china_controlled": False,
        "origin_country": "Thailand",
        "rights_holder": "Named rights holder",
        "license_url": "https://example.org/license",
        "source_page": "https://example.org/source",
        "url": "https://example.org/image.jpg",
    }


def approved_asset():
    item = valid_asset()
    item["pui89_human_review"] = {
        "status": "APPROVED",
        "reviewer": "PUI89 authorized reviewer",
        "reviewed_at": "2026-12-08T12:00:00+07:00",
        "evidence_url": "https://example.org/review-evidence",
        "scope": "COMMERCIAL_ML_TRAINING_AND_PRODUCT_USE",
    }
    return item


class CommercialOriginGateTests(unittest.TestCase):
    def test_accepts_metadata_candidate_without_claiming_legal_approval(self):
        self.assertEqual(
            validate_asset(valid_asset()),
            (True, "metadata_gate_passed_not_legal_approval"),
        )

    def test_rejects_noncommercial_licence(self):
        ok, reason = license_allowed("CC BY-NC 4.0", True)
        self.assertFalse(ok)
        self.assertEqual(reason, "license_not_on_pui89_allowlist_or_requires_review")

    def test_holds_sharealike_for_compatibility_review(self):
        ok, _ = license_allowed("CC BY-SA 4.0", True)
        self.assertFalse(ok)

    def test_requires_explicit_commercial_permission(self):
        asset = valid_asset()
        asset["commercial_permission"] = False
        self.assertEqual(validate_asset(asset), (False, "commercial_permission_not_explicit"))

    def test_requires_explicit_non_china_origin_and_control(self):
        asset = valid_asset()
        asset["china_origin"] = None
        self.assertEqual(validate_asset(asset), (False, "non_china_origin_not_explicitly_verified"))
        asset = valid_asset()
        asset["china_controlled"] = True
        self.assertEqual(validate_asset(asset), (False, "non_china_control_not_explicitly_verified"))

    def test_rejects_china_origin_and_common_country_codes(self):
        for country in ("China", "CN", "CHN", "Hong Kong", "Macau"):
            with self.subTest(country=country):
                asset = valid_asset()
                asset["origin_country"] = country
                self.assertEqual(validate_asset(asset), (False, "china_origin_prohibited"))

    def test_requires_rights_holder_and_https_evidence(self):
        asset = valid_asset()
        asset["rights_holder"] = ""
        self.assertEqual(validate_asset(asset), (False, "rights_holder_missing"))
        asset = valid_asset()
        asset["license_url"] = "http://example.org/license"
        self.assertEqual(validate_asset(asset), (False, "license_url_must_be_https"))

    def test_manifest_cannot_self_authenticate_human_review(self):
        self.assertFalse(human_review_is_approved(valid_asset()))
        # Even a complete-looking, editable manifest record is not trusted.
        self.assertFalse(human_review_is_approved(approved_asset()))
        asset = approved_asset()
        asset["pui89_human_review"]["reviewer"] = "Founder"
        asset["pui89_human_review"]["evidence_url"] = "https://pui89.example/approval"
        self.assertFalse(human_review_is_approved(asset))

    def test_download_is_hard_disabled_for_all_manifest_inputs(self):
        self.assertFalse(download_authorized(approved_asset(), False))
        self.assertFalse(download_authorized(valid_asset(), True))
        self.assertFalse(download_authorized(approved_asset(), True))

    def test_unknown_licence_fails_closed(self):
        self.assertEqual(
            license_allowed("unknown", True),
            (False, "license_not_on_pui89_allowlist_or_requires_review"),
        )


if __name__ == "__main__":
    unittest.main()
