import math
import unittest
from rigid_body_contact import BoxConfig, BoxState, PlanarBoxSimulator, handling_input

class PlanarBoxTests(unittest.TestCase):
    def test_free_fall_acceleration(self):
        sim = PlanarBoxSimulator(state=BoxState(z_m=2.0))
        result = sim.step(0.001)
        self.assertAlmostEqual(result.az_mps2, -9.80665, places=4)
        self.assertFalse(result.contact)

    def test_floor_contact_prevents_penetration(self):
        sim = PlanarBoxSimulator(state=BoxState(z_m=0.241, vz_mps=-1.0))
        result = sim.step(0.01)
        self.assertTrue(result.contact)
        self.assertGreaterEqual(sim.state.z_m + 1e-12, sim.support_radius())
        self.assertGreater(result.normal_impulse_ns, 0.0)

    def test_restitution_reverses_downward_velocity(self):
        sim = PlanarBoxSimulator(BoxConfig(restitution=0.2),
                                 BoxState(z_m=0.241, vz_mps=-1.0))
        sim.step(0.01)
        self.assertGreaterEqual(sim.state.vz_mps, 0.0)

    def test_friction_impulse_is_coulomb_bounded(self):
        sim = PlanarBoxSimulator(BoxConfig(friction_coefficient=0.4),
                                 BoxState(z_m=0.241, vx_mps=2.0, vz_mps=-1.0))
        result = sim.step(0.01)
        self.assertLessEqual(abs(result.tangential_impulse_ns),
                             0.4 * result.normal_impulse_ns + 1e-12)

    def test_invalid_dt_rejected(self):
        sim = PlanarBoxSimulator()
        with self.assertRaises(ValueError):
            sim.step(0.0)

    def test_handling_input(self):
        self.assertEqual(handling_input("IDLE", 0.0), (0.0, 0.0, 0.0))
        with self.assertRaises(ValueError):
            handling_input("NOT_AN_EVENT", 0.0)

if __name__ == "__main__":
    unittest.main()
