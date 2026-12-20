# PUI89 Product Digital Identity (PDI-01) — v0.1

**Status:** DOCUMENTED + VALIDATOR IMPLEMENTED + 6/6 LOCAL UNIT TESTS PASSED (2026-12-20). No CI run is claimed.  
**Scope:** Internal engineering identity and lifecycle traceability for the six PUI89 product lines.  
**Owner:** PUI89 independent research initiative.  
**Cost constraint:** Standard-library Python; no paid API, cloud, database, external service or CI required.

## 1. Purpose

Establish a stable identity for each physical product instance and link that identity to controlled engineering records across design, assembly, software/model releases, inspection, maintenance and retirement.

This is an internal PUI89 scheme. It is **not** a manufacturer registration, statutory identifier, product certification, proof of manufacture, or claim of compliance with any national standard.

## 2. Product scope

| Product code | Product |
|---|---|
| CHA | Coconut Harvest AI |
| SEN | PUI89 Sentinel |
| HOM | AI HOME |
| NOM | AI NOMAD |
| SUV | PUI89 AI Global SUV |
| SCO | PUI89 AI Step-Through Scooter |

These codes are PUI89 internal portfolio keys only. They are not official manufacturer or product codes.

## 3. Identity model

Each instance receives:
- `identity_scheme`: `PUI89-PDI-1`
- `product_code`: one of the six internal product keys above
- `product_instance_id`: UUIDv4, immutable after assignment
- `identity_status`: `design-record`, `prototype`, `production`, or `retired`

Recommended display form: `PUI89:<PRODUCT_CODE>:<UUID>`. The UUID is the unique instance key; do not encode mutable specifications or personal data into it.

A product model/SKU is not an instance identity. Every physical unit must receive a separate instance ID. Do not issue instance IDs for imagined units or imply that a concept has been manufactured.

## 4. Required traceability record

The JSON manifest records:
- product instance identity and assignment timestamp;
- hardware revision and component records;
- firmware and AI model names, versions and SHA-256 digests where files exist;
- asset paths and SHA-256 digests for evidence files;
- lifecycle events with timestamp, event type, actor role and evidence references.

Use `UNKNOWN` or omit an unavailable value; never invent supplier, origin, serial number, version, test result or approval. Record technology origin and control separately in line with PUI89's source restrictions. A model prediction is not evidence of ground truth.

## 5. Integrity and verification

The included offline validator:
1. validates required manifest fields and allowed product/status values;
2. checks UUID and timestamp syntax;
3. checks SHA-256 formatting;
4. optionally hashes each referenced local asset and compares it with the manifest.

The validator detects accidental mismatch; it does not provide cryptographic authenticity, trusted timestamping, access control, tamper-proof storage or non-repudiation. For stronger integrity, a future version may add signed manifests using an independently reviewed, locally held key. Never commit private keys or secrets.

## 6. Physical and machine-readable representations

Future prototype/production designs should display the same instance ID in:
- human-readable durable marking;
- machine-readable QR/Data Matrix or equivalent;
- a protected digital record in non-volatile memory, where the hardware supports it.

The three representations must resolve to the same record. Do not add a public network endpoint or expose internal component/security details by default. QR payloads should contain only the opaque instance ID or a controlled lookup URI, not sensitive data.

These are design requirements only. No physical marking, secure element, QR deployment or non-volatile storage implementation is claimed.

## 7. Relationship to China GB/T 48541-2026

China's GB/T 48541-2026, *Robot identification number*, is a recommended national standard scheduled to take effect on 1 February 2027. The official description specifies a 20-character robot product identification code, three corresponding marking forms (digital storage, human-readable and machine-readable), and marking on the robot, outer packaging and accompanying documents.

PUI89 should study its architecture but must not:
- label an internal PDI UUID as a GB/T RIN;
- fabricate or self-assign an official manufacturer identification code;
- claim compliance or registration without the applicable authorization and complete standard review;
- assume the standard automatically applies to every PUI89 product category or to products manufactured outside its jurisdiction.

Before any China-market robot deployment, obtain the complete standard, confirm product scope, verify the current legal/administrative requirements and obtain official code allocation through the authorized process. The separate MIIT interim-measures document found during this review is a **draft for comments**, not treated here as final law.

Official references:
- SAMR publication notice: https://www.samr.gov.cn/xw/sj/art/2026/art_b7d2b3db7ce642debcbc6d2970a57129.html
- SAMR technical interpretation: https://www.samr.gov.cn/bzjss/bzjd/art/2026/art_454cab12ff14447aa35b9fcf2ad4a3f1.html
- National standards information record: https://std.samr.gov.cn/gb/search/gbDetailed?id=jTgwU5NE9G0%3D&mode=p
- MIIT draft interim measures: https://www.miit.gov.cn/cms_files/filemanager/1226211233/attach/202610/61d2a3c5329a4bb8ab872b2c06a7e221.pdf

## 8. Acceptance gates

| Gate | Requirement | Current status |
|---|---|---|
| PDI-G1 | Identity schema and six-product mapping documented | DOCUMENTED |
| PDI-G2 | Offline manifest validator implemented | IMPLEMENTED |
| PDI-G3 | Unit tests executed successfully | PASS — 6/6 local tests (2026-12-20) |
| PDI-G4 | Signed manifest/key custody design reviewed | NOT IMPLEMENTED |
| PDI-G5 | QR/physical label/digital storage prototype | NOT IMPLEMENTED |
| PDI-G6 | Real unit and lifecycle records | NOT AVAILABLE |
| PDI-G7 | Legal/standards applicability review per market | NOT YET VERIFIED |

## 9. Run locally

From repository root:

```bash
python tools/pdi/validate_manifest.py --manifest tools/pdi/examples/sentinel-prototype.example.json
python -m unittest discover -s tools/pdi/tests -v
```

To verify referenced evidence files, add `--verify-assets`. The example manifest is explicitly fictional and must never be represented as a real product or test record.

## 10. Change control

Do not change an assigned instance UUID. Correct metadata through a dated lifecycle event and preserve prior records. If an identity is compromised or duplicated, mark it as disputed/retired and issue a new ID only under a documented resolution procedure; never silently overwrite history.
