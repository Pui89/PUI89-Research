import unittest
from rubber_multilayer_demo import Layer, Scenario, simulate, default_scenarios, summarize

class Tests(unittest.TestCase):
    def test_layer_counts(self):
        self.assertEqual([len(x[1].layers) if x[1] else 0 for x in default_scenarios()],[0,1,3])
    def test_zero_input(self):
        rows=simulate(default_scenarios()[2][1],amplitude=0,duration=.2,sample_rate=5000)
        self.assertTrue(all(abs(r["payload_absolute_acceleration_m_s2"])<1e-12 for r in rows))
    def test_density_finite(self):
        low=default_scenarios(.75)[2][1]; high=default_scenarios(1.25)[2][1]
        self.assertLess(low.layers[0].density_kg_m3,high.layers[0].density_kg_m3)
        self.assertTrue(all(abs(r["payload_absolute_acceleration_m_s2"])<1e6 for r in simulate(high,duration=.5,sample_rate=5000)))
    def test_invalid(self):
        with self.assertRaises(ValueError):
            simulate(Scenario("bad",(Layer("bad",0,.01,1e6,.1),)))
    def test_synthetic_summary(self):
        s=default_scenarios()[1][1]; result=summarize("single",simulate(s,duration=.5,sample_rate=5000),s)
        self.assertEqual(result["evidence_type"],"SYNTHETIC_ONLY")
        self.assertGreaterEqual(result["rms_transmissibility"],0)

if __name__=="__main__": unittest.main()
