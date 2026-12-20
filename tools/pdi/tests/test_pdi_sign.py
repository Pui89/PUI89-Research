import json
import shutil
import tempfile
import unittest
from pathlib import Path

from tools.pdi.pdi_sign import (
    generate_keypair, sign_payload, verify_payload,
)


@unittest.skipUnless(shutil.which("openssl"), "OpenSSL is required")
class Ed25519SignatureTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.private = self.root / "private.pem"
        self.public = self.root / "public.pem"
        self.signature = self.root / "manifest.sig.json"
        self.payload = self.root / "manifest.json"
        self.payload.write_text(
            json.dumps({"product_instance_id": "00000000-0000-4000-8000-000000000001",
                        "status": "design-record"}),
            encoding="utf-8",
        )
        generate_keypair(self.private, self.public)

    def tearDown(self):
        self.temp.cleanup()

    def test_sign_and_verify(self):
        signed = sign_payload(self.payload, self.private, self.signature)
        result = verify_payload(self.payload, self.public, self.signature)
        self.assertTrue(result["valid"])
        self.assertEqual(result["payload_sha256"], signed["payload_sha256"])
        self.assertEqual(result["algorithm"], "Ed25519")

    def test_payload_tampering_is_rejected(self):
        sign_payload(self.payload, self.private, self.signature)
        self.payload.write_text('{"status":"production"}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "payload SHA-256 mismatch"):
            verify_payload(self.payload, self.public, self.signature)

    def test_wrong_public_key_is_rejected(self):
        sign_payload(self.payload, self.private, self.signature)
        other_private = self.root / "other-private.pem"
        other_public = self.root / "other-public.pem"
        generate_keypair(other_private, other_public)
        with self.assertRaisesRegex(ValueError, "fingerprint mismatch"):
            verify_payload(self.payload, other_public, self.signature)

    def test_signature_tampering_is_rejected(self):
        sign_payload(self.payload, self.private, self.signature)
        envelope = json.loads(self.signature.read_text(encoding="utf-8"))
        envelope["signature_base64"] = "AA=="
        self.signature.write_text(json.dumps(envelope), encoding="utf-8")
        with self.assertRaises(RuntimeError):
            verify_payload(self.payload, self.public, self.signature)

    def test_key_paths_must_be_distinct(self):
        with self.assertRaisesRegex(ValueError, "paths must be different"):
            generate_keypair(self.root / "same.pem", self.root / "same.pem")

    def test_wrong_signature_length_is_rejected(self):
        sign_payload(self.payload, self.private, self.signature)
        envelope = json.loads(self.signature.read_text(encoding="utf-8"))
        envelope["signature_base64"] = "AA=="
        self.signature.write_text(json.dumps(envelope), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "exactly 64 bytes"):
            verify_payload(self.payload, self.public, self.signature)

    def test_key_generation_refuses_overwrite(self):
        with self.assertRaises(FileExistsError):
            generate_keypair(self.private, self.public)


if __name__ == "__main__":
    unittest.main()
