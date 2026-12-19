# Repository instructions

## Mandatory governance preflight

Before modifying research-topic documents, code, datasets, simulators, experiments or manuscripts:
1. Read docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md and follow docs/q1-publication/PUI89_TOPIC_NAMING_AND_SCOPE_LOCK_POLICY_20261219.md.
2. Run: python research_tools/pui89_governance_guard.py --root .
3. For dataset intake, also run with --dataset-manifest; unknown rights, provenance, privacy or hash blocks use.
4. For evidence-stage changes, also run with --evidence; never advance without inspectable evidence.
5. Do not add GitHub Actions, paid APIs, cloud dependencies or deployments without explicit Founder approval.
6. If registry and artifact disagree, stop. Do not infer scope from old branches, commits or archived files. Scope changes require Founder approval and synchronized registry updates.
7. A structural PASS is not novelty clearance, legal approval, training, testing, independent validation or physical validation.
