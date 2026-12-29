> **HISTORICAL AUDIT — SUPERSEDED AS CURRENT TAXONOMY on 29 December 2026.** This audit records the former C01/C02, S01/S02, H01/H02, N01/N02, V01/V02 and M01/M02 registry. Its findings are historical and must not be treated as validation of P01–P12 consistency. A new migration audit is required.

---

# PUI89 Full 12-Topic Consistency Audit — 20 December 2026

**Repository:** Pui89/PUI89-Research  
**Working branch:** audit/12-topic-consistency-20261220  
**Delivery:** Draft PR #313 → main. Earlier PR #312 was merged at an earlier revision and does not contain this complete alignment tranche.  
**Status:** PARTIAL AUDIT IMPLEMENTED — documentation alignment tranche; repository-wide scan remains open.

## 1. Authority and invariants
- Authority: PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md.
- Exactly 12 active topic IDs map to six products: C01/C02, S01/S02, H01/H02, N01/N02, V01/V02 and M01/M02.
- Shared AI Core is infrastructure, not a seventh product.
- No human annotation, manual correction or AI pseudo-labels. Unsupported targets are UNKNOWN.
- N02 remains PROPOSED / DOCUMENTED and NOVELTY HOLD.
- No merge, deployment, training, dataset admission or physical validation is authorized or claimed by this audit.

## 2. Findings from inspected documents

| Area | Finding | Severity | Action |
|---|---|---:|---|
| Canonical registry | Defines 12 IDs and current scope | PASS | Retained as authority |
| Topic naming policy | Matches registry IDs/titles | PASS | Linked to active protocol |
| 16 Dec research protocols | Header says 11 topics; body contains superseded topic names/scopes and lacks the current N02 protocol | CRITICAL | Replaced active file with canonical v1.1 |
| Automatic Label Generation standard | Matrix omitted N02 and had stale S02/H02/M02 label targets | HIGH | Updated affected rows and added N02 |
| Q1 maximum-speed plan | Contains older topic descriptions | HIGH | Added scope-control notice; registry/protocol override it |
| English README | Did not directly surface registry as authority | MEDIUM | Added registry, protocol and audit navigation |
| Thai README | Did not clearly surface the active protocol | MEDIUM | Added canonical navigation |

## 3. Implemented in this tranche
1. Added this audit record.
2. Replaced the active 12-topic protocol file with Version 1.1 aligned to all 12 registry rows. Each topic has a question, synthetic-data strategy, automatic-GT strategy, baselines, metrics, ablations and boundary.
3. Updated the Automatic Label Generation matrix for C01, S02, H02, N02 and M02.
4. Updated registry and naming-policy links to the active protocol and audit.
5. Updated English and Thai README navigation.
6. Added a scope-control notice to the historical maximum-speed plan.

## 4. Remaining work — not complete
- Scan remaining Markdown, CSV, JSON, YAML, Python constants/tests, website files and linked product repositories for stale IDs, titles, product names or scope.
- Review novelty programme and screening register for 12-topic alignment and claim-level evidence.
- Verify dataset manifests, rights, provenance, hashes and downloads from actual files.
- Verify topic-specific generators, schemas, validators and tests against this protocol.
- Review Q1 journal routes and all mandatory author charges before choosing a target.
- Run no paid services or unapproved GitHub Actions. Local verification remains to be performed and recorded.

## 5. Audit decision
**DOCUMENTATION ALIGNMENT:** PARTIAL PASS for files changed in this tranche.  
**REPOSITORY-WIDE CONSISTENCY:** NOT YET VERIFIED.  
**NOVELTY:** HOLD. **DATA RIGHTS:** NOT YET VERIFIED. **IMPLEMENTATION/TRAINING/TESTING/PHYSICAL VALIDATION:** NOT YET VERIFIED.

Do not describe this audit as complete until Section 4 is evidenced.
