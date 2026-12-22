# PUI89 Private Real-Media Submission & Contributor Intake Process
**Version:** 1.0  
**Date:** 2026-12-12  
**Scope:** Six products × P01–P12 (72 workstreams)

## Status and purpose
This document specifies a controlled process for receiving real images, video and raw sensor data from researchers, orchard owners, operators, vehicle/fleet owners and voluntary contributors. It is an operating procedure and intake checklist, **not a public upload portal, legal agreement, or notice that PUI89 is currently accepting files through GitHub**.

No private submission channel is established by this document. Before inviting contributors or accepting files, the Founder must select and approve a secure, access-controlled, zero-cost transfer method and confirm who can access, retain and process the submission. Do not use a public GitHub issue, pull request, repository, discussion, website form without approved private storage, or ordinary public file link for raw media, personal data, identity documents, credentials or signed agreements.

## 1. Roles
- **Contributor / rights holder:** identifies the source and confirms authority to submit the material; provides rights and consent evidence.
- **PUI89 intake reviewer:** assigns an INT-ID, checks completeness, logs evidence references and applies only evidence-supported gate decisions.
- **Privacy / safety reviewer:** assesses identifiable people, private spaces, location and safety risks; specifies minimisation or redaction.
- **Data steward:** controls access, read-only originals, retention, checksums, manifest and withdrawal/retention records.
- **Founder:** approves opening a submission channel, any external invitation, agreements, exceptions, and promotion to training or release.

One person may perform multiple review roles only when the decision is recorded; the submitter must not self-approve their own rights or privacy gate.

## 2. Before accepting a submission
1. Approve the private transfer route, storage location, access list, retention period and deletion procedure.
2. Publish a clear submission notice explaining purposes, permitted data types, commercial AI training/evaluation intent, contact/withdrawal route, privacy precautions and that submission does not guarantee acceptance.
3. Use the contributor declaration and asset-level manifest in this repository as checklists. Obtain a separate written rights grant where the declaration alone does not establish all required rights.
4. Assign a unique intake ID and define the intended product(s), P01–P12 topic(s), modality and evaluation/training purpose.
5. Confirm that the contributor has authority over every submitted file and has disclosed third-party, platform, employer, customer, passenger, bystander, property-owner and embedded-content restrictions.

Do not send invitations, request data, sign terms or promise compensation/access until Founder approval.

## 3. Submission package
Request only what is needed:
- Completed contributor declaration; legal name or organisation contact only where necessary for rights verification, stored privately.
- Source description, capture location at an appropriately coarse level, capture dates/time zone, device/sensor, operator and collection method.
- Original filenames, formats, approximate sizes, duration/frame rate, resolution, sensor rates, units and calibration where available.
- Exact licence or signed permission grant, source ownership/authority, third-party restrictions and evidence references.
- Privacy/consent description: people, faces, plates, voices, minors, private property/interiors, precise location, sensitive activities and redaction already performed.
- Data dictionary, annotation guide, published checksum and provenance records where available.
- Intended use and any restrictions, embargo, expiry, withdrawal or deletion requirements.

Never request passwords, access tokens, identity documents unrelated to rights verification, or unnecessary personal information. Do not ask contributors to defeat access controls or breach another service's terms.

## 4. Secure transfer and quarantine
- Use only the Founder-approved private transfer route; transfer must be access-controlled and must not expose files to the public.
- If no approved route exists, accept metadata and a source link only; do not ask for or receive media bytes.
- Record transfer date, sender, receiving custodian, transfer method, file inventory and any known source checksums.
- Scan files using available local tools without uploading them to third-party scanning services. Preserve originals read-only; do not re-encode or edit originals.
- Calculate SHA-256 after receipt; record byte size and hash in the asset manifest. Derivatives receive new asset IDs and a parent-source reference.
- Keep raw media, consent forms, permission agreements, personal data and private location metadata outside Git and public websites.
- Restrict access to named reviewers with a documented need. Do not sync to personal cloud accounts or unapproved devices.

