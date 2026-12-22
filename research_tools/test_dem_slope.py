import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from research_tools.dem_slope import (
    GridError, horn_slope_degrees, slope_class, analyze_dem, read_ascii_grid
)


class TestDemSlope(unittest.TestCase):
    def test_flat(self):
        self.assertAlmostEqual(horn_slope_degrees([[2] * 3 for _ in range(3)], 10)[1][1], 0)

    def test_gradient(self):
        z = [[float(c) for c in range(3)] for _ in range(3)]
        self.assertAlmostEqual(horn_slope_degrees(z, 10)[1][1], 5.710593, places=5)

    def test_nodata(self):
        z = [[1.] * 3 for _ in range(3)]
        z[0][0] = -9999
        self.assertIsNone(horn_slope_degrees(z, 1)[1][1])

    def test_classes(self):
        self.assertEqual(
            [slope_class(x) for x in (None, 2, 10, 20, 35)],
            ["UNKNOWN", "LOW", "MODERATE", "STEEP", "VERY_STEEP"]
        )

    def test_ascii_and_crs_gate(self):
        raw = ("ncols 3\\nnrows 3\\nxllcorner 500000\\nyllcorner 1500000\\n"
               "cellsize 10\\nNODATA_value -9999\\n1 2 3\\n1 2 3\\n1 2 3\\n")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "dem.asc"
            p.write_text(raw)
            with self.assertRaises(GridError):
                analyze_dem(p)
            out = analyze_dem(p, projected_metric_crs_confirmed=True)
            self.assertEqual(out["valid_cells"], 1)
            self.assertEqual(out["status"], "SCREENING_ONLY")
            self.assertAlmostEqual(out["mean_slope_degrees"], 5.710593, places=5)

    def test_bad_shape(self):
        with self.assertRaises(GridError):
            horn_slope_degrees([[1, 2], [3, 4]], 1)

    def test_rejects_nonfinite_cellsize(self):
        with self.assertRaises(GridError):
            horn_slope_degrees([[1] * 3 for _ in range(3)], float("nan"))

    def test_rejects_non_numeric_grid(self):
        raw = "ncols 3\\nnrows 3\\nxllcorner 0\\nyllcorner 0\\ncellsize 1\\n1 2 x\\n1 2 3\\n1 2 3\\n"
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "bad.asc"
            p.write_text(raw)
            with self.assertRaises(GridError):
                read_ascii_grid(p)

    def test_cli_requires_crs_confirmation(self):
        raw = "ncols 3\\nnrows 3\\nxllcorner 0\\nyllcorner 0\\ncellsize 1\\n1 1 1\\n1 1 1\\n1 1 1\\n"
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "dem.asc"
            p.write_text(raw)
            run = subprocess.run(
                [sys.executable, "-m", "research_tools.dem_slope", str(p)],
                capture_output=True, text=True
            )
            self.assertNotEqual(run.returncode, 0)
            self.assertIn("verify projected CRS", run.stderr)

    def test_cli_json_output(self):
        raw = "ncols 3\\nnrows 3\\nxllcorner 0\\nyllcorner 0\\ncellsize 1\\n1 1 1\\n1 1 1\\n1 1 1\\n"
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "dem.asc"
            out = Path(d) / "result.json"
            p.write_text(raw)
            run = subprocess.run(
                [sys.executable, "-m", "research_tools.dem_slope", str(p),
                 "--confirm-projected-metre-crs", "--output", str(out)],
                capture_output=True, text=True
            )
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertEqual(json.loads(out.read_text())["status"], "SCREENING_ONLY")


if __name__ == "__main__":
    unittest.main()
