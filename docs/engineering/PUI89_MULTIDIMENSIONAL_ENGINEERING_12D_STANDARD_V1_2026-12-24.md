# PUI89 Multi-Dimensional Engineering (MDE) — 12-Dimension Engineering Framework

**Version:** 1.0  
**Date:** 24 December 2026  
**Scope:** Exactly six active products and the canonical 12 research topics.  
**Status:** DOCUMENTED / PROPOSED STANDARD. This document is an engineering governance and coverage framework; it does not claim that CAD, simulations, tests, physical prototypes, certification or manufacturing validation have been completed.

## 1. Purpose and terminology

PUI89 adopts a multi-dimensional engineering framework so that product development is not limited to 3D geometry. The term **12D** is a PUI89 work-package taxonomy, not a claim that physical space has twelve dimensions or that 12D has a universal industry definition. Each D is a connected engineering viewpoint. Apply only the dimensions relevant to a product or research question; mark others NOT APPLICABLE with a reason rather than manufacturing unnecessary work.

The framework applies across the six existing products and twelve canonical research topics. It creates no product, topic, paper or separate project. Shared AI Core remains common infrastructure.

## 2. The 12 engineering dimensions

| Dimension | Engineering domain | Minimum deliverables / evidence |
|---|---|---|
| D1 — Geometry & Parameters | Dimensions, coordinates, primitives, tolerances and design variables | Parameter register, units, coordinate conventions, geometric constraints |
| D2 — Technical Definition | 2D drawings, interfaces, GD&T where appropriate, wiring and schematics | Controlled drawings, interface definitions, revision and datum references |
| D3 — 3D Spatial Design | CAD parts, assemblies, packaging, clearances and spatial relationships | Editable CAD source, assembly tree, mass properties and clash checks |
| D4 — Time & Motion | Animation, event sequences, trajectories, operating cycles and timing | Time-indexed states, sequence definitions, motion envelopes and timing metrics |
| D5 — Mechanics & Dynamics | Loads, contacts, vibration, stability, impact, fatigue and multibody behaviour | Declared physics model, boundary conditions, load cases and solver diagnostics |
| D6 — Materials, Thermal & Fluids | Material properties, heat transfer, cooling, airflow, water and fluid behaviour | Material/property provenance, thermal/CFD assumptions and sensitivity analysis |
| D7 — Electrical & Systems Integration | Power, electronics, sensors, actuators, communications and cross-domain interfaces | Schematics, power budget, signal/interface map and fault behaviour |
| D8 — AI, Robotics & Control | Perception, state estimation, planning, control, autonomy and edge inference | Model/task specification, deterministic fallback, metrics, uncertainty and compute profile |
| D9 — Environment & Human Interaction | Weather, terrain, dust, water, noise, lighting, accessibility and human factors | Environmental envelopes, interaction scenarios and usability/risk evidence |
| D10 — Manufacturing & Quality | BOM, DFM/DFA, tolerances, assembly, inspection, process and supplier constraints | Versioned BOM, drawings, process flow, inspection plan and traceability |
| D11 — Safety, Security & Reliability | Hazard analysis, fail-safe behaviour, cybersecurity, fault injection and reliability | Hazard log, threat model, safety requirements, fault tests and release gates |
| D12 — Lifecycle & Digital Thread | Commissioning, operations, maintenance, repair, updates, decommissioning and EOL | Lifecycle plan, service data model, maintenance intervals and end-of-life plan |

These are engineering coverage categories, not a mathematical dimensional hierarchy. D4–D12 can be more consequential than geometry for a particular product.

## 3. Shared free/open-source tool ecosystem

Prefer official, free/open-source releases and local/offline workflows. Tool inclusion is a candidate source, not automatic approval of every version, plugin, dependency, model or asset.

| Tool / source | Primary use | Candidate dimensions |
|---|---|---|
| Blender — https://www.blender.org/ | 3D scenes, animation, rendering, geometry and synthetic visual data | D1–D4, D8–D9 |
| BlenderProc — https://github.com/DLR-RM/BlenderProc | Procedural rendering, camera data and synthetic annotations from scene state | D3–D4, D8–D9 |
| FreeCAD — https://www.freecad.org/ | Parametric mechanical CAD, assemblies and technical drawings | D1–D3, D10 |
| KiCad — https://www.kicad.org/ | Electronic schematics and PCB design | D2, D7, D10 |
| OpenFOAM — https://www.openfoam.com/ | CFD, airflow and thermal/fluid simulation | D5–D6, D9 |
| Project Chrono — https://projectchrono.org/ | Multibody, vehicle, contact and dynamics simulation | D4–D5, D9 |
| Gazebo — https://gazebosim.org/ and ROS 2 — https://ros.org/ | Robotics environments, sensors, robot integration and simulation | D4–D5, D7–D9 |
| MuJoCo — https://mujoco.org/ | Contact-rich dynamics and control research | D4–D5, D8 |
| Open3D — https://www.open3d.org/ | 3D data processing, point clouds and geometry | D1, D3, D8 |
| OpenCV — https://opencv.org/ | Computer vision and image/video processing | D8–D9 |
| FFmpeg — https://ffmpeg.org/ | Video ingest, conversion and deterministic media handling | D4, D8–D9 |
| Kubric — https://github.com/google-research/kubric | Synthetic video and visual research data generation | D4, D8–D9 |

