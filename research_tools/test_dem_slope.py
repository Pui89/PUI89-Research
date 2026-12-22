import tempfile, unittest
from pathlib import Path
from research_tools.dem_slope import GridError, horn_slope_degrees, slope_class, analyze_dem

class TestDemSlope(unittest.TestCase):
    def test_flat(self):
        self.assertAlmostEqual(horn_slope_degrees([[2]*3 for _ in range(3)],10)[1][1],0)
    def test_gradient(self):
        z=[[float(c) for c in range(3)] for _ in range(3)]
        self.assertAlmostEqual(horn_slope_degrees(z,10)[1][1],5.710593,places=5)
    def test_nodata(self):
        z=[[1.]*3 for _ in range(3)]; z[0][0]=-9999
        self.assertIsNone(horn_slope_degrees(z,1)[1][1])
    def test_classes(self):
        self.assertEqual([slope_class(x) for x in (None,2,10,20,35)],["UNKNOWN","LOW","MODERATE","STEEP","VERY_STEEP"])
    def test_ascii_and_crs_gate(self):
        raw="ncols 3\nnrows 3\nxllcorner 500000\nyllcorner 1500000\ncellsize 10\nNODATA_value -9999\n1 2 3\n1 2 3\n1 2 3\n"
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"dem.asc"; p.write_text(raw)
            with self.assertRaises(GridError): analyze_dem(p)
            out=analyze_dem(p,projected_metric_crs_confirmed=True)
            self.assertEqual(out["valid_cells"],1)
            self.assertAlmostEqual(out["mean_slope_degrees"],5.710593,places=5)
    def test_bad_shape(self):
        with self.assertRaises(GridError): horn_slope_degrees([[1,2],[3,4]],1)

if __name__=="__main__": unittest.main()
