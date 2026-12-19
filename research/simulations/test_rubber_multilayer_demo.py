import unittest
from rubber_multilayer_demo import Layer, Scenario, simulate, default_scenarios, summarize


class MultilayerDemoTests(unittest.TestCase):
    def test_default_scenarios_have_expected_layer_counts(self):
        cases = default_scenarios()
        self.assertEqual([len(x[1].layers) if x[1] else 0 for x in cases], [0, 1, 3])

    def test_zero_excitation_is_zero_response(self):
        scenario = default_scenarios()[2][1]
        rows = simulate(scenario, amplitude=0.0, duration=0.2, sample_rate=100.0)
        self.assertTrue(all(abs(r["payload_absolute_acceleration_m_s2"]) < 1e-12 for r in rows))

    def test_density_changes_layer_mass_and_response_is_finite(self):
        low = default_scenarios(0.75)[2][1]
        high = default_scenarios(1.25)[2][1]
        self.assertLess(low.layers[0].density_kg_m3, high.layers[0].density_kg_m3)
        rows = simulate(high, duration=0.5, sample_rate=200.0)
        self.assertTrue(all(abs(r["payload_absolute_acceleration_m_s2"]) < 1e6 for r in rows))

    def test_invalid_parameters_rejected(self):
        bad = Scenario("bad", (Layer("bad", 0, 0.01, 1e6, 0.1),))
        with self.assertRaises(ValueError):
            simulate(bad)

    def test_summary_marks_synthetic(self):
        scenario = default_scenarios()[1][1]
        rows = simulate(scenario, duration=0.5, sample_rate=200.0)
        result = summarize("single", rows, scenario)
        self.assertEqual(result["evidence_type"], "SYNTHETIC_ONLY")
        self.assertGreaterEqual(result["rms_transmissibility"], 0.0)


if __name__ == "__main__":
    unittest.main()
