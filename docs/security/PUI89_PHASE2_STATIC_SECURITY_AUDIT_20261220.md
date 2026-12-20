# PUI89 Phase 2 Static Security Audit — 2026-12-20

**Status:** DOCUMENTED / STATIC REVIEW ONLY. No Actions workflows were run. No penetration test, secret-store inspection, branch-protection inspection, live asset scan, or production validation was performed.
**Scope:** 11 PUI89 repositories; workflow inventory and selected security/intake/deployment workflows reviewed from the repository default branches on 2026-12-20.
**Purpose:** Convert the post-patch persistence recovery baseline into concrete repository and workflow hardening actions.

## Executive result

- Workflow files discovered in the repository trees: **112 total** across 11 repositories.
- Selected workflows reviewed by source inspection: security, CodeQL, dependency review, Pages deployment, and media intake.
- A workflow-input shell-interpolation hardening change is included in Draft PR #315.
- No evidence was found in this review that PUI89 operates FortiWeb. The FortiWeb incident is used as a defensive design case, not as a claim that PUI89 was affected or compromised.

## Repository workflow inventory

| Repository | Workflow files | Notes from tree inventory |
|---|---:|---|
| PUI89-Shared-AI-Core | 9 | Includes repository security monitor and shared-core checks |
| PUI89-Research | 1 | Manual-only internal media intake workflow |
| Pui89.github.io | 23 | Includes Pages build/deploy, security audit, portfolio validation |
| Coconut-Harvest-AI | 27 | Includes security, CodeQL, dependency and product verification workflows |
| PUI89-All-Terrain-Inspection-Robot | 29 | Includes security, CodeQL, dependency review and robot validation workflows |
| AI-Home-Safety-Robot | 4 | Includes read-only security audit workflow |
| AI-Mobile-Assistant-Robot (AI NOMAD) | 9 | Includes dependency, CodeQL, Gitleaks and security checks |
| PUI89-AI-Global-SUV | 4 | Includes read-only security audit workflow |
| AI-Step-Through-Scooter | 5 | Includes read-only security audit workflow |
| PUI89-MOS | 1 | CPU-only test workflow; no dedicated security-audit workflow seen in tree |
| Pui89 umbrella | 0 | Governance/documentation repository; no Actions workflow found |

Counts are file-tree observations, not proof that workflows are enabled, successful, or enforcing branch protection.

## Confirmed source-level observations

### 1. Research media-intake workflow: shell input boundary

The original workflow interpolated dispatch inputs directly into a shell command. The Python program validates them as integers and enforces hard caps, but validation occurs only after the shell has parsed the command. This is an avoidable command-injection boundary.

**Change included in Draft PR #315:** pass dispatch values through step-level environment variables, then quote the environment-variable expansions in the command. Python's integer parsing and hard caps remain the second validation layer. This change does not enable downloads; the workflow remains manual-only and the intake program's default behavior remains metadata-only unless its explicit download flag and exact-asset approval requirements are met.

### 2. Mutable GitHub Actions references

Selected workflows contain mutable version tags such as `actions/checkout@v4`, `actions/setup-python@v5`, `actions/upload-artifact@v4`, `github/codeql-action/init@v4`, and `actions/dependency-review-action@v4`. Other security workflows already use full commit-SHA pins.

**Risk:** a mutable tag can point to different action code later.  
**Required remediation:** resolve each action to a verified upstream full commit SHA, add a version comment, review release provenance, then pin. Do not substitute a guessed SHA. This audit records the locations as review candidates; it does not claim that every tag is exploitable or malicious.

### 3. CodeQL action versions

Coconut, Sentinel and NOMAD security workflows use an immutable commit SHA for CodeQL, but the selected source shows an older pin. A Dependabot update is visible in the Coconut repository. This is a maintenance/update review item, not a confirmed vulnerability in the pinned action.

**Required remediation:** review the repository's current Dependabot PR and official CodeQL release notes; update init and analyze together to a verified compatible SHA.

### 4. Least-privilege workflow permissions

Several reviewed security workflows define top-level `contents: read` and narrow job-level permissions for CodeQL SARIF upload. This is a positive control. NOMAD's dependency-review job grants `pull-requests: write`; verify whether comment publishing is required, and reduce it if not. The Pages deployment workflow grants `pages: write` and `id-token: write` only to the deploy job and uses the `github-pages` environment; environment protection settings were not accessible in this review.

