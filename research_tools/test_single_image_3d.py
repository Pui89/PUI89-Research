import unittest
from single_image_3d import (
    EvidenceError, assess_image_evidence, audit_split_leakage,
    build_inspection_record, evaluate_dimensions, generate_box_ground_truth,
    reliability_report, render_box_ppm, calibrate_planar_scale, measure_planar_span,
    check_product_claim,
)


class GroundTruthTests(unittest.TestCase):
    def test_cad_truth_is_deterministic_and_geometry_derived(self):
        args = dict(cad_id="cad-001", family_id="family-A", dimensions_mm={"x": 30, "y": 20, "z": 10})
        a = generate_box_ground_truth(**args)
        b = generate_box_ground_truth(**args)
        self.assertEqual(a, b)
        self.assertEqual(a["dimensions_mm"]["volume_mm3"], 6000)
        self.assertEqual(a["ground_truth_method"], "analytic_parametric_cad_geometry")

    def test_hidden_axis_is_not_claimed_observable(self):
        row = generate_box_ground_truth(cad_id="c", family_id="f", dimensions_mm={"x": 1, "y": 2, "z": 3}, visible_axes=("x", "y"))
        self.assertEqual(row["occluded_axes"], ["z"])

    def test_synthetic_ppm_render_is_deterministic(self):
        dims = {"x": 30, "y": 20, "z": 10}
        a = render_box_ppm(dims, width=64, height=64)
        b = render_box_ppm(dims, width=64, height=64)
        self.assertEqual(a, b)
        self.assertTrue(a.startswith("P3\n64 64\n255\n"))

    def test_invalid_camera_elevation_rejected(self):
        with self.assertRaises(EvidenceError):
            render_box_ppm({"x": 1, "y": 2, "z": 3}, elevation_degrees=90)

    def test_invalid_dimension_rejected(self):
        with self.assertRaises(EvidenceError):
            generate_box_ground_truth(cad_id="c", family_id="f", dimensions_mm={"x": 1, "y": 0, "z": 3})


class MetricsTests(unittest.TestCase):
    def test_dimension_metrics(self):
        result = evaluate_dimensions({"x": 10, "y": 20}, {"x": 10.1, "y": 19.9}, tolerance_mm=0.2)
        self.assertAlmostEqual(result["mae_mm"], 0.1)
        self.assertTrue(result["within_tolerance"])
        self.assertFalse(result["false_accept"])

    def test_system_false_accept_is_counted(self):
        result = evaluate_dimensions({"x": 10}, {"x": 10.5}, tolerance_mm=0.2, system_accepted=True)
        self.assertTrue(result["false_accept"])

    def test_unknown_dimensions_abstain(self):
        result = evaluate_dimensions({"x": 10}, {"x": None}, tolerance_mm=0.1)
        self.assertEqual(result["status"], "ABSTAIN")

    def test_image_without_scale_never_claims_absolute_dimensions(self):
        result = assess_image_evidence(blur_score=2, clipping_fraction=0, occlusion_fraction=0, calibrated_scale_mm_per_pixel=None, image_width_px=640, image_height_px=480)
        self.assertFalse(result["absolute_dimensions_supported"])
        self.assertTrue(result["relative_geometry_only"])

    def test_planar_scale_calibration_and_measurement(self):
        calibration = calibrate_planar_scale(known_length_mm=20, measured_pixels=100)
        measured = measure_planar_span(measured_pixels=50, mm_per_pixel=calibration["mm_per_pixel"], scale_uncertainty_mm_per_pixel=calibration["standard_uncertainty_mm_per_pixel"])
        self.assertAlmostEqual(measured["length_mm"], 10.0)
        self.assertEqual(measured["measurement_scope"], "planar_in_image_only")
        self.assertEqual(measured["hidden_or_depth_axis"], "UNKNOWN")

    def test_reliability_coverage(self):
        result = reliability_report([0.2, 0.1], [0.0, 0.3])
        self.assertEqual(result["empirical_bound_coverage"], 0.5)
        self.assertEqual(result["undercovered_indices"], [1])


class GovernanceTests(unittest.TestCase):
    def test_split_leakage_detected_by_cad_family(self):
        result = audit_split_leakage([
            {"sample_id": "a", "split": "train", "cad_family_id": "same"},
            {"sample_id": "b", "split": "test", "cad_family_id": "same"},
        ])
        self.assertEqual(result["status"], "FAIL")

    def test_rights_gate_blocks_unapproved_source(self):
        with self.assertRaises(EvidenceError):
            build_inspection_record(sample_id="s", image_sha256="a" * 64, source_rights_status="PENDING", model_id="m", prediction_mm={}, calibrated_scale=False)

    def test_product_scope_blocks_safety_release_claim(self):
        result = check_product_claim("pui89_ai_global_suv", "safety_critical_part_release")
        self.assertEqual(result["status"], "BLOCKED")
        self.assertFalse(result["product_approval"])

    def test_unknown_product_claim_is_held(self):
        result = check_product_claim("unknown", "visible_component_inspection")
        self.assertEqual(result["status"], "BLOCKED")

    def test_predictions_never_become_ground_truth(self):
        row = build_inspection_record(sample_id="s", image_sha256="a" * 64, source_rights_status="APPROVED", model_id="m", prediction_mm={"x": 1}, calibrated_scale=True)
        self.assertEqual(row["ground_truth_status"], "NOT_AVAILABLE")
        self.assertFalse(row["human_annotation_used"])
        self.assertFalse(row["pseudo_labels_used"])
        self.assertFalse(row["safety_release_authorized"])


if __name__ == "__main__":
    unittest.main()
