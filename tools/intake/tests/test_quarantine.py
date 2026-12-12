import hashlib, json, tempfile, unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from quarantine_binary import quarantine

class QuarantineTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.base=Path(self.tmp.name)
        self.source=self.base/"sample.jpg"; self.source.write_bytes(b"synthetic-test-image-bytes")
        self.root=self.base/"q"
    def tearDown(self): self.tmp.cleanup()
    def test_quarantine_hash_and_metadata(self):
        r=quarantine(self.source,self.root,"ASSET-001","permission-record-001",1024)
        self.assertEqual(r["sha256"],hashlib.sha256(self.source.read_bytes()).hexdigest())
        self.assertFalse(r["training_authorized"])
        self.assertEqual(json.loads((self.root/"ASSET-001"/"quarantine-record.json").read_text())["status"],"QUARANTINE_ONLY")
    def test_no_overwrite(self):
        quarantine(self.source,self.root,"ASSET-001","permission-record-001",1024)
        with self.assertRaises(FileExistsError):
            quarantine(self.source,self.root,"ASSET-001","permission-record-001",1024)
    def test_rejects_unknown_extension(self):
        f=self.base/"payload.exe"; f.write_bytes(b"x")
        with self.assertRaises(ValueError): quarantine(f,self.root,"ASSET-002","evidence",1024)
    def test_rejects_missing_evidence(self):
        with self.assertRaises(ValueError): quarantine(self.source,self.root,"ASSET-003","",1024)
    def test_rejects_oversize(self):
        with self.assertRaises(ValueError): quarantine(self.source,self.root,"ASSET-004","evidence",2)
    def test_rejects_symlink(self):
        link=self.base/"linked.jpg"
        try: link.symlink_to(self.source)
        except (OSError,NotImplementedError): self.skipTest("symlinks unavailable")
        with self.assertRaises(ValueError): quarantine(link,self.root,"ASSET-005","evidence",1024)

if __name__=="__main__": unittest.main()