### 5. Security scanning limitations

The inspected PUI89 standard-library audit script scans tracked files and a finite set of credential patterns, detects selected sensitive-looking filenames, and checks basic workflow properties. It does not inspect Git history, GitHub Actions secret stores, organization secrets, external systems, malware, every token format, or runtime state. A clean result must not be treated as proof of no compromise.

### 6. Research media intake rights gate

The intake code fails closed on missing provenance and requires an exact-asset PUI89 human review record before a download can occur. This is a rights/provenance review, not human annotation or ground-truth labeling. Keep those concepts separate. The workflow currently invokes metadata-only mode because it does not pass the explicit `--download-approved` flag.

## Priority remediation register

| Priority | Area | Required action | Status |
|---|---|---|---|
| P0 | FortiWeb, only if present in an actual PUI89 environment | Inventory product/version and management exposure; apply vendor-fixed release; preserve logs; reconcile administrator accounts and config; rotate exposed credentials/keys; review downstream access | NOT APPLICABLE unless asset inventory finds FortiWeb |
| P1 | Research media intake | Pass dispatch values through environment variables; preserve numeric bounds and metadata-only default | IMPLEMENTED IN Draft PR #315; NOT TESTED |
| P1 | GitHub organization/repository administration | Review owners/admins, collaborators, GitHub Apps, OAuth grants, deploy keys, PATs, branch rules, environment protection, Actions settings and secret scopes | NOT YET VERIFIED |
| P1 | Mutable action refs | Resolve and pin every third-party action to a verified full SHA | PARTIAL: checkout pinned in Draft PR #415 (Coconut) and #295 (Sentinel); remaining refs REVIEW REQUIRED |
| P1 | CodeQL pins | Review and update old CodeQL pins in Coconut, Sentinel and NOMAD after verifying upstream SHAs | REVIEW REQUIRED |
| P1 | Secret exposure | Run approved secret scanning including history; if any real credential is exposed, revoke/rotate it and inspect downstream use | NOT RUN |
| P2 | Dependency health | Review Dependabot alerts/PRs and lockfile coverage in each repository; produce an SBOM where feasible | NOT YET VERIFIED |
| P2 | Security-audit workflow coverage | Add a dedicated read-only audit workflow to MOS if desired; decide whether the umbrella repository needs CI or remains documentation-only | PROPOSED |
| P2 | Pages publishing | Verify `github-pages` environment reviewers/branch restrictions and restrict deploy permissions to the deployment job | NOT YET VERIFIED |

## FortiWeb incident relevance

Fortinet advisory FG-IR-26-280 identifies affected FortiWeb releases and fixed versions. Government and security reporting warns that upgrading does not automatically remove administrator accounts planted before patching. If a PUI89-managed environment actually contains an affected FortiWeb appliance, use the post-patch compromise recovery checklist, not version upgrade alone.

- Affected 8.0.2–8.0.5 → fixed 8.0.6 or later in that branch
- Affected 7.6.5–7.6.9 → fixed 7.6.10 or later in that branch
- Affected 7.4.10–7.4.13 → fixed 7.4.14 or later in that branch
- Affected 7.2.12 → fixed 7.2.13 or later in that branch

Verify the exact current vendor advisory and product branch before making a production change.

## Evidence and limitations

- Repository tree inventory and selected workflow source files were inspected.
- No GitHub Actions run was triggered.
- No credentials, tokens, or secret values were accessed or printed.
- GitHub secret-store values, organization audit logs, branch-protection settings, environment reviewers, and Dependabot alert state were not verified.
- No FortiWeb asset inventory was supplied or found in the reviewed repository scope.
- No claim of IMPLEMENTED, TESTED, or VALIDATED is made for controls that have only been documented or statically reviewed.

## References

- Fortinet PSIRT FG-IR-26-280: https://fortiguard.fortinet.com/psirt/FG-IR-26-280
- GovCERT Hong Kong alert (updated 18 Dec 2026): https://www.govcert.gov.hk/en/alerts_detail.php?id=2247
- Field Effect incident analysis: https://fieldeffect.com/blog/fortinet-vulnerability-enables-admin-access
- Thailand SEC cyber alert PDF: https://www.sec.or.th/TH/Documents/CyberResilience/cyber-alert-111269.pdf

**Acceptance rule:** a static source review is not a live security audit. Upgrade a control's status only when the relevant configuration, logs, test output, and owner approval are available.
