# PUI89 Security Intelligence — Operational Starter Kit
**Status:** DOCUMENTED / SCRIPTS ADDED / NOT EXECUTED ON USER DEVICE  
**Date:** 2026-12-16

## Included
- `scripts/security/Windows-Security-Preflight.ps1`: read-only Windows tool/WSL inventory.
- `scripts/security/linux-security-preflight.sh`: read-only Linux/WSL tool/OS inventory.
- `config/security/vuls-local.example.toml`: localhost-only Vuls configuration example.

These preflight scripts do not install tools, modify settings, contact external services, scan networks, inspect credentials, or remediate vulnerabilities.

## Windows 11 preflight
Open PowerShell in a local clone of this repository:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\scripts\security\Windows-Security-Preflight.ps1
```

The script creates a timestamped report under `security-evidence\`. Review it locally and redact computer aliases, paths and WSL distribution details before sharing.

## WSL/Linux preflight
From the repository directory inside WSL:

```bash
bash scripts/security/linux-security-preflight.sh
```

## Vuls local-only pilot
Vuls supports local scan mode; localhost with port `local` makes it execute locally rather than SSH to another host. See the official scan documentation before using the configuration example.

1. Use a disposable Linux VM or WSL distribution you own and administer.
2. Install Vuls only by following the current official upstream instructions. Pin and record the release.
3. Review `config/security/vuls-local.example.toml`; copy it to a private local config path and adjust only after confirming your Vuls version's configuration schema.
4. Set up the required vulnerability dictionaries/advisory data using official Vuls instructions. Record source and freshness.
5. Run `vuls configtest -config /path/to/private/config.toml` and resolve errors.
6. Only after reviewing the target configuration, run `vuls scan -config /path/to/private/config.toml localhost`.
7. Preserve raw results and SHA-256 hashes privately. Never commit raw host inventory or reports to a public repository.

The example targets only localhost. Do not add remote hosts or CIDR ranges to this pilot.

## Trivy local filesystem pilot
After installing Trivy from its official documentation, run it manually against a selected local project directory:

```bash
trivy fs --scanners vuln,misconfig --format json --output trivy-report.json .
sha256sum trivy-report.json
```

Review the target directory first. Do not include secrets, personal data, private datasets or credentials. Trivy may update its vulnerability database from the network; database download and scan time should be recorded. A Trivy filesystem scan is not equivalent to a Vuls OS-package host scan.

For a local container image, use `trivy image --format json --output image-report.json IMAGE:TAG` only for an image you own or are authorized to assess. Prefer immutable image digests for repeatability.

## Evidence and privacy
- Keep raw reports in a private local directory, not in the public repository.
- Record UTC timestamp, tool version, target alias, image digest/OS release, database timestamp, exact command, exit code and SHA-256.
- Redact hostnames, usernames, IP addresses, file paths, package inventory and tokens before sharing.
- Do not use hosted CI workflows as part of this starter kit.
- Do not run automatic package upgrades or remediation.

## Completion gates
| Gate | Current status |
|---|---|
| Starter scripts committed | DOCUMENTED IN REPOSITORY |
| Script syntax/runtime on Windows 11 | NOT YET TESTED |
| Script runtime in WSL | NOT YET TESTED |
| Vuls installed and version pinned | NOT YET VERIFIED |
| Vuls local scan completed | NOT YET VERIFIED |
| Trivy scan completed | NOT YET VERIFIED |
| Findings manually triaged | NOT YET VERIFIED |

## Upstream references
- Vuls scan usage: https://vuls.io/docs/en/usage-scan.html
- Vuls local scan architecture: https://vuls.io/docs/en/architecture-remote-local.html
- Trivy filesystem scanning: https://www.trivy.dev/docs/latest/guide/references/configuration/cli/trivy_filesystem/

**Important:** A preflight report is not a vulnerability scan. Do not claim a device or PUI89 product is secure based on these scripts.
