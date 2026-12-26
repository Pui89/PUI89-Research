import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from research_tools.site_accessibility_report import build_site_report


class CombinedReportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.roads = self.root / "roads.geojson"
        self.dem = self.root / "dem.asc"
        self.roads.write_text(json.dumps({
            "type": "FeatureCollection",
            "features": [
                {"type": "Feature", "properties": {"role": "site"},
                 "geometry": {"type": "Point", "coordinates": [100.5, 13.7]}},
                {"type": "Feature", "properties": {"kind": "road", "name": "Road A"},
                 "geometry": {"type": "LineString",
                              "coordinates": [[100.5001, 13.699], [100.5001, 13.701]]}}
            ]
        }))
        self.dem.write_text(
            "ncols 5\nnrows 5\nxllcorner 500000\nyllcorner 1500000\n"
            "cellsize 10\nNODATA_value -9999\n"
            "100 101 102 103 104\n100 101 102 103 104\n"
            "100 101 102 103 104\n100 101 102 103 104\n"
            "100 101 102 103 104\n"
        )

    def tearDown(self):
        self.temp.cleanup()

    def test_requires_crs_confirmation(self):
        with self.assertRaises(ValueError):
            build_site_report(self.roads, self.dem)

    def test_combines_separate_summaries(self):
        report = build_site_report(
            self.roads, self.dem, projected_metric_crs_confirmed=True
        )
        self.assertEqual(report["status"], "SCREENING_ONLY")
        self.assertEqual(report["road_access"]["proximity_band"], "VERY_NEAR")
        self.assertEqual(report["terrain"]["slope_class_cell_counts"]["MODERATE"], 9)
        self.assertEqual(report["integration_limits"]["spatial_overlay"], "NOT_PERFORMED")
        self.assertEqual(report["integration_limits"]["passability"], "NOT_ASSESSED")

    def test_product_profiles(self):
        for product in ("coconut_harvest_ai", "sentinel", "global_suv"):
            report = build_site_report(
                self.roads, self.dem, projected_metric_crs_confirmed=True,
                product=product
            )
            self.assertEqual(report["application_profile"]["id"], product)
            self.assertTrue(report["application_profile"]["additional_evidence"])
            self.assertEqual(report["integration_limits"]["passability"], "NOT_ASSESSED")

    def test_unknown_product_profile_rejected(self):
        with self.assertRaises(ValueError):
            build_site_report(
                self.roads, self.dem, projected_metric_crs_confirmed=True,
                product="invented_product"
            )

    def test_cli_writes_json(self):
        out = self.root / "report.json"
        run = subprocess.run(
            [sys.executable, "-m", "research_tools.site_accessibility_report",
             str(self.roads), str(self.dem), "--confirm-projected-metre-crs",
             "--product", "sentinel", "--output", str(out)],
            capture_output=True, text=True
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        parsed = json.loads(out.read_text())
        self.assertEqual(parsed["status"], "SCREENING_ONLY")
        self.assertEqual(parsed["application_profile"]["id"], "sentinel")


if __name__ == "__main__":
    unittest.main()
