import unittest

from internal_media_intake import license_allowed, validate_asset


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


class CommercialOriginGateTests(unittest.TestCase):
    def test_accepts_explicit_commercial_non_china_candidate(self):
        self.assertEqual(validate_asset(valid_asset()), (True, "metadata_gate_passed_pending_human_review"))

    def test_rejects_research_only_or_noncommercial_licence(self):
        ok, reason = license_allowed("CC BY-NC 4.0", True)
        self.assertFalse(ok)
        self.assertEqual(reason, "license_not_on_pui89_allowlist_or_requires_review")

    def test_requires_explicit_commercial_permission(self):
        asset = valid_asset()
        asset["commercial_permission"] = False
        self.assertEqual(validate_asset(asset), (False, "commercial_permission_not_explicit"))

    def test_requires_explicit_non_china_origin(self):
        asset = valid_asset()
        asset["china_origin"] = None
        self.assertEqual(validate_asset(asset), (False, "non_china_origin_not_explicitly_verified"))

    def test_rejects_china_origin(self):
        asset = valid_asset()
        asset["origin_country"] = "China"
        self.assertEqual(validate_asset(asset), (False, "china_origin_prohibited"))

    def test_requires_explicit_non_china_control(self):
        asset = valid_asset()
        asset["china_controlled"] = True
        self.assertEqual(validate_asset(asset), (False, "non_china_control_not_explicitly_verified"))

    def test_requires_rights_holder_and_evidence_urls(self):
        asset = valid_asset()
        asset["rights_holder"] = ""
        self.assertEqual(validate_asset(asset), (False, "rights_holder_missing"))
        asset = valid_asset()
        asset["license_url"] = "http://example.org/license"
        self.assertEqual(validate_asset(asset), (False, "license_url_must_be_https"))

    def test_rejects_unknown_license_even_if_commercial_permission_claimed(self):
        self.assertEqual(license_allowed("unknown", True), (False, "license_not_on_pui89_allowlist_or_requires_review"))


if __name__ == "__main__":
    unittest.main()
