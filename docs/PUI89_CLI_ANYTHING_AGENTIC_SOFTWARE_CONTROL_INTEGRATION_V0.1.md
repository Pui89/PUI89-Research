# PUI89 CLI-Anything Agentic Software-Control Integration Plan v0.1

**Status:** DOCUMENTED — PROPOSED / SCREENING REQUIRED. No installation, software control, CAD artifact, render, document generation, benchmark or integration test is claimed.
**Date:** 20 December 2026
**Purpose:** Evaluate CLI-Anything as a deterministic, auditable command interface for AI-assisted work across selected PUI89 product and research workflows.
**Cost constraint:** Zero-cost only. No paid API, hosted inference, paid cloud/GPU, subscription or unapproved service.

## 1. Decision

PUI89 will evaluate CLI-Anything as a candidate software-control layer, not as an already approved or validated platform. The intended pattern is:

`AI agent → structured CLI command → target application → output artifact → independent verification`

This is an alternative to fragile screen-coordinate automation for operations that have a supported command interface. It does not guarantee 100% accuracy, full application coverage, deterministic output or safe operation. GUI interaction may still be required for unsupported workflows.

Official upstream project: https://github.com/HKUDS/CLI-Anything

## 2. Four PUI89 application areas

| PUI89 area | Intended use | Candidate applications | Expected artifacts |
|---|---|---|---|
| Coconut Harvest AI | Mechanical concept development, CAD parts and assembly studies | FreeCAD for parametric CAD; Blender for visualisation and rendering; LibreOffice for BOMs and engineering reports | Native CAD files, STEP exports where supported, renders, drawings, BOM and design notes |
| PUI89 Sentinel | Quadruped robot 3D structure, body/leg component concepts and assembly visualisation | FreeCAD for dimensioned parts and assemblies; Blender for robot geometry, scene visualisation and presentation | CAD parts/assemblies, neutral exports, robot renders and interface diagrams |
| AI NOMAD | Luggage enclosure, internal layout, protective-layer and component-space concepts | FreeCAD for dimensioned enclosure/components; Blender for appearance and spatial visualisation; LibreOffice for mass/BOM worksheets | Enclosure CAD, layout renders, component clearances, BOM and design records |
| Shared AI Core | Research figures, image assets, technical diagrams, tables and reproducible documentation | GIMP for image editing; Blender for 3D figures; LibreOffice for papers, spreadsheets and presentations | Figures, diagrams, charts, editable documents, tables and presentation files |

These are proposed workflow mappings. They do not establish product design approval, manufacturing readiness, material performance, engineering correctness or research validity. Shared AI Core remains common infrastructure, not a seventh product.

## 3. Candidate tool roles and boundaries

- **FreeCAD:** preferred candidate for dimension-driven mechanical CAD and editable engineering geometry. Validate command coverage, parametric editability, units, constraints, export integrity and reopenability.
- **Blender:** preferred candidate for 3D visualisation, scene construction, rendering and geometry workflows. A render is not a dimensionally verified CAD drawing.
- **GIMP:** candidate for image preparation and figure composition. Preserve originals; record transformations; do not alter evidence in ways that misrepresent source data.
- **LibreOffice:** candidate for editable text, spreadsheet and presentation generation. Verify formulas, references, tables, fonts and exported PDF output.

CLI-Anything is an integration/harness approach. Do not assume that every command, application version, operating system or advanced feature is supported. Confirm exact upstream support and generated harness behaviour before relying on it.

## 3.1 Upstream compatibility screen (20 December 2026)

The reviewed upstream README identifies tested/generated harnesses for **Blender** (`cli-anything-blender`) and **GIMP** (`cli-anything-gimp`). It mentions **FreeCAD** and **LibreOffice** in broader application categories, but does not list either in its detailed tested-software table. Upstream-reported test counts are not independent PUI89 verification.

| Application | Current PUI89 decision |
|---|---|
| Blender | Conditional pilot candidate; exact version, Windows compatibility, package/dependency provenance and functional behaviour remain unverified |
| GIMP | Conditional pilot candidate; exact version, Windows compatibility, package/dependency provenance and functional behaviour remain unverified |
| FreeCAD | HOLD; a working CLI-Anything harness for the intended version/workflow has not been established |
| LibreOffice | HOLD; a working CLI-Anything harness for the intended version/workflow has not been established |

