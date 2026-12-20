# PUI89 Product Digital Identity — PDI-02 v0.1

**Status:** DOCUMENTED + OFFLINE HMAC/HASH-CHAIN TOOL IMPLEMENTED + 6/6 ISOLATED LOCAL TESTS PASSED (2026-12-20). Tests were run in a temporary workspace using source and test content fetched from the repository; no GitHub CI or target-device test is claimed.
**Depends on:** PDI-01 v0.1.
**Cost:** Python standard library only; no network, paid service, database, external package or CI required.

## 1. Purpose
PDI-02 adds tamper-evident lifecycle records to the PDI-01 identity manifest. Each JSON Lines record commits to the preceding record hash and carries an HMAC-SHA256 authentication tag.

## 2. Security model
The tool canonicalizes the record body as UTF-8 JSON with sorted keys and compact separators, calculates SHA-256, then calculates HMAC-SHA256 over the hexadecimal digest using a locally held secret. Each subsequent record links to the prior digest. Verification checks the full chain, hashes and HMAC tags.

**HMAC is a shared-secret message authentication code, not an asymmetric digital signature.** It does not provide public verifiability or non-repudiation. Any holder of the shared key can create valid records.

## 3. Key custody
- Generate and retain the secret outside the repository on a trusted local device.
- Use at least 32 cryptographically random bytes. Example: python -c "import secrets; open('pdi-hmac.key','wb').write(secrets.token_bytes(32))"
- Never commit, upload, paste into chat, or include the key in a manifest, issue, log or test fixture.
- Restrict local file permissions and maintain a protected backup. The tool does not enforce OS permissions.
- On compromise, stop signing, preserve affected logs, document the incident and rotate the key under controlled procedure. Never rewrite historical records silently.

## 4. Usage
Create a UTF-8 JSON object payload, then append:
```bash
python tools/pdi/pdi_audit.py append --log records/lifecycle.jsonl --key /secure/location/pdi-hmac.key --payload event.json
```
Verify:
```bash
python tools/pdi/pdi_audit.py verify --log records/lifecycle.jsonl --key /secure/location/pdi-hmac.key
```
Append verifies the existing log before extending it; it refuses to extend an invalid log.

## 5. Limitations
- Detects edits, middle deletion/insertion and reordering when the authentic log and key are available. Tail truncation needs an independently retained checkpoint.
- Key theft permits forged records; shared-key holders can impersonate one another.
- No trusted timestamps, hardware-backed key custody, access control, remote anchoring, immutable storage, public-key signatures, legal admissibility or regulatory compliance.
- A local attacker able to replace both log and key can defeat local-only verification.
- Payloads are not schema-validated against PDI-01; callers must preserve event schema and evidence provenance.

## 6. Acceptance gates
| Gate | Requirement | Status |
|---|---|---|
| PDI2-G1 | Threat model and HMAC limitations documented | DOCUMENTED |
| PDI2-G2 | Offline append and full-chain verification | IMPLEMENTED; execution pending |
| PDI2-G3 | Tampering, wrong-key, chain-order, key-length and invalid-log append tests | PASS — 6/6 isolated local tests (2026-12-20); no CI run |
| PDI2-G4 | Key custody reviewed on target device | NOT YET VERIFIED |
| PDI2-G5 | Public-key signature option independently reviewed | NOT IMPLEMENTED |
| PDI2-G6 | Integration with actual PDI-01 lifecycle records | NOT IMPLEMENTED |
| PDI2-G7 | Physical secure storage, trusted timestamp, external checkpoint | NOT IMPLEMENTED |

## 7. Scope boundary
PDI-02 is an internal engineering integrity mechanism. It is not a national robot identification number, manufacturer registration, certificate, proof of manufacture or evidence of legal compliance. Do not invent lifecycle records for unbuilt products.
