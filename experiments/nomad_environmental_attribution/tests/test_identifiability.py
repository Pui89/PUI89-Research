import importlib.util
import pathlib
import unittest

MODULE = pathlib.Path(__file__).resolve().parents[1] / "src" / "identifiability.py"
SPEC = importlib.util.spec_from_file_location("identifiability", MODULE)
ident = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ident)


class IdentifiabilityTests(unittest.TestCase):
    def test_no_sensor_evidence_abstains(self):
        result = ident.assess("none")
        self.assertEqual(result["sensitivity_rank"], 0)
        self.assertEqual(result["decision"], "UNKNOWN_NON_IDENTIFIABLE")

    def test_case_sensor_resolves_two_sources_in_declared_model(self):
        result = ident.assess("case")
        self.assertEqual(result["sensitivity_rank"], 2)
        self.assertEqual(result["decision"], "IDENTIFIABLE_IN_TOY_MODEL")

    def test_second_sensor_improves_source_separation_conditioning(self):
        one = ident.assess("case")
        two = ident.assess("case+payload")
        self.assertLess(two["normalized_sensitivity_condition_number"],
                        one["normalized_sensitivity_condition_number"])

    def test_deterministic_output(self):
        self.assertEqual(ident.run_cases(), ident.run_cases())


if __name__ == "__main__":
    unittest.main()
