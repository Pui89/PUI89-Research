# Manuscript package build request — 2027-01-02

This evidence note records the request to run the consolidated 12-paper document build on the current branch after adding the topic-specific extended technical appendices.

- Canonical topic set: C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01, M02.
- Scope authority: docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md.
- Source manuscripts: papers/q1_12_topic_parallel/{ID}.md.
- Added appendix source: tools/q1_manuscript_addenda_20270102.json.
- Build implementation: tools/build_q1_manuscript_package.py.
- N02 remains PROPOSED / DOCUMENTED ONLY; no numerical results or implementation are implied.
- This file records a build request only. It is not evidence that the workflow ran or that any output passed validation.

The package build must report actual per-topic word counts, DOCX/PDF readability, ZIP integrity and SHA-256 values. If the workflow is not executed, all generated-document status fields remain NOT VERIFIED.
