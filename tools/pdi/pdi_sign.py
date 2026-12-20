#!/usr/bin/env python3
"""Offline Ed25519 signing and verification for PUI89 PDI JSON manifests.

Requires Python 3.9+ and OpenSSL 1.1.1+ with Ed25519 support.
Private keys are generated locally and must never be committed.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


ALGORITHM = "Ed25519"
ENVELOPE_VERSION = 1


def canonical_json(value: Any) -> bytes:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def openssl_path() -> str:
    path = shutil.which("openssl")
    if not path:
        raise RuntimeError("OpenSSL executable not found; install OpenSSL 1.1.1+")
    return path


def run_openssl(*args: str) -> bytes:
    result = subprocess.run(
        [openssl_path(), *args],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if result.returncode:
        message = result.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"OpenSSL command failed ({result.returncode}): {message}")
    return result.stdout


def public_key_fingerprint(public_key: Path) -> str:
    der = run_openssl(
        "pkey", "-pubin", "-in", str(public_key), "-outform", "DER"
    )
    return hashlib.sha256(der).hexdigest()


def generate_keypair(private_key: Path, public_key: Path) -> None:
    if private_key.resolve() == public_key.resolve():
        raise ValueError("private-key and public-key paths must be different")
    if private_key.exists() or public_key.exists():
        raise FileExistsError("refusing to overwrite an existing key file")
    private_key.parent.mkdir(parents=True, exist_ok=True)
    public_key.parent.mkdir(parents=True, exist_ok=True)
    run_openssl("genpkey", "-algorithm", "Ed25519", "-out", str(private_key))
    try:
        os.chmod(private_key, 0o600)
    except OSError:
        pass
    run_openssl(
        "pkey", "-in", str(private_key), "-pubout", "-out", str(public_key)
    )


def sign_payload(payload_path: Path, private_key: Path, signature_path: Path) -> dict[str, Any]:
    if signature_path.exists():
        raise FileExistsError("refusing to overwrite an existing signature file")
    payload = json.loads(payload_path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("payload root must be a JSON object")
    message = canonical_json(payload)
    with tempfile.TemporaryDirectory(prefix="pdi-sign-") as tmp:
        message_path = Path(tmp) / "payload.json"
        raw_signature_path = Path(tmp) / "signature.bin"
        message_path.write_bytes(message)
        run_openssl(
            "pkeyutl", "-sign", "-inkey", str(private_key), "-rawin",
            "-in", str(message_path), "-out", str(raw_signature_path)
        )
        raw_signature = raw_signature_path.read_bytes()
    # Derive the public key from the private key without exporting private material.
    public_der = run_openssl(
        "pkey", "-in", str(private_key), "-pubout", "-outform", "DER"
    )
    envelope = {
        "envelope_version": ENVELOPE_VERSION,
        "algorithm": ALGORITHM,
        "payload_sha256": hashlib.sha256(message).hexdigest(),
        "public_key_sha256": hashlib.sha256(public_der).hexdigest(),
        "signature_base64": base64.b64encode(raw_signature).decode("ascii"),
    }
    signature_path.parent.mkdir(parents=True, exist_ok=True)
    signature_path.write_text(
        json.dumps(envelope, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return envelope


def verify_payload(payload_path: Path, public_key: Path, signature_path: Path) -> dict[str, Any]:
    payload = json.loads(payload_path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("payload root must be a JSON object")
    envelope = json.loads(signature_path.read_text(encoding="utf-8"))
    if not isinstance(envelope, dict):
        raise ValueError("signature envelope must be a JSON object")
    if envelope.get("envelope_version") != ENVELOPE_VERSION:
        raise ValueError("unsupported signature envelope version")
    if envelope.get("algorithm") != ALGORITHM:
        raise ValueError("unsupported signature algorithm")
    message = canonical_json(payload)
    payload_hash = hashlib.sha256(message).hexdigest()
    if envelope.get("payload_sha256") != payload_hash:
        raise ValueError("payload SHA-256 mismatch")
    fingerprint = public_key_fingerprint(public_key)
    if envelope.get("public_key_sha256") != fingerprint:
        raise ValueError("public-key fingerprint mismatch")
    try:
        raw_signature = base64.b64decode(
            envelope["signature_base64"], validate=True
        )
    except (KeyError, ValueError, TypeError) as exc:
        raise ValueError("invalid base64 signature") from exc
    if len(raw_signature) != 64:
        raise ValueError("Ed25519 signatures must be exactly 64 bytes")
    with tempfile.TemporaryDirectory(prefix="pdi-verify-") as tmp:
        message_path = Path(tmp) / "payload.json"
        raw_signature_path = Path(tmp) / "signature.bin"
        message_path.write_bytes(message)
        raw_signature_path.write_bytes(raw_signature)
        run_openssl(
            "pkeyutl", "-verify", "-pubin", "-inkey", str(public_key),
            "-rawin", "-in", str(message_path), "-sigfile", str(raw_signature_path)
        )
    return {
        "valid": True,
        "algorithm": ALGORITHM,
        "payload_sha256": payload_hash,
        "public_key_sha256": fingerprint,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    keygen = sub.add_parser("keygen", help="generate a local Ed25519 key pair")
    keygen.add_argument("--private-key", required=True, type=Path)
    keygen.add_argument("--public-key", required=True, type=Path)
    sign = sub.add_parser("sign", help="sign a JSON payload")
    sign.add_argument("--payload", required=True, type=Path)
    sign.add_argument("--private-key", required=True, type=Path)
    sign.add_argument("--signature", required=True, type=Path)
    verify = sub.add_parser("verify", help="verify a detached signature")
    verify.add_argument("--payload", required=True, type=Path)
    verify.add_argument("--public-key", required=True, type=Path)
    verify.add_argument("--signature", required=True, type=Path)
    args = parser.parse_args()
    try:
        if args.command == "keygen":
            generate_keypair(args.private_key, args.public_key)
            print("KEYPAIR GENERATED. Keep the private key offline and out of Git.")
        elif args.command == "sign":
            result = sign_payload(args.payload, args.private_key, args.signature)
            print("SIGNED: " + result["payload_sha256"])
        else:
            result = verify_payload(args.payload, args.public_key, args.signature)
            print("PASS: Ed25519 signature valid; payload " + result["payload_sha256"])
        return 0
    except (OSError, ValueError, RuntimeError, json.JSONDecodeError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
