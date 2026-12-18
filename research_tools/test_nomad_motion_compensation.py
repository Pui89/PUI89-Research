import unittest

from nomad_motion_compensation import (
    attribute_environment,
    generate_synthetic_sequence,
    run_benchmark,
)


class MotionCompensationTests(unittest.TestCase):
    def test_generator_is_reproducible(self):
        a = generate_synthetic_sequence(seed=123)
        b = generate_synthetic_sequence(seed=123)
        self.assertEqual(a.ambient_temp_c, b.ambient_temp_c)
        self.assertEqual(a.sensor_temp_c, b.sensor_temp_c)

    def test_compensation_reduces_synthetic_ambient_mae(self):
        result = run_benchmark(seed=89)
        self.assertLess(
            result["compensated_ambient_mae_c"],
            result["raw_sensor_ambient_mae_c"],
        )

    def test_missing_measurements_are_unknown(self):
        seq = generate_synthetic_sequence(sensor_dropout=True)
        result = attribute_environment(seq)
        self.assertTrue(all(result.status[i] == "UNKNOWN" for i in range(300, 315)))
        self.assertTrue(all(result.ambient_estimate_c[i] is None for i in range(300, 315)))

    def test_bad_sequence_lengths_raise(self):
        seq = generate_synthetic_sequence(n=50)
        broken = type(seq)(
            seq.time_s, seq.ambient_temp_c, seq.self_heat_c,
            seq.motion_speed_mps[:-1], seq.motor_power_w, seq.sensor_temp_c
        )
        with self.assertRaises(ValueError):
            attribute_environment(broken)


if __name__ == "__main__":
    unittest.main()