### Tool admission rules

1. Verify the exact release, license, commercial-use terms, dependencies, origin/control and maintenance status before adoption.
2. No paid edition, paid plugin, paid API, hosted GPU, metered cloud, purchase or subscription.
3. Prefer CPU/local/offline execution; scale scenes and solver fidelity to available hardware. Do not require GPU execution for the baseline.
4. Pin versions and record source URL, release/tag, license text or SPDX identifier, dependency lock, configuration and SHA-256 where practical.
5. A tool's open-source license does not grant rights to third-party models, CAD parts, textures, datasets or generated assets used with it.
6. If a tool cannot run on available hardware, document a lower-fidelity free alternative; do not silently substitute an unverified service.

## 4. Shared engineering workflow

**Requirements → D1/D2 definition → D3 CAD → D4–D9 simulation and intelligence → D10 manufacturing definition → D11 safety/reliability verification → D12 lifecycle.**

Workstreams may execute in parallel after interfaces and requirements are stable. Integrate through versioned contracts: units, coordinate frames, timestamps, schemas, component IDs, revision IDs, uncertainty and provenance.

Each work item records:
- product ID and canonical research topic ID (if applicable);
- requirement, owner/decision authority and acceptance criteria;
- CAD/source/tool versions, configurations, units and assumptions;
- input/output schemas, coordinate frames and timestamp conventions;
- dataset/media rights and provenance, including per-asset checks;
- run ID, random seed, logs, hashes and resource use;
- expected vs observed result, uncertainty, failure cases and limitations;
- evidence state and reviewer approval.

## 5. Research integrity and ground-truth policy

For all twelve research topics:
- Synthetic-first, zero-cost/local-first.
- No human annotation, expert-created labels, manual label correction, manual boxes/masks, pseudo-labels, clustering-derived labels or AI predictions as ground truth.
- Ground truth may come only from simulator state, known geometry/transforms, physics, independently defined measurements, calibration and versioned deterministic rules.
- Keep simulator oracle state out of model inputs; preserve it in a separate GT/audit channel.
- Use UNKNOWN / abstain when evidence is insufficient, unobservable, contradictory or outside declared validity.
- Separate synthetic GT from independently measured physical GT. Synthetic results do not establish real-world performance.
- Respect per-asset commercial AI/ML rights, provenance, privacy and PUI89 origin/control restrictions for non-media technology resources.

## 6. Required gates and status vocabulary

Evidence maturity: **PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED**. A state advances only with traceable evidence.

| Gate | Minimum exit evidence |
|---|---|
| G0 Scope | Canonical product/topic identity, requirements, boundaries and acceptance criteria |
| G1 Novelty / prior art | Claim-level literature and patent comparison; independent review where required. Current 12-topic G1 status remains HOLD unless separately cleared |
| G2 Research design | Approved protocol, GT authority, leakage controls, group splits, baselines, metrics and resource plan |
| G3 Rights / provenance | Exact source, license, commercial ML rights, privacy and origin/control checks |
| G4 Implementation | Reproducible code/configuration and versioned artifacts |
| G5 Test | Actual logs tied to a named revision; unit, integration, regression, robustness and fault tests as appropriate |
| G6 Validation | Independent evidence appropriate to claim, including physical tests where required |
| G7 Release / factory handoff | Approved drawings, BOM, process/inspection documents, risk file, service/lifecycle documentation and explicit human release approval |

Use **DOCUMENTED, IMPLEMENTED, TESTED, VALIDATED** only when evidence supports the label. A proposed design or generated file is not a test result. Do not claim Q1 readiness, novelty, certification, product readiness or factory acceptance without evidence.

## 7. Zero-cost execution and parallelization

Run the six product engineering tracks in parallel where dependencies permit, and the twelve research topics as independent topic workstreams. Shared schemas, simulators, test harnesses and evidence registries may be reused, but topic-specific GT, splits, metrics and scientific claims remain separate.

Priority order:
1. Resolve canonical scope and interfaces.
2. Complete free-tool and rights admission.
3. Build small deterministic vertical slices on CPU.
4. Run semantic/leakage/regression checks and retain logs.
5. Expand scenario coverage and multi-seed evaluation.
6. Compare baselines and ablations; report negative results.
7. Conduct independent and physical validation only when safe, resourced and instrumented.
8. Prepare product-specific manufacturing and lifecycle packages.

Do not use GitHub Actions, Codespaces, paid cloud or other metered services as an assumed execution path. Repository publication of this standard is not evidence that the engineering workstreams have run.

## 8. Product/topic coverage

The six product-specific profiles and the 12-topic matrix are companion documents in this directory. The canonical registry remains the sole authority for topic IDs, titles, scope, ground truth and exclusions.

## 9. Current status

| Item | Status |
|---|---|
| 12D framework and definitions | DOCUMENTED |
| Free/open-source candidate toolchain | DOCUMENTED; exact version/license admission required |
| Six product profiles | DOCUMENTED |
| Twelve topic mapping | DOCUMENTED |
| CAD/simulation execution | NOT YET VERIFIED |
| Training/benchmark results | NOT YET VERIFIED |
| Physical validation/certification | NOT YET VERIFIED |
| Manufacturing readiness | NOT YET VERIFIED |

**No performance, safety, novelty, Q1 acceptance or factory-readiness claim is made by this standard.**
