# PUI89 Product Digital Identity (PDI-03) v0.1
## Public-Key Digital Signatures with Ed25519

**Status:** IMPLEMENTED (offline prototype) · OpenSSL primitive smoke test PASS · Python unit suite NOT YET RUN · NOT YET VERIFIED on target devices or production infrastructure.

### Purpose
PDI-03 adds detached public-key signatures for PDI JSON manifests. A verifier can authenticate a manifest using a trusted public key without possessing the signing private key. This is distinct from PDI-02's HMAC-SHA256 shared-secret authentication.

### Design
- Algorithm: Ed25519, invoked through the local OpenSSL command-line interface.
- Runtime: Python standard library plus OpenSSL 1.1.1+ with Ed25519 support.
- Input: UTF-8 JSON object. The signed message is canonical JSON (sorted keys, compact separators, UTF-8).
- Detached envelope: version, algorithm, SHA-256 of canonical payload, SHA-256 fingerprint of the public key's DER encoding, and Base64 signature.
- Private key: generated locally; never commit, upload, paste into chat, or place in a shared repository.
- Public key: distribute separately and authenticate its ownership/fingerprint through an independently trusted process before relying on it.

### Offline use
Generate a key pair on a trusted machine:
```sh
python tools/pdi/pdi_sign.py keygen --private-key ./private.pem --public-key ./public.pem
```

Sign a manifest:
```sh
python tools/pdi/pdi_sign.py sign --payload ./manifest.json --private-key ./private.pem --signature ./manifest.sig.json
```

Verify it:
```sh
python tools/pdi/pdi_sign.py verify --payload ./manifest.json --public-key ./public.pem --signature ./manifest.sig.json
```

Keep the private key in a protected offline location with backups and restricted access. The script attempts owner-only file permissions on POSIX systems, but this is not a substitute for OS-level key custody. Do not use example or test keys for real product records.

### Security properties and limitations
- Ed25519 provides public-key signature verification: a verifier needs only the public key, not the private signing key.
- The public-key fingerprint binds the envelope to the supplied key file; it does **not** establish who owns that key. Trust onboarding and key rotation/revocation remain operational requirements.
- Anyone who obtains the private key can sign records as that key. Protecting, backing up, revoking, and attributing keys are outside this prototype.
- The signature proves that the signed canonical payload has not changed since signing and that it verifies under the selected public key. It does not prove that payload claims are true, that a physical product exists, or that the signer is legally authorized.
- No trusted timestamp, certificate authority, hardware security module, secure element, remote attestation, immutable storage, anti-rollback service, or external witness is implemented.
- PDI-02 HMAC logs and PDI-03 Ed25519 manifest signatures solve different problems; neither alone provides complete lifecycle governance.
- OpenSSL is an external runtime dependency. The script does not download, install, or contact a network service.

### Acceptance and evidence gates
- [x] Ed25519 key generation and detached signing/verification implemented.
- [x] Canonical JSON and payload/public-key SHA-256 binding implemented.
- [x] Refuse to overwrite existing key and signature files.
- [ ] Run all 7 Python unit tests and record exact result. The OpenSSL primitive smoke test passed locally (OpenSSL 3.5.5): valid signature accepted; modified payload rejected.
- [ ] Review key custody, recovery, rotation, revocation, and public-key trust onboarding.
- [ ] Verify on supported Windows/Linux target devices and OpenSSL versions.
- [ ] Security review before any production use.

**Scope:** Internal PUI89 engineering prototype only. Not a product certificate, legal digital identity, regulatory approval, manufacturing registration, or production security validation.
