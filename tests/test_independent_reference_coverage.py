"""Analytical limiting-case and fail-closed tests for all 12 independent reference candidates."""
import math
import unittest

from pui89_core import independent_references as ref


class IndependentReferenceCoverageTests(unittest.TestCase):
    def test_registry_covers_exact_canonical_12(self):
        self.assertEqual(set(ref.TOPIC_REFERENCE_FUNCTIONS), {
            "C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02"
        })
        for name in ref.TOPIC_REFERENCE_FUNCTIONS.values():
            self.assertTrue(callable(getattr(ref, name)))

    def test_c01_bins_and_abstains_at_boundary(self):
        self.assertEqual(ref.c01_appearance_group_reference(0,0,0,0)["value"], "appearance_group_1")
        self.assertEqual(ref.c01_appearance_group_reference(359,1,1,1)["value"], "appearance_group_4")
        self.assertEqual(ref.c01_appearance_group_reference(0,1.0,1.0,0.5)["status"], "UNKNOWN")

    def test_c02_exact_two_view_triangulation(self):
        point=(0.2,0.1,4.0); fx=800; fy=800; cx=640; cy=360
        views=[]
        for x in (-0.5,0.5):
            views.append({"camera_center_m":[x,0,0],
                "pixel_u_px":fx*(point[0]-x)/point[2]+cx,
                "pixel_v_px":fy*point[1]/point[2]+cy})
        result=ref.c02_multiview_triangulation_reference(views,fx_px=fx,fy_px=fy,cx_px=cx,cy_px=cy)
        self.assertEqual(result["status"],"KNOWN")
        for a,b in zip(result["point_m"],point): self.assertAlmostEqual(a,b,places=8)

    def test_c02_degenerate_views_abstain(self):
        views=[{"camera_center_m":[0,0,0],"pixel_u_px":640,"pixel_v_px":360}]*2
        self.assertEqual(ref.c02_multiview_triangulation_reference(views,fx_px=800,fy_px=800,cx_px=640,cy_px=360)["status"],"UNKNOWN")

    def test_s01_support_polygon_inside_and_outside(self):
        square=[[-1,-1],[1,-1],[1,1],[-1,1]]
        inside=ref.s01_traversability_reference(slope_deg=0,roughness_index=0,step_height_m=0,
            footprint_clearance_m=.3,friction_coefficient=.8,support_polygon_xy_m=square)
        outside=ref.s01_traversability_reference(slope_deg=0,roughness_index=0,step_height_m=0,
            footprint_clearance_m=.3,friction_coefficient=.8,support_polygon_xy_m=square,projected_com_xy_m=(2,0))
        self.assertTrue(inside["traversable"]); self.assertFalse(outside["traversable"])

    def test_s02_nominal_gait_is_not_fault(self):
        phase=[2*math.pi*1.5*i/100 for i in range(100)]
        y=[.3*math.sin(p)+.1*math.sin(2*p) for p in phase]
        result=ref.s02_vibration_source_reference(y,phase,[0]*100,sample_rate_hz=100)
        self.assertEqual(result["status"],"KNOWN")
        self.assertLess(result["noncontact_residual_rms_mps2"],1e-8)

    def test_h01_counts_anonymous_points_only(self):
        poly=[[0,0],[2,0],[2,2],[0,2]]
        result=ref.h01_identity_free_occupancy_reference(poly,[[1,1],[3,3]])
        self.assertEqual(result["occupancy_count"],1)
        self.assertFalse(result["identity_fields_used"])

    def test_h02_requires_sufficient_fresh_modalities(self):
        obs={"water":0,"smoke":0,"temperature":20,"electrical":1}
        faults={k:False for k in obs}; ages={k:0 for k in obs}
        self.assertEqual(ref.h02_hazard_evidence_reference(obs,faults,ages)["status"],"NO_HAZARD_SUPPORTED")
        self.assertEqual(ref.h02_hazard_evidence_reference(obs,{"water":True,"smoke":True,"temperature":True,"electrical":False},ages)["status"],"UNKNOWN")

    def test_n01_impulse_analytic_constant_force(self):
        result=ref.n01_handling_impulse_reference([0,.1,.2],[10,10,10],event_threshold_n=5,max_gap_s=.11)
        self.assertAlmostEqual(result["total_contact_impulse_ns"],2.0,places=8)

    def test_n02_rc_step_matches_closed_form(self):
        r,c,q,dt=2.0,5.0,10.0,1.0
        result=ref.n02_thermal_rc_reference([0,dt],[q,q],ambient_c=20,
            resistance_k_per_w=r,capacitance_j_per_k=c)
        expected=20+q*r*(1-math.exp(-dt/(r*c)))
        self.assertAlmostEqual(result["predicted_temperature_c"][1],expected,places=10)
        self.assertAlmostEqual(result["steady_state_temperature_c"],40.0,places=10)

    def test_v01_constant_velocity_ttc(self):
        result=ref.v01_trajectory_water_hazard_reference(relative_position_m=[10,0],
            relative_velocity_mps=[-2,0],water_depth_m=0,max_water_depth_m=.2)
        self.assertAlmostEqual(result["time_to_collision_s"],5.0)
        self.assertFalse(result["hazard_supported"])

    def test_v02_asynchronous_alignment_and_abstention(self):
        streams={"a":[{"timestamp_s":1.0,"risk_score":.8}],
                 "b":[{"timestamp_s":1.02,"risk_score":.7}]}
        ok=ref.v02_asynchronous_evidence_reference(streams,query_time_s=1.01)
        self.assertEqual(ok["status"],"RISK_SUPPORTED")
        streams["b"]=[{"timestamp_s":1.02,"risk_score":.0}]
        self.assertEqual(ref.v02_asynchronous_evidence_reference(streams,query_time_s=1.01)["status"],"UNKNOWN")

    def test_m01_parallel_ray_abstains(self):
        result=ref.m01_camera_ray_water_depth_reference(camera_origin_m=[0,0,1],
            ray_direction=[1,0,0],road_plane_abc=[0,0,0],water_plane_abc=[0,0,.1])
        self.assertEqual(result["status"],"UNKNOWN")

    def test_m01_horizontal_planes_depth(self):
        result=ref.m01_camera_ray_water_depth_reference(camera_origin_m=[0,0,2],
            ray_direction=[0,0,-1],road_plane_abc=[0,0,0],water_plane_abc=[0,0,.2])
        self.assertEqual(result["status"],"KNOWN")
        self.assertAlmostEqual(result["water_depth_m"],.2)

    def test_m02_straight_line_is_zero_lean(self):
        result=ref.m02_two_wheel_dynamics_reference(speed_mps=10,path_curvature_per_m=0,friction_coefficient=.5)
        self.assertAlmostEqual(result["predicted_lean_deg"],0)
        self.assertTrue(result["stable"])

    def test_m02_sensor_fault_abstains(self):
        result=ref.m02_two_wheel_dynamics_reference(speed_mps=10,path_curvature_per_m=.1,
            friction_coefficient=.8,sensor_healthy=False)
        self.assertEqual(result["status"],"UNKNOWN")
        self.assertIsNone(result["stable"])

    def test_m01_uncertainty_band_abstains_near_depth_threshold(self):
        record = {"inputs": {"rider_view_water_depth_estimate_mm": 110.0,
            "water_current_estimate_mps": 0.1, "surface_visibility_estimate": 0.8,
            "camera_quality": 0.9, "water_surface_reference_known": True,
            "depth_measurement_noise_sigma_mm": 15.0},
            "ground_truth": {"status": "KNOWN", "value": {"hazard_state": "hazard"}}}
        result = ref.audit_synthetic_record("M01", record)
        self.assertFalse(result["evaluable"])
        self.assertEqual(result["reference_status"], "UNKNOWN")

    def test_m01_definite_hazard_survives_measurement_uncertainty(self):
        record = {"inputs": {"rider_view_water_depth_estimate_mm": 300.0,
            "water_current_estimate_mps": 0.1, "surface_visibility_estimate": 0.8,
            "camera_quality": 0.9, "water_surface_reference_known": True,
            "depth_measurement_noise_sigma_mm": 15.0},
            "ground_truth": {"status": "KNOWN", "value": {"hazard_state": "hazard"}}}
        result = ref.audit_synthetic_record("M01", record)
        self.assertTrue(result["evaluable"])
        self.assertTrue(result["agreement"])

    def test_v01_uncertainty_band_abstains_near_ttc_threshold(self):
        record = {"inputs": {"ego_speed_measurement_mps": 10.0,
            "hazard_distance_measurement_m": 30.0, "water_depth_measurement_mm": 0.0,
            "road_friction_estimate": 0.6, "usable_modality_count": 3},
            "ground_truth": {"status": "KNOWN", "value": {"hazard_state": "hazard"}}}
        result = ref.audit_synthetic_record("V01", record)
        self.assertFalse(result["evaluable"])
        self.assertEqual(result["reference_status"], "UNKNOWN")

    def test_v01_definite_water_hazard_survives_measurement_uncertainty(self):
        record = {"inputs": {"ego_speed_measurement_mps": 10.0,
            "hazard_distance_measurement_m": 50.0, "water_depth_measurement_mm": 400.0,
            "road_friction_estimate": 0.6, "usable_modality_count": 3},
            "ground_truth": {"status": "KNOWN", "value": {"hazard_state": "hazard"}}}
        result = ref.audit_synthetic_record("V01", record)
        self.assertTrue(result["evaluable"])
        self.assertTrue(result["agreement"])


if __name__ == "__main__":
    unittest.main()
