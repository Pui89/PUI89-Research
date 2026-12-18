import tempfile
import unittest
from pathlib import Path
import generate_synthetic as gen

class GeneratorTests(unittest.TestCase):
    def test_deterministic_replay(self):
        self.assertEqual(gen.generate_dataset(16,1234),gen.generate_dataset(16,1234))

    def test_configuration_disjoint_splits(self):
        episodes={r["episode_id"]:r for r in gen.generate_dataset(64,1234)}
        for r in episodes.values():
            p=float(r["payload_mass_kg"]); o=int(r["orientation_deg"])
            if r["split"]=="train":
                self.assertIn(p,(4.0,8.0)); self.assertIn(o,(0,90))
            elif r["split"]=="validation":
                self.assertIn(p,(4.0,8.0)); self.assertIn(o,(180,270))
            else:
                self.assertIn(p,(12.0,16.0))

    def test_ground_truth_is_independent_of_sensor_noise_seed(self):
        a=gen.generate_episode(7,555); b=gen.generate_episode(7,556)
        self.assertEqual([r["event_gt"] for r in a],[r["event_gt"] for r in b])
        self.assertEqual([r["timestamp_s"] for r in a],[r["timestamp_s"] for r in b])

    def test_unknown_and_missingness_are_explicit(self):
        rows=gen.generate_episode(4,123)
        self.assertTrue(any(r["impact_direction_gt"]=="UNKNOWN" for r in rows))
        candidates=[gen.generate_episode(i,seed) for seed in (123,456,8901) for i in range(64)]
        self.assertTrue(any(any(r["imu_valid"]==0 for r in ep) for ep in candidates))
        self.assertTrue(any(any(r["contact_valid"]==0 for r in ep) for ep in candidates))

    def test_each_event_has_onset_and_offset_ground_truth(self):
        rows=gen.generate_episode(0,123)
        for event,_,_ in gen.EVENTS:
            event_rows=[r for r in rows if r["event_gt"]==event]
            self.assertTrue(event_rows, event)
            self.assertEqual(sum(r["event_onset_gt"] for r in event_rows),1,event)
            self.assertEqual(sum(r["event_offset_gt"] for r in event_rows),1,event)

    def test_manifest_and_hashes(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/"pilot.csv"; m=gen.write_dataset(out,16,42)
            self.assertEqual(m["rows"],16*int(gen.DURATION_S*gen.RATE_HZ))
            self.assertTrue(m["dataset_sha256"])
            self.assertTrue(out.with_suffix(".csv.manifest.json").exists())

if __name__=="__main__": unittest.main()
