# PUI89 Fast-Track Automation — Offline Audit

**Status:** IMPLEMENTED ON A DRAFT BRANCH; execution and test results are NOT YET VERIFIED.  
**Branch:** `automation/fast-track-audit-20261219`

## Quick start

From the repository root, using Python 3.9+ and no third-party packages:

```bash
python tools/pui89_fast_track_audit.py
python tools/pui89_fast_track_audit.py --json
```

The audit compares the canonical 12 topic IDs across the registry, runtime topic table and legacy generator allowlist; checks the proposed N02 title and AI NOMAD mapping; confirms the legacy generator remains disabled; and checks README alignment.

## Safety and evidence boundaries

- Local, read-only audit: no network calls, GitHub Actions, cloud services, paid APIs or deployment.
- Does not generate labels, train models, modify files, merge PRs or change branches.
- Automatic ground truth remains restricted to deterministic synthetic geometry, simulator state, physics, sensor measurements and metadata. No human annotation, manual correction or pseudo-labels.
- A PASS means only that the static checks in this script passed. It is not a novelty, rights, test, product or physical-validation PASS.
- Patent/literature review, dataset license/provenance/SHA-256 verification, unit-test execution and independent validation remain separate gates.

## Fast-track operating sequence

1. Run this audit after changes to the registry, runtime topic mapping or README.
2. Fix ERROR findings before advancing the relevant PR.
3. Resolve WARN findings and attach evidence to the PR.
4. Run the repository's unit tests locally; record command, environment and result. Do not claim tests passed unless actually executed.
5. Keep all PRs draft until a human reviews the diff and explicitly authorizes any merge.
6. Report novelty as HOLD until claim-level patent and literature review supports a defensible distinction.

## Output contract

The JSON report contains an overall static status, topic counts, findings and explicit limitations. Store reports as evidence only when their commit SHA and execution environment are recorded.
