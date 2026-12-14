import tempfile
import unittest
from pathlib import Path
from PIL import Image
from counterfactual_metamorphic import make_counterfactual_pair, metamorphic_check

class CounterfactualTests(unittest.TestCase):
    def test_object_region_is_reversible_and_provenance_recorded(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            image=Image.new("RGB",(12,8),(100,120,80))
            mask=Image.new("L",(12,8),0)
            for x in range(3,9):
                for y in range(2,6): mask.putpixel((x,y),255)
            image.save(root/"image.png"); mask.save(root/"mask.png")
            report=make_counterfactual_pair(root/"image.png",root/"mask.png",root/"out",
                                            mask_provenance="SIMULATOR_GEOMETRY")
            self.assertEqual(report["counterfactual_pair_status"],"PASS")
            self.assertEqual(report["mask_provenance"],"SIMULATOR_GEOMETRY")
            self.assertFalse(report["pseudo_label_generated"])
            with Image.open(root/"out/counterfactual.png") as variant:
                pixel=variant.getpixel((4,3))
                restored=[(pixel[c]-[2.0,-1.0,1.0][c])/[1.04,.97,1.02][c] for c in range(3)]
                for c,expected in enumerate((100,120,80)):
                    self.assertAlmostEqual(restored[c],expected,delta=1.0)
    def test_missing_mask_provenance_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            Image.new("RGB",(4,4),(100,100,100)).save(root/"i.png")
            Image.new("L",(4,4),255).save(root/"m.png")
            with self.assertRaisesRegex(ValueError,"provenance"):
                make_counterfactual_pair(root/"i.png",root/"m.png",root/"out",mask_provenance="UNKNOWN")
    def test_clipping_holds(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            Image.new("RGB",(4,4),(250,250,250)).save(root/"i.png")
            Image.new("L",(4,4),255).save(root/"m.png")
            result=make_counterfactual_pair(root/"i.png",root/"m.png",root/"out",
                mask_provenance="SIMULATOR_GEOMETRY",gains=(1.5,1.5,1.5),offsets=(20,20,20))
            self.assertEqual(result["counterfactual_pair_status"],"HOLD")
    def test_unknown_remains_unknown(self):
        self.assertEqual(metamorphic_check({"appearance_stage":"UNKNOWN"},{"appearance_stage":"UNKNOWN"})["status"],"PASS")
    def test_stage_change_fails(self):
        self.assertEqual(metamorphic_check({"appearance_stage":"YELLOW"},{"appearance_stage":"BROWN"})["status"],"FAIL")

if __name__=="__main__": unittest.main()
