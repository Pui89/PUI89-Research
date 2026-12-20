# PUI89 CLI-Anything Upstream Compatibility Screen v0.2

**Review date:** 20 December 2026  
**Status:** DOCUMENTED — preliminary source-level screen only. No packages installed; no upstream harness executed.  
**Scope:** Blender, GIMP, FreeCAD and LibreOffice for PUI89 engineering/research workflows.

## 1. Executive decision

Do not treat the four applications as equally supported by CLI-Anything.

- **Blender — candidate for a controlled pilot.** The upstream project README lists a `cli-anything-blender` harness and reports a test suite for it.
- **GIMP — candidate for a controlled pilot.** The upstream project README lists a `cli-anything-gimp` harness and reports a test suite for it.
- **FreeCAD — HOLD.** It is mentioned in an upstream scientific-computing category, but the reviewed README does not list a corresponding generated harness in its detailed tested-software table.
- **LibreOffice — HOLD.** It is mentioned in an upstream enterprise/office category and as a possible backend dependency, but the reviewed README does not list a corresponding generated harness in its detailed tested-software table.

An application appearing in a category or wishlist is not evidence that a working, maintained, tested harness is available for the exact version and operating system PUI89 uses.

## 2. Upstream evidence snapshot

Source reviewed: [HKUDS/CLI-Anything upstream repository](https://github.com/HKUDS/CLI-Anything) and its README as surfaced on 20 December 2026.

| Target | Evidence in reviewed upstream README | PUI89 status |
|---|---|---|
| Blender | Detailed software table lists `cli-anything-blender`, backend `bpy`, and 208 tests | DISCOVERED; local compatibility NOT VERIFIED |
| GIMP | Detailed software table lists `cli-anything-gimp`, backend Pillow + GEGL/Script-Fu, and 107 tests | DISCOVERED; local compatibility NOT VERIFIED |
| FreeCAD | Named in scientific-computing category examples; not listed in detailed tested-software table | HOLD — harness availability and maturity unverified |
| LibreOffice | Named in enterprise/office category examples and described as an upstream application dependency in some workflows; not listed in detailed tested-software table | HOLD — harness availability and maturity unverified |

The test counts above are upstream-reported figures, not independently reproduced by PUI89. They do not prove correctness for PUI89 tasks, Windows compatibility, or the user's installed application versions.

## 3. Architecture and cost implications

The upstream README describes two distinct paths:

1. **Use CLI-Hub:** install the `cli-anything-hub` Python package, inspect the registry, then install an individual harness.
2. **Generate a new harness:** use the CLI-Anything plugin with a supported AI coding agent, inspect the target application's source/codebase, generate a harness and install it into the local Python environment.

Important constraints:

- CLI-Hub is a package manager/registry client, not a substitute for the target desktop application.
- Some harnesses require the actual application installed locally.
- Harness generation requires a supported coding agent and a capable model; zero-cost model access is not guaranteed by the CLI-Anything project.
- Package installation may resolve transitive dependencies and may access package registries. This requires a separate dependency/provenance/origin/security review.
- Do not run `pip install`, `cli-hub install`, `npx`, plugin installation or generated commands until exact packages, versions, licences, dependencies and network behaviour have been screened and the founder explicitly approves the pilot.

## 4. PUI89 workflow mapping

| Workflow | First candidate | Second candidate | Boundary |
|---|---|---|---|
| Coconut Harvest AI mechanical CAD | FreeCAD (HOLD) | Blender (candidate) | Blender is for geometry/visualisation; dimensions and engineering constraints require independent CAD/metrology checks |
| Sentinel robot structure | FreeCAD (HOLD) | Blender (candidate) | No structural, kinematic, load or safety validation from a render |
| AI NOMAD enclosure/components | FreeCAD (HOLD) | Blender (candidate) | No material, impact, thermal or protection claims from a model/render |
| Shared AI Core research figures | GIMP (candidate) | Blender (candidate) | Preserve source data and image provenance; figures are not experimental evidence by themselves |
| BOMs, reports and worksheets | LibreOffice (HOLD) | — | Verify formulas, references, units, output rendering and file reopenability independently |

## 5. Next permitted step

The existing PUI89 preflight script is read-only and can discover executable paths. After the founder supplies its JSON report:

1. identify exact installed versions and actual executable paths;
2. inspect the exact CLI-Hub registry entries and package metadata without installing;
3. inspect package source, licence, maintainers, release history and dependency tree;
4. screen every dependency and non-media technology against PUI89's origin/control policy;
5. confirm local/offline operation and remove or block telemetry/network features where feasible;
6. present an exact install plan for explicit approval.

No installation, software launch, CAD generation, image editing, spreadsheet generation or product validation is authorized by this screen.

## 6. Evidence status

| Evidence item | Status |
|---|---|
| Upstream project discovered | DISCOVERED |
| Blender and GIMP harnesses identified in upstream README | DISCOVERED |
| FreeCAD/LibreOffice harness compatibility | NOT YET VERIFIED |
| Exact package licences and transitive dependencies | NOT YET VERIFIED |
| Non-China origin/control screening | NOT YET VERIFIED |
| Windows 11 compatibility | NOT YET VERIFIED |
| Zero-cost end-to-end operation | NOT YET VERIFIED |
| PUI89 local preflight | NOT YET RUN BY FOUNDER |
| Controlled pilot | NOT APPROVED |
| Product/research artifact validation | NOT PERFORMED |

**Decision:** proceed with read-only discovery only. Keep Blender/GIMP as conditional pilot candidates and FreeCAD/LibreOffice on HOLD until stronger upstream and local evidence is available.