## 5. Gate workflow
| Gate | Required evidence | Permitted action |
|---|---|---|
| D0 / D0.5 | Source, owner, scope, inventory, version, modality and terms lead | Metadata only |
| D1-L | Copy/retention permission uncertain | Link-only hold; no bytes |
| D1-M / D1-S | Lawful copy/retention basis and privacy pre-screen | Quarantine only; sample-first |
| D2 | Rights holder authority; exact file coverage; commercial AI training/evaluation; derivatives; retention; deployment; attribution/share-alike; third-party terms | Rights PASS only on documented evidence |
| D3 | Consent/legal basis, privacy risks, minimisation/redaction, retention and safety | Privacy PASS only on documented evidence |
| D4 | Authenticity, file integrity, SHA-256, provenance, calibration, timestamps, units, duplicates and quality | Integrity PASS |
| D5 | Approved ontology, qualified annotation, QA/adjudication and agreement | Annotation approval |
| D6 | Group-level leakage-resistant splits and frozen test set | Split approval |
| D7 | Exact signed-off manifest, model, purpose, code/config and reproducible run record | Train/evaluate only approved assets |
| D8 | Separate product, publication, redistribution and deployment approvals | Release only within approved scope |

CONDITIONAL, HOLD and REJECT are not training permissions. A contributor's consent to submit is not automatically a rights grant from every person or rights holder represented in the files. A public licence for a dataset landing page does not automatically cover every embedded asset.

## 6. Withdrawal, retention and incident handling
- Provide a private route for contributors to ask questions, correct metadata or request withdrawal.
- Record each request, affected asset IDs, date, decision, downstream copies/derivatives and any legal or technical limits. Stop new use while a material rights or consent dispute is reviewed.
- Define retention and deletion at channel launch; do not promise retroactive removal from already-trained models unless that capability and obligation have been assessed.
- For accidental disclosure, unauthorised access, malware, misdirected transfer or suspected rights breach: isolate the affected material, suspend use, preserve incident evidence, notify the designated Founder/reviewer and follow the approved incident process.
- Do not make public statements about a contributor or incident without approval.

## 7. Minimum acceptance decision
A submission may be recorded as:
- **RECEIVED-METADATA:** source details only; no media bytes.
- **RECEIVED-QUARANTINE:** bytes received under a documented copy/retention basis; no training.
- **CONDITIONAL / HOLD:** one or more rights, privacy, integrity or scope checks unresolved.
- **APPROVED-FOR-EVALUATION** or **APPROVED-FOR-TRAINING:** only after all applicable gates and the exact asset-level manifest/purpose are approved.
- **REJECTED:** incompatible rights, authority, privacy, safety, provenance or quality.

The status belongs to each asset/file and intended purpose, not merely to the dataset name or contributor.

## 8. Product and topic mapping
Use the current six-product portfolio and P01–P12 taxonomy in the operational intake kit. Record only supported modalities/labels. Transfer data from other crops, robot platforms or vehicle domains must not be represented as PUI89 product-domain ground truth. China-origin media may be considered as data under the same rights, privacy and quality gates; this does not permit China-origin or China-controlled technology dependencies.

## 9. Founder launch checklist
- [ ] Approve a private zero-cost transfer route and named custodians.
- [ ] Approve storage, access controls, retention, backup and deletion.
- [ ] Approve contributor-facing notice and any rights-grant wording.
- [ ] Approve withdrawal and incident contact route.
- [ ] Test the process with a synthetic/non-sensitive submission before inviting real contributors.
- [ ] Confirm the asset manifest and offline validator workflow.
- [ ] Only then approve invitations or public submission announcements.

**Current implementation boundary:** this repository contains templates and procedures only. It does not create a secure upload endpoint, accept private submissions, grant rights, download media, or authorise model training.
