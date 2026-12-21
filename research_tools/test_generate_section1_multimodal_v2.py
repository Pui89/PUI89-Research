import csv
import json
import tempfile
import unittest
from pathlib import Path

try:
    from .generate_section1_multimodal_v2 import TOPICS, run
except ImportError:
    from generate_section1_multimodal_v2 import TOPICS, run

class MultimodalV2Tests(unittest.TestCase):
    def test_all_topics_emit_image_video_signals_and_ground_truth(self):
        with tempfile.TemporaryDirectory() as tmp:
            result=run(tmp,scenarios=2,frames=3,samples_per_frame=2,seed=89)
            self.assertEqual(set(result["topics"]),set(TOPICS))
            for topic in TOPICS:
                root=Path(tmp)/topic.lower()
                self.assertEqual(len(list((root/"images").glob("*.ppm"))),2)
                self.assertEqual(len(list((root/"video_frames").glob("*/*.ppm"))),6)
                self.assertEqual(len(list((root/"signals").glob("*.csv"))),2)
                rows=[json.loads(x) for x in (root/"model_index.jsonl").read_text().splitlines()]
                latent=[json.loads(x) for x in (root/"latent_audit.jsonl").read_text().splitlines()]
                self.assertEqual(len(rows),2)
                self.assertEqual(len(latent),2)
                self.assertTrue(all("latent_state" not in x for x in rows))
                self.assertTrue(all(x["ground_truth"] for x in rows))
                image=next((root/"images").glob("*.ppm")).read_bytes()
                self.assertTrue(image.startswith(b"P6\\n192 128\\n255\\n"))
                with (root/"signals"/(rows[0]["scenario_id"]+".csv")).open() as f:
                    self.assertEqual(len(list(csv.reader(f))),7)

    def test_deterministic_outputs(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            run(a,scenarios=1,frames=2,samples_per_frame=2,seed=17)
            run(b,scenarios=1,frames=2,samples_per_frame=2,seed=17)
            for topic in TOPICS:
                fa=next((Path(a)/topic.lower()/"images").glob("*.ppm")).read_bytes()
                fb=next((Path(b)/topic.lower()/"images").glob("*.ppm")).read_bytes()
                self.assertEqual(fa,fb)

if __name__=="__main__":
    unittest.main()
