import unittest
from research_tools.site_accessibility_gis import analyse, access_band

class SiteAccessibilityTests(unittest.TestCase):
    def fixture(self, site_lon=100.5, road_lon=100.5001):
        return {"type":"FeatureCollection","features":[
            {"type":"Feature","properties":{"role":"site"},"geometry":{"type":"Point","coordinates":[site_lon,13.7]}},
            {"type":"Feature","properties":{"kind":"road","name":"Road A"},"geometry":{"type":"LineString","coordinates":[[road_lon,13.699],[road_lon,13.701]]}}
        ]}

    def test_near_road_is_reported(self):
        result = analyse(self.fixture())
        self.assertEqual(result["status"], "SCREENING_ONLY")
        self.assertEqual(result["nearest_road"]["road_name"], "Road A")
        self.assertGreater(result["nearest_road"]["distance_m"], 0)
        self.assertLess(result["nearest_road"]["distance_m"], 20)

    def test_far_band(self):
        self.assertEqual(access_band(1500), "FAR")

    def test_requires_exactly_one_site(self):
        data = self.fixture()
        data["features"].append(data["features"][0])
        with self.assertRaises(ValueError):
            analyse(data)

    def test_rejects_no_roads(self):
        data = self.fixture()
        data["features"] = data["features"][:1]
        with self.assertRaises(ValueError):
            analyse(data)

if __name__ == "__main__":
    unittest.main()
