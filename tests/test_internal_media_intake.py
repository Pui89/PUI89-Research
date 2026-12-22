"""Unit tests for the fail-closed PUI89 media intake gate."""
import importlib.util
import pathlib
import unittest

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "internal_media_intake.py"
SPEC = importlib.util.spec_from_file_location("internal_media_intake", MODULE_PATH)
INTAKE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(INTAKE)


def asset(**overrides):
    value = {
        "product": "ai_home",
        "media_type": "image",
        "license": "CC0-1.0",
        "commercial_permission": True,
        "origin_country": "Germany",
        "publisher_country": "United States",
        "control_country": "United States",
        "rights_holder": "Example rights holder",
        "license_url": "https://example.org/license",
        "source_page": "https://example.org/source",
        "url": "https://example.org/image.jpg",
        "pui89_human_review": {
            "status": "APPROVED",
            "reviewer": "Founder-approved reviewer",
            "evidence_url": "https://example.org/rights-evidence",
            "scope": "COMMERCIAL_ML_TRAINING_AND_PRODUCT_USE",
            "reviewed_at": "2026-12-14T10:00:00+07:00",
        },
    }
    value.update(overrides)
    return value


class IntakeGateTests(unittest.TestCase):
    def test_valid_non_china_asset_passes_metadata_gate(self):
        self.assertEqual(INTAKE.validate_asset(asset())[0], True)

    def test_china_capture_is_rejected(self):
        self.assertEqual(
            INTAKE.validate_asset(asset(origin_country="China")),
            (False, "origin_country_china_excluded"),
        )

    def test_china_publisher_is_rejected(self):
        self.assertEqual(
            INTAKE.validate_asset(asset(publisher_country="CN")),
            (False, "publisher_country_china_excluded"),
        )

    def test_china_control_is_rejected(self):
        self.assertEqual(
            INTAKE.validate_asset(asset(control_country="People's Republic of China")),
            (False, "control_country_china_excluded"),
        )

    def test_unknown_control_country_is_held(self):
        self.assertEqual(
            INTAKE.validate_asset(asset(control_country="")),
            (False, "control_country_missing_hold"),
        )

    def test_download_requires_explicit_flag_and_review(self):
        self.assertTrue(INTAKE.download_authorized(asset(), True))
        self.assertFalse(INTAKE.download_authorized(asset(), False))

    def test_missing_review_blocks_download(self):
        self.assertFalse(INTAKE.download_authorized(asset(pui89_human_review={}), True))

    def test_noncommercial_license_is_rejected(self):
        self.assertFalse(INTAKE.validate_asset(asset(license="CC BY-NC 4.0"))[0])


if __name__ == "__main__":
    unittest.main()
