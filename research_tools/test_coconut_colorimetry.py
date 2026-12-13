import tempfile
import unittest
from pathlib import Path

from PIL import Image

from coconut_colorimetry import (
    analyze_image,
    apply_rgb_affine,
    fit_calibration_from_image,
    fit_rgb_affine,
    rgb_to_lab,
    stage_from_lab,
)


class CoconutColorimetryTests(unittest.TestCase):
    def test_srgb_white_maps_near_lab_reference(self):
        lab = rgb_to_lab((255, 255, 255))
        self.assertAlmostEqual(lab[0], 100.0, places=2)
        self.assertAlmostEqual(lab[1], 0.0, places=2)
        self.assertAlmostEqual(lab[2], 0.0, places=2)

    def test_srgb_black_maps_near_zero(self):
        self.assertEqual(rgb_to_lab((0, 0, 0)), (0.0, 0.0, 0.0))

    def test_affine_fit_recovers_identity_transform(self):
        pairs = [
            {"observed_rgb": [0, 0, 0], "reference_rgb": [0, 0, 0]},
            {"observed_rgb": [255, 0, 0], "reference_rgb": [255, 0, 0]},
            {"observed_rgb": [0, 255, 0], "reference_rgb": [0, 255, 0]},
            {"observed_rgb": [0, 0, 255], "reference_rgb": [0, 0, 255]},
            {"observed_rgb": [255, 255, 255], "reference_rgb": [255, 255, 255]},
        ]
        matrix = fit_rgb_affine(pairs)
        self.assertEqual(
            tuple(round(v) for v in apply_rgb_affine((12, 34, 56), matrix)),
            (12, 34, 56),
        )

    def test_calibration_is_fitted_from_fixed_patch_rois_and_held_pending(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "chart.png"
            image = Image.new("RGB", (40, 10))
            colors = [(0, 0, 0), (255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 255)]
            for i, color in enumerate(colors):
                for x in range(i * 8, (i + 1) * 8):
                    for y in range(10):
                        image.putpixel((x, y), color)
            image.save(path)
            patches = [
                {"roi_normalized_xyxy": [i / 5, 0, (i + 1) / 5, 1], "reference_rgb": list(color)}
                for i, color in enumerate(colors)
            ]
            calibration = fit_calibration_from_image(path, {
                "calibration_id": "SYNTHETIC-CHART",
                "patches": patches,
            })
        self.assertEqual(calibration["patch_count"], 5)
        self.assertEqual(calibration["approval_status"], "PENDING_VALIDATION")
        self.assertEqual(
            tuple(round(v) for v in apply_rgb_affine((30, 60, 90), calibration["rgb_affine_3x4"])),
            (30, 60, 90),
        )

    def test_calibration_fit_rejects_singular_patch_set(self):
        pairs = [
            {"observed_rgb": [20, 20, 20], "reference_rgb": [30, 30, 30]}
            for _ in range(4)
        ]
        with self.assertRaisesRegex(ValueError, "singular"):
            fit_rgb_affine(pairs)

    def test_stage_is_unknown_without_approved_calibration(self):
        bands = {stage: {} for stage in ("YOUNG_GREEN", "MATURE_GREEN", "YELLOW", "BROWN")}
        stage, reason = stage_from_lab((50, 0, 0), bands, False)
        self.assertEqual(stage, "UNKNOWN")
        self.assertEqual(reason, "CALIBRATION_NOT_APPROVED")

    def test_stage_is_unknown_for_overlapping_bands(self):
        bands = {
            stage: {"min": [0, -100, -100], "max": [100, 100, 100]}
            for stage in ("YOUNG_GREEN", "MATURE_GREEN", "YELLOW", "BROWN")
        }
        self.assertEqual(stage_from_lab((50, 0, 0), bands, True)[0], "UNKNOWN")

    def test_image_pipeline_defaults_to_unknown_and_never_creates_pseudolabel(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "synthetic.png"
            Image.new("RGB", (20, 20), (120, 150, 70)).save(path)
            report = analyze_image(path)
        self.assertEqual(report["appearance_stage"], "UNKNOWN")
        self.assertFalse(report["pseudo_label_generated"])
        self.assertFalse(report["training_started"])
        self.assertFalse(report["biological_maturity_inferred"])

    def test_image_pipeline_emits_only_preapproved_appearance_band(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "synthetic.png"
            Image.new("RGB", (20, 20), (255, 255, 0)).save(path)
            calibration = {
                "calibration_id": "SYNTHETIC-IDENTITY-ONLY",
                "rgb_affine_3x4": [[255, 0, 0, 0], [0, 255, 0, 0], [0, 0, 255, 0]],
                "approval_status": "APPROVED",
                "lab_bands_status": "APPROVED",
                "lab_bands": {
                    "YOUNG_GREEN": {"min": [0, -128, -128], "max": [50, -20, 40]},
                    "MATURE_GREEN": {"min": [50, -128, -128], "max": [90, -20, 40]},
                    "YELLOW": {"min": [90, -30, 80], "max": [100, -10, 110]},
                    "BROWN": {"min": [0, 10, 0], "max": [60, 100, 100]},
                },
            }
            report = analyze_image(path, calibration)
        self.assertEqual(report["appearance_stage"], "YELLOW")
        self.assertFalse(report["biological_maturity_inferred"])
        self.assertIn("SYNTHETIC", report["calibration_id"])


if __name__ == "__main__":
    unittest.main()