CLI-Hub installation and harness generation are separate paths. Harness generation depends on a supported coding agent and capable model; the upstream project does not guarantee zero-cost model access. Package installation can download transitive dependencies and therefore requires explicit provenance, licence, origin/control, security and network screening before approval.

See [Upstream Compatibility Screen v0.2](PUI89_CLI_ANYTHING_UPSTREAM_COMPATIBILITY_SCREEN_V0.2.md) for the evidence snapshot and next gates.

## 4. Zero-cost and technology-origin gates

Before adoption, screen and record:

1. CLI-Anything source repository, exact commit/release, code licence and upstream maintenance status.
2. Each target application's licence and exact installed version.
3. Every generated harness, script, package and transitive dependency, including licence, provenance and non-China-origin/control eligibility under PUI89 policy.
4. Whether any workflow calls an external model, API, hosted service, telemetry endpoint or metered feature. Such calls are prohibited unless separately reviewed and explicitly approved; default is local/offline operation.
5. Runtime requirements and compatibility with existing hardware. No new hardware, paid GPU, paid cloud or purchase.
6. Security boundaries: least privilege, isolated working directory, no unrestricted shell, no automatic network access, no credential exposure and no destructive commands without explicit approval.
7. Commercial-use rights for any code, assets, templates, fonts or models used in product-facing outputs.

Open-source availability alone is not proof that all dependencies, model weights, assets or services satisfy PUI89 requirements.

## 5. Controlled pilot sequence

No installation or execution is authorised by this document. A later pilot requires a separate approval decision.

| Order | Pilot | Minimal proof | Pass criteria |
|---|---|---|---|
| 1 | LibreOffice | Generate a small test document and spreadsheet from fixed inputs | Files open; cell formulas recalculate; output content matches expected values; repeat run is traceable |
| 2 | Blender | Generate a simple known-geometry scene and render | Dimensions/scene parameters match specification; render completes; native project reopens |
| 3 | FreeCAD | Generate a simple dimensioned test part | Dimensions and units match; model tree is editable; STEP export reimports with geometry intact |
| 4 | GIMP | Apply a deterministic operation to a disposable test image | Source remains unchanged; output dimensions and pixel-level expected transformation are verified |

Use disposable synthetic test inputs only. Do not use confidential data, personal data, production files, live product designs or research ground truth in the initial pilot.

## 6. Verification and evidence requirements

Every operation must produce a run record containing:

- date/time, host OS, application version, CLI-Anything commit and harness version;
- exact command and non-secret arguments;
- input file SHA-256 and output file SHA-256;
- exit code, stdout/stderr and error state;
- expected versus observed result;
- independent artifact checks (reopen, dimensions, geometry, formulas, image properties or export re-import);
- operator approval for any overwrite, deletion, network access or external action.

A successful process exit code alone is insufficient. AI-generated geometry and documents require independent checks. Never report a design as validated merely because the application produced an output file.

## 7. Safety and execution policy

- Start with read-only inspection and disposable test files.
- Restrict file access to a dedicated pilot directory.
- Disable or block network access unless a separately approved step requires it.
- Never expose secrets, tokens, personal data or confidential files to an agent or generated harness.
- Require human confirmation before destructive edits, overwrites, exports to shared locations, external communication or physical-world actions.
- Keep source files immutable and write outputs to a separate directory.
- Preserve logs and failed runs; do not silently retry destructive operations.
- No automatic merging, deployment, purchasing, cloud provisioning or hardware actuation.

## 8. Adoption gates and current status

| Gate | Required evidence | Status |
|---|---|---|
| Discover | Upstream project identified | DOCUMENTED |
| Screen | Licence, origin/control, dependencies, support and security reviewed | NOT YET VERIFIED |
| Approve | Founder approval of exact versions, environment and pilot scope | NOT YET APPROVED |
| Install | Approved local installation with environment record | NOT IMPLEMENTED |
| Pilot | Four controlled application tests | NOT TESTED |
| Validate | Independent artifact verification and reproducibility review | NOT VALIDATED |
| Adopt | Explicit decision based on pilot evidence | NOT APPROVED |

## 9. Acceptance rule

CLI-Anything may be adopted only for the specific application operations that pass the zero-cost, provenance, security, repeatability and artifact-verification gates. A pass for one application does not approve the others. If a reliable supported CLI path is unavailable, retain a safe manual workflow rather than claiming complete automation.

**Current conclusion:** CLI-Anything is a promising candidate for PUI89's AI-to-software workflow. This document records the proposed application mapping and pilot protocol only; no software has been installed or operated and no product artifact has been created or validated.
