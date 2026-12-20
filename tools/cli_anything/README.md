# PUI89 CLI-Anything preflight

This folder contains the first executable PUI89 integration component: a **read-only, zero-dependency environment discovery script**.

## Run on Windows 11

Open PowerShell in the repository root:

```powershell
py -3 tools/cli_anything/preflight.py
```

If the Python launcher is unavailable:

```powershell
python tools/cli_anything/preflight.py
```

The script prints a JSON report showing whether these executables can be discovered:

- CLI-Hub
- CLI-Anything Blender harness
- CLI-Anything GIMP harness
- Blender
- GIMP
- FreeCAD
- LibreOffice

Save a report if desired:

```powershell
py -3 tools/cli_anything/preflight.py > cli-anything-preflight.json
```

## Inspect already-installed Python package metadata

This optional second read-only check reports metadata for CLI-Anything packages already present in the active Python environment:

```powershell
py -3 tools/cli_anything/package_metadata_screen.py
```

Save a report if needed:

```powershell
py -3 tools/cli_anything/package_metadata_screen.py > cli-anything-package-screen.json
```

See [package metadata screen guide](PACKAGE_METADATA_SCREEN.md). This does not import or execute packages, access the network, install dependencies, or prove licence/provenance compliance.

## Safety properties

- Python standard library only.
- No package installation.
- No network requests.
- Does not launch any application.
- Does not execute discovered programs.
- Does not read or modify project/product files.
- Does not install CLI-Hub or any harness.

## Interpret the result

`FOUND` means only that an executable path was located. It does **not** prove that the application works, that a matching CLI-Anything harness exists, or that licences, dependencies, provenance, origin/control, security and commercial-use requirements have passed.

`NOT_FOUND` means the executable was not found on PATH or in the small set of common Windows locations. It does not prove the software is absent.

## Next gate

After running the preflight, review the JSON report and perform separate source/version/licence/dependency screening. Only then may a narrowly scoped, founder-approved pilot be installed and run on disposable synthetic inputs.

Do not treat this preflight as a functional test or product validation.
