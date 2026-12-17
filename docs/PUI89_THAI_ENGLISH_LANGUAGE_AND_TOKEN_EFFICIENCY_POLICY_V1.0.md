# PUI89 Thai–English Language and Token-Efficiency Policy

**Version:** 1.0  
**Date:** 17 December 2026  
**Status:** DOCUMENTED / IMPLEMENTATION POLICY — repository documentation only; runtime integration and token savings are NOT YET VERIFIED.

## 1. Objective

Make Thai a first-class user and documentation language while retaining English as the canonical language for engineering identifiers, schemas, code interfaces and primary research artifacts. Minimize duplicated knowledge and unnecessary translation work without reducing accuracy, safety, accessibility or evidence quality.

**Core principle:** one source of truth, multiple language views.

## 2. Language architecture

| Content type | Canonical representation | Thai handling |
|---|---|---|
| Code, API names, schema keys, file paths, IDs | English / exact machine identifiers | Explain in Thai; never translate identifiers |
| Research protocols, manuscripts and technical specifications | English primary | Concise Thai summary or linked Thai edition where useful |
| User-facing instructions and product interfaces | Locale-aware | Thai and English supported |
| Dataset source text, captions and metadata | Preserve source language and original bytes | Add translation as a separate, traceable field |
| Logs, manifests and experiment records | Stable machine-readable English keys | Localized display labels only |
| Safety warnings and consent text | Controlled canonical meaning | Professionally reviewed Thai wording before deployment |

## 3. Token-efficiency rules

1. Do not store a full duplicate of a document solely to provide a translation when a concise Thai summary or linked language field is sufficient.
2. Keep one canonical technical definition; reference it by stable ID from Thai documentation.
3. Translate only requested or changed sections. Do not retranslate unchanged content.
4. Reuse a versioned glossary and approved translations across all six products and twelve topics.
5. Keep prompts compact: include essential instructions, relevant product/topic context and changed evidence only.
6. Never remove safety, privacy, licensing, provenance, uncertainty or validation requirements to save tokens.
7. Do not assume Thai always uses more tokens than English. Measure actual token counts with the target model/tokenizer and representative prompts.
8. Report token savings only from repeatable before/after measurements using equivalent tasks and equivalent output quality.

## 4. Translation and data integrity

- Preserve original Thai or other source-language dataset content unchanged.
- Store translations separately with source ID/hash, target language, translation version, method and review status where applicable.
- Machine translation is a convenience layer, not ground truth and not a substitute for legal, safety or scientific review.
- Do not translate or normalize code, identifiers, units, measurements, labels or quoted source text in ways that alter meaning.
- Mark uncertain, ambiguous or unsupported translations as REVIEW_REQUIRED; do not silently guess.
- Keep synthetic ground truth, real-world measurements and AI predictions separate. Translation must never create or upgrade ground-truth status.

## 5. Shared terminology

Maintain a single glossary with stable term IDs and fields for:
- canonical English term;
- approved Thai equivalent;
- definition and usage context;
- prohibited/ambiguous alternatives;
- review status and version.

Initial examples:

| Term ID | English | Thai |
|---|---|---|
| GT | Ground truth | ข้อมูลอ้างอิงความจริง |
| OOD | Out-of-distribution | ข้อมูลนอกการกระจายที่ใช้ฝึก |
| Uncertainty | Uncertainty | ความไม่แน่นอน |
| Data provenance | Data provenance | ที่มาและประวัติของข้อมูล |
| Abstention | Abstention | การงดให้ผลเมื่อหลักฐานไม่เพียงพอ |
| Sensor fault | Sensor fault | ความขัดข้องของเซนเซอร์ |

These are working translations; topic owners should review terminology in context before publication or product deployment.

## 6. Portfolio coverage

Apply this policy consistently to:
- Coconut Harvest AI;
- PUI89 Sentinel;
- AI HOME;
- AI NOMAD;
- PUI89 AI Global SUV;
- AI Step-Through Scooter;
- Shared AI Core infrastructure;
- all twelve canonical research topics.

Shared AI Core provides reusable language conventions and terminology. It is infrastructure, not a seventh product or a duplicate knowledge base.

## 7. Validation requirements

Before claiming implementation or savings, test:
1. Meaning preservation on representative Thai↔English technical examples.
2. Identifier, schema-key, unit and numeric-value preservation.
3. Safety-warning and negation preservation.
4. Source-text and translation traceability.
5. Glossary consistency across all six products and twelve topics.
6. Token counts for equivalent English-only, Thai-only and bilingual tasks using the actual target tokenizer/model.
7. Output quality and task completion, not token count alone.

Record tokenizer/model version, prompt, input/output token counts, task result, reviewer and date. Compare like-for-like tasks. A lower token count is not a success if meaning or task quality declines.

## 8. Evidence and rollout states

Use explicit states:
- **DOCUMENTED:** policy and design are written.
- **IMPLEMENTED:** code, glossary or interface changes exist in the repository/runtime.
- **TESTED:** named tests were executed and results recorded.
- **VALIDATED:** independent review confirms the defined acceptance criteria.

Current state for this policy: **DOCUMENTED**. Runtime bilingual support, portfolio-wide adoption, tokenizer benchmarking and measured token reduction are **NOT YET VERIFIED**.

## 9. Constraints

- Zero-cost implementation by default; no paid APIs, hosted translation services or paid compute.
- No automatic GitHub Actions, deployment or merge as part of this policy.
- Preserve all dataset licensing, commercial-use, AI-training, privacy, provenance and hardware/model origin restrictions already in force.
- No fabricated test results, token savings, translations approvals or deployment claims.

## 10. Acceptance criteria

The policy can be marked implemented only when the glossary and language metadata convention are committed, representative examples pass integrity checks, and affected documentation links are verified. Token optimization can be marked validated only after repeatable target-tokenizer measurements and quality checks.


## 11. Initial repository implementation tranche

The following reusable assets have been added on the feature branch:
- `docs/PUI89_BILINGUAL_GLOSSARY_V1.0.json` — shared term IDs and English/Thai working definitions.
- `research_tools/translation_integrity.py` — dependency-free protected-span integrity checker.
- `research_tools/test_translation_integrity.py` — unit tests for identifiers, numeric values, units, code spans, URLs, explicit protected phrases and empty translations.

Run the focused test suite from the repository root:

```bash
python -m unittest discover -s research_tools -p 'test_translation_integrity.py'
```

The six focused tests were executed in a local Python environment and passed. This is a local test result for the checker logic; it is not a GitHub Actions result, a semantic translation assessment, a complete portfolio integration test or a token-savings benchmark. Glossary entries remain working translations pending contextual review.

The checker deliberately validates only protected technical spans. It cannot detect every mistranslation, dropped negation or changed legal/safety meaning. Use `--protect` for exact critical phrases and require contextual review for safety-critical, rights-related and publication text.

**Updated evidence state:** glossary and checker files are committed on this feature branch; focused local tests PASS (6/6). Six-product/twelve-topic runtime integration, semantic translation validation and measured token reduction remain NOT YET VERIFIED.
