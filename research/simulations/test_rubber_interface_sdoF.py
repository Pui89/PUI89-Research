"""Unit tests for the synthetic rubber-interface demonstrator."""
import unittest

from rubber_interface_sdoF import Interface, simulate, summarize


class RubberInterfaceSimulationTests(unittest.TestCase):
    def setUp(self):
        self.reference = Interface("reference", 0.5, 100000.0, 30.0)

    def test_output_has_expected_number_of_samples(self):
        rows = simulate(self.reference, duration_s=1.0, sample_rate_hz=100.0)
        self.assertEqual(len(rows), 101)

    def test_initial_conditions_are_zero(self):
        rows = simulate(self.reference, duration_s=0.1, sample_rate_hz=100.0)
        self.assertAlmostEqual(rows[0]["relative_displacement_m"], 0.0)
        self.assertAlmostEqual(rows[0]["relative_velocity_m_s"], 0.0)

    def test_zero_excitation_produces_zero_response(self):
        rows = simulate(self.reference, amplitude_m_s2=0.0, duration_s=1.0)
        self.assertTrue(all(abs(row["relative_displacement_m"]) < 1e-12 for row in rows))
        self.assertTrue(all(abs(row["payload_absolute_acceleration_m_s2"]) < 1e-12 for row in rows))

    def test_invalid_physical_parameters_are_rejected(self):
        with self.assertRaises(ValueError):
            simulate(Interface("invalid", 0.0, 100.0, 1.0))
        with self.assertRaises(ValueError):
            simulate(Interface("invalid", 1.0, 100.0, -1.0))

    def test_summary_is_explicitly_synthetic(self):
        rows = simulate(self.reference, duration_s=1.0)
        result = summarize(rows, self.reference)
        self.assertEqual(result["evidence_type"], "SYNTHETIC_ONLY")
        self.assertGreaterEqual(result["rms_transmissibility_ratio"], 0.0)


if __name__ == "__main__":
    unittest.main()
