import tempfile
import unittest
from pathlib import Path
from PIL import Image
from counterfactual_metamorphic import make_counterfactual_pair, metamorphic_check

class CounterfactualTests(unittest.TestCase):
    def test_object_region_preserved_and_provenance_recorded(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            image = Image.new("RGB", (12, 8), (100, 120, 80))
            mask = Image.new("L", (12, 8), 0)
            for x in range(3, 9):
                for y in range(2, 6):
                    mask.putpixel((x, y), 255)
            image.save(root / "image.png"); mask.save(root / "mask.png")
            report = make_counterfactual_pair(root / "image.png", root / "mask.png", root / "out")
            self.assertEqual(report["counterfactual_pair_status"], "PASS")
            self.assertFalse(report["pseudo_label_generated"])
            with Image.open(root / "out/canonical.png") as a, Image.open(root / "out/counterfactual.png") as b:
                for y in range(2, 6):
                    for x in range(3, 9):
                        self.assertEqual(a.getpixel((x, y)), b.getpixel((x, y)))
    def test_clipping_holds(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            Image.new("RGB", (4, 4), (250, 250, 250)).save(root / "image.png")
            Image.new("L", (4, 4), 255).save(root / "mask.png")
            result = make_counterfactual_pair(root / "image.png", root / "mask.png", root / "out",
                                              gains=(1.5, 1.5, 1.5), offsets=(20, 20, 20))
            self.assertEqual(result["counterfactual_pair_status"], "HOLD")
    def test_unknown_remains_unknown(self):
        self.assertEqual(metamorphic_check({"appearance_stage":"UNKNOWN"},
                                           {"appearance_stage":"UNKNOWN"})["status"], "PASS")
    def test_stage_change_fails(self):
        self.assertEqual(metamorphic_check({"appearance_stage":"YELLOW"},
                                           {"appearance_stage":"BROWN"})["status"], "FAIL")

if __name__ == "__main__":
    unittest.main()
