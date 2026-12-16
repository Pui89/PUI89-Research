import math
import unittest

from single_image_3d import EvidenceError
from single_image_3d_primitives import (
    generate_cylinder_ground_truth,
    generate_stepped_prism_ground_truth,
)


class CylinderGroundTruthTests(unittest.TestCase):
    def test_cylinder_analytic_volume_and_area(self):
        row = generate_cylinder_ground_truth(
            cad_id="cyl-1", family_id="cyl-family", radius_mm=10, height_mm=20)
        self.assertAlmostEqual(row["volume_mm3"], math.pi * 2000)
        self.assertAlmostEqual(row["surface_area_mm2"], 600 * math.pi)
        self.assertEqual(row["primitive"], "right_circular_cylinder")
        self.assertEqual(len(row["ground_truth_sha256"]), 64)

    def test_cylinder_deterministic(self):
        args = dict(cad_id="c", family_id="f", radius_mm=4, height_mm=8)
        self.assertEqual(generate_cylinder_ground_truth(**args), generate_cylinder_ground_truth(**args))

    def test_cylinder_rejects_nonpositive_dimensions(self):
        with self.assertRaises(EvidenceError):
            generate_cylinder_ground_truth(cad_id="c", family_id="f", radius_mm=0, height_mm=8)

    def test_cylinder_rejects_non_synthetic_source(self):
        with self.assertRaises(EvidenceError):
            generate_cylinder_ground_truth(
                cad_id="c", family_id="f", radius_mm=4, height_mm=8,
                source_kind="model_prediction")


class SteppedPrismGroundTruthTests(unittest.TestCase):
    def test_stepped_prism_volume_and_exposed_area(self):
        row = generate_stepped_prism_ground_truth(
            cad_id="step-1", family_id="step-family",
            base_x_mm=20, base_y_mm=20, base_height_mm=5,
            upper_x_mm=10, upper_y_mm=10, upper_height_mm=5)
        self.assertAlmostEqual(row["volume_mm3"], 2500)
        # Base area 1200 + upper area 400 - shared faces 2*100.
        self.assertAlmostEqual(row["surface_area_mm2"], 1400)

    def test_offset_upper_block_is_valid_when_inside_base(self):
        row = generate_stepped_prism_ground_truth(
            cad_id="s", family_id="f", base_x_mm=20, base_y_mm=20,
            base_height_mm=5, upper_x_mm=10, upper_y_mm=10,
            upper_height_mm=5, upper_offset_x_mm=10, upper_offset_y_mm=10)
        self.assertEqual(row["dimensions_mm"]["upper"]["offset_x"], 10)

    def test_overhang_is_rejected(self):
        with self.assertRaises(EvidenceError):
            generate_stepped_prism_ground_truth(
                cad_id="s", family_id="f", base_x_mm=20, base_y_mm=20,
                base_height_mm=5, upper_x_mm=10, upper_y_mm=10,
                upper_height_mm=5, upper_offset_x_mm=11)

    def test_negative_offset_is_rejected(self):
        with self.assertRaises(EvidenceError):
            generate_stepped_prism_ground_truth(
                cad_id="s", family_id="f", base_x_mm=20, base_y_mm=20,
                base_height_mm=5, upper_x_mm=10, upper_y_mm=10,
                upper_height_mm=5, upper_offset_x_mm=-1)

    def test_boolean_offset_is_rejected(self):
        with self.assertRaises(EvidenceError):
            generate_stepped_prism_ground_truth(
                cad_id="s", family_id="f", base_x_mm=20, base_y_mm=20,
                base_height_mm=5, upper_x_mm=10, upper_y_mm=10,
                upper_height_mm=5, upper_offset_x_mm=True)

    def test_invalid_split_is_rejected(self):
        with self.assertRaises(EvidenceError):
            generate_stepped_prism_ground_truth(
                cad_id="s", family_id="f", base_x_mm=20, base_y_mm=20,
                base_height_mm=5, upper_x_mm=10, upper_y_mm=10,
                upper_height_mm=5, split="holdout")


if __name__ == "__main__":
    unittest.main()
