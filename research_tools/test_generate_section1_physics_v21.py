import csv
import json
import tempfile
import unittest
from pathlib import Path

try:
    from .generate_section1_physics_v21 import TOPICS, run, _trajectory, _label
except ImportError:
    from generate_section1_physics_v21 import TOPICS, run, _trajectory, _label

class PhysicsV21Tests(unittest.TestCase):
    def test_all_topics_create_aligned_modalities(self):
        with tempfile.TemporaryDirectory() as tmp:
            result=run(tmp,scenarios=2,frames=4,fps=2,seed=89)
            self.assertEqual(set(result["topics"]),set(TOPICS))
            for topic in TOPICS:
                root=Path(tmp)/topic.lower()
                frames=list((root/"frames").glob("*/*.ppm"))
                masks=list((root/"segmentation").glob("*/*.pgm"))
                depths=list((root/"depth").glob("*/*.pgm"))
                signals=list((root/"signals").glob("*.csv"))
                self.assertEqual((len(frames),len(masks),len(depths),len(signals)),(8,8,8,2))
                image=frames[0].read_bytes()
                self.assertTrue(image.startswith(b"P6\n192 128\n255\n"))
                self.assertTrue(masks[0].read_bytes().startswith(b"P5\n192 128\n255\n"))
                self.assertEqual(len(masks[0].read_bytes()),len(b"P5\n192 128\n255\n")+192*128)
                with signals[0].open() as f:
                    rows=list(csv.DictReader(f))
                self.assertEqual(len(rows),4)
                self.assertIn("ground_truth",rows[0])
                index=[json.loads(x) for x in (root/"model_index.jsonl").read_text().splitlines()]
                audit=[json.loads(x) for x in (root/"latent_audit.jsonl").read_text().splitlines()]
                self.assertEqual(len(index),2)
                self.assertEqual(len(audit),2)
                self.assertNotIn("latent_state",index[0])
                self.assertIn("latent_state",audit[0])

    def test_reproducible_rendered_hash(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            ra=run(a,scenarios=1,frames=3,fps=3,seed=7)
            rb=run(b,scenarios=1,frames=3,fps=3,seed=7)
            for topic in TOPICS:
                self.assertEqual(ra["topics"][topic]["sha256_rendered_modalities"],
                                 rb["topics"][topic]["sha256_rendered_modalities"])

    def test_h02_leak_is_independent_of_obstacle(self):
        state={"leak_present":True,"obstacle":False,"sensor_fault":False}
        signal=_trajectory("H02",state,0.0,__import__("random").Random(89))
        self.assertEqual(signal["leak_proxy"],1.0)
        self.assertEqual(_label("H02",state,signal),"water_leak_event")
        state={"leak_present":False,"obstacle":True,"sensor_fault":False}
        signal=_trajectory("H02",state,0.0,__import__("random").Random(89))
        self.assertEqual(signal["leak_proxy"],0.0)
        self.assertEqual(_label("H02",state,signal),"normal")

    def test_segmentation_ids_and_depth_range(self):
        with tempfile.TemporaryDirectory() as tmp:
            run(tmp,scenarios=1,frames=1,fps=1,seed=89)
            for topic in TOPICS:
                mask=next((Path(tmp)/topic.lower()/"segmentation").glob("*/*.pgm")).read_bytes()
                depth=next((Path(tmp)/topic.lower()/"depth").glob("*/*.pgm")).read_bytes()
                header=b"P5\n192 128\n255\n"
                self.assertTrue(set(mask[len(header):]).issubset({0,1,2}))
                self.assertTrue(all(1 <= value <= 255 for value in depth[len(header):]))


    def test_h02_leak_visual_and_mask_are_coherent(self):
        with tempfile.TemporaryDirectory() as tmp:
            run(tmp,scenarios=20,frames=1,fps=1,seed=89)
            root=Path(tmp)/"h02"
            audits=[json.loads(line) for line in (root/"latent_audit.jsonl").read_text().splitlines()]
            leaking=next((row for row in audits if row["latent_state"]["leak_present"]),None)
            self.assertIsNotNone(leaking, "test seed range must include a leak scenario")
            sid=leaking["scenario_id"]
            rgb=(root/"frames"/sid/"frame_00000.ppm").read_bytes()
            mask=(root/"segmentation"/sid/"frame_00000.pgm").read_bytes()
            rgb_header=b"P6\n192 128\n255\n"
            mask_header=b"P5\n192 128\n255\n"
            x,y=60,100
            mi=len(mask_header)+y*192+x
            ri=len(rgb_header)+(y*192+x)*3
            self.assertEqual(mask[mi],2)
            self.assertEqual(tuple(rgb[ri:ri+3]),(190,70,55))

    def test_invalid_counts_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                run(tmp,scenarios=0)

if __name__=="__main__":
    unittest.main()
