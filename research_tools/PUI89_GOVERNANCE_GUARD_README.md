# PUI89 Governance Guard

Dependency-free, local-first structural preflight. No network, paid service, cloud dependency or GitHub Actions.

Run from the repository root:

    python research_tools/pui89_governance_guard.py --root .
    python research_tools/test_pui89_governance_guard.py

Optional manifests:

    python research_tools/pui89_governance_guard.py --root . --evidence path/to/evidence.json
    python research_tools/pui89_governance_guard.py --root . --dataset-manifest path/to/dataset_manifest.json

Exit codes: 0 PASS, 1 findings, 2 invalid invocation. Checks the canonical 12-ID registry, topic rows, local Markdown/HTML links, evidence-stage references and dataset-rights metadata. If a dataset asset includes file_path, its SHA-256 is checked against the actual file bytes.

Dataset manifest: JSON object with a non-empty assets array. Each asset requires asset_id, source_url, provenance, exact licence_id, rights_evidence_url, 64-character SHA-256, commercial_use=true, ai_training=true, privacy_review=PASS (or justified NOT_APPLICABLE_WITH_REASON), and rights_status=APPROVED. Images, video and raw datasets are not rejected solely because they are China-origin, China-controlled or have unknown source-control status; every file must still pass all rights, commercial-use, AI-training, privacy and provenance gates. Restricted technology asset types (hardware, sensors, robotics, compute, model weights, cloud and platform dependencies) must explicitly establish non-China origin/control; CHINA_CONTROLLED or UNKNOWN fails closed for those types.

Evidence manifest: JSON object with topic_id, stage and artifact_refs. Canonical stages are PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED. RIGHTS_APPROVED and later stages require approval_or_gate_ref; TESTED and VALIDATED require test_command and test_result; VALIDATED additionally requires independent_validation_ref. Legacy stage APPROVED is normalized to RIGHTS_APPROVED for backward compatibility. A NOVELTY_PASS claim requires both claim_level_patent_review_ref and claim_level_literature_review_ref plus an approval_or_gate_ref. For N02, the registry boundary must first be updated through approved change control; the guard reads the current registry rather than permanently hard-coding a status. The guard does not itself approve any claim.

Limitations: It cannot independently verify licence wording, source ownership, rights-holder authority, privacy, novelty or physical performance. A rights evidence URL and licence ID are required as metadata but still need human review. It verifies SHA-256 bytes only when file_path is supplied. A structural PASS is not legal or scientific approval. Run locally before commits; inspect every finding.
