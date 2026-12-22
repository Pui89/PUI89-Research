import hashlib, json, tempfile, unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from quarantine_binary import quarantine

class QuarantineTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.base=Path(self.tmp.name)
        self.source=self.base/"sample.jpg"
        self.source.write_bytes(b"synthetic-test-image-bytes")
        self.root=self.base/"q"
    def tearDown(self):
        self.tmp.cleanup()
    def run_quarantine(self, **overrides):
        values={"media_origin_country":"Germany","beneficial_owner_country":"Germany","processing_country":"Thailand"}
        values.update(overrides)
        return quarantine(self.source,self.root,"ASSET-001","permission-record-001",1024,**values)
    def test_quarantine_hash_and_metadata(self):
        r=self.run_quarantine()
        self.assertEqual(r["sha256"],hashlib.sha256(self.source.read_bytes()).hexdigest())
        self.assertFalse(r["training_authorized"])
        self.assertFalse(r["archive_extracted"])
        stored=self.root/"ASSET-001"/"ASSET-001.jpg"
        self.assertEqual(stored.stat().st_mode & 0o777,0o400)
        self.assertEqual(json.loads((self.root/"ASSET-001"/"quarantine-record.json").read_text())["status"],"QUARANTINE_ONLY")
    def test_no_overwrite(self):
        self.run_quarantine()
        with self.assertRaises(FileExistsError): self.run_quarantine()
    def test_rejects_unknown_extension(self):
        f=self.base/"payload.exe"; f.write_bytes(b"x")
        with self.assertRaises(ValueError):
            quarantine(f,self.root,"ASSET-002","evidence",1024,"Germany","Germany","Thailand")
    def test_rejects_missing_evidence(self):
        with self.assertRaises(ValueError):
            quarantine(self.source,self.root,"ASSET-003","",1024,"Germany","Germany","Thailand")
    def test_rejects_oversize(self):
        with self.assertRaises(ValueError):
            quarantine(self.source,self.root,"ASSET-004","evidence",2,"Germany","Germany","Thailand")
    def test_rejects_symlink(self):
        link=self.base/"linked.jpg"
        try: link.symlink_to(self.source)
        except (OSError,NotImplementedError): self.skipTest("symlinks unavailable")
        with self.assertRaises(ValueError):
            quarantine(link,self.root,"ASSET-005","evidence",1024,"Germany","Germany","Thailand")
    def test_rejects_china_origin(self):
        with self.assertRaisesRegex(ValueError,"China-linked"):
            self.run_quarantine(media_origin_country="China")
    def test_rejects_china_beneficial_owner(self):
        with self.assertRaisesRegex(ValueError,"China-linked"):
            self.run_quarantine(beneficial_owner_country="China")
    def test_rejects_unknown_origin(self):
        with self.assertRaisesRegex(ValueError,"unknown origin/control"):
            self.run_quarantine(media_origin_country="Unknown")
    def test_rejects_china_processing(self):
        with self.assertRaisesRegex(ValueError,"China-linked"):
            self.run_quarantine(processing_country="Beijing, China")
    def test_outside_china_statement_not_blocked(self):
        self.assertFalse(__import__("quarantine_binary").blocked_country("Processing is outside China"))

if __name__=="__main__": unittest.main()
