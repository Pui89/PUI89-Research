# PUI89 CLI-Anything package metadata screen

This is a read-only local metadata inspection tool. It checks whether selected CLI-Anything Python distributions are already installed and reports their declared version, licence metadata, dependency declarations, project URLs and optional `direct_url.json`.

## Run

From the repository root:

```powershell
py -3 tools/cli_anything/package_metadata_screen.py
```

Save a report if desired:

```powershell
py -3 tools/cli_anything/package_metadata_screen.py > cli-anything-package-screen.json
```

## Safety

- Uses Python's standard-library `importlib.metadata`.
- Does not import or execute CLI-Anything packages or entry points.
- Does not contact package registries or other network services.
- Does not install, upgrade, uninstall or modify packages.
- Does not recursively resolve dependencies.

## Interpretation

A listed package is merely present in the Python environment being used to run this script. A missing package is not installed in that environment. Metadata fields are claims supplied by package publishers; they do not establish valid licensing, trustworthy provenance, commercial-use permission, dependency origin/control, security or compatibility.

`direct_url.json` may record a local/VCS source URL for some installations. Its absence does not prove where a package came from. Do not approve installation based on this report alone.

## Next gate

Review the report alongside the exact source repository, release tag/commit, package files, full dependency tree and PUI89 non-China-origin/control requirements. Installation still requires explicit founder approval.
