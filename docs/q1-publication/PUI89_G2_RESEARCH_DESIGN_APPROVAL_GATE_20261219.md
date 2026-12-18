# PUI89 G2 — Research Design Approval Gate

**Status:** DOCUMENTED / IMPLEMENTED (gate checker and register); no topic is approved by this file.  
**Scope:** All 11 active topics in the canonical registry dated 17 December 2026.  
**Authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`.

## Purpose

G2 freezes a falsifiable, reproducible research design before substantial synthetic image/video generation, simulation campaigns, dataset production, model training or evaluation. G2 does not establish novelty; G1 must independently pass first.

## Hard approval rule

A topic is eligible for **G2 PASS** only when all conditions hold:

1. Its G1 decision is explicitly `PASS`, supported by traceable G1 evidence references.
2. Every required design field in `PUI89_G2_DESIGN_GATE_REGISTER_20261219.json` is completed with substantive content.
3. The approval record contains an identifiable reviewer, approval date, evidence references and a decision note.
4. The reviewer explicitly changes `g2_decision` to `PASS`.

Otherwise the result is **BLOCKED / HOLD**. Blank fields, `UNKNOWN`, `TBD`, placeholder text, missing evidence or a G1 decision other than PASS cannot satisfy the gate.

## Required design content

| Field | Minimum content |
|---|---|
| Research question | Specific, answerable question within canonical topic scope |
| Falsifiable hypothesis | Directional, measurable claim and falsification condition |
| Novelty boundary and claims | Exact G1-cleared claim; rejected/overlapping claims excluded |
| Simulation environment and toolchain | Simulator, version, operating assumptions and deterministic configuration |
| Independent variables and ranges | Parameters, units, ranges and controlled factors |
| Scenario matrix and coverage | Nominal, boundary, adverse, occlusion/fault cases as relevant; coverage rationale |
| Automatic ground truth | Simulator state, geometry, physics, sensor measurements or deterministic rules |
| Baselines and comparators | Reproducible non-learned and/or established method baselines |
| Metrics and thresholds | Primary metrics, units, aggregation, uncertainty and predeclared decision thresholds |
| Data splits and leakage controls | Scene/subject/environment separation, seed policy and leakage checks |
| Reproducibility | Code revision, configuration, seeds, software versions and hash/manifest plan |
| Resource and cost budget | Free/local tools, compute limits, runtime and storage estimate |
| Risks, limitations and falsification | Sim-to-real limits, failure cases, ethical/safety boundaries and stop criteria |

## Ground-truth and data policy

- No human annotation, manual label correction or pseudo-labels.
- Permitted GT sources: simulator states, geometry, physics, sensor measurements and deterministic rules.
- Model predictions are never ground truth. Unsupported labels remain `UNKNOWN`.
- Keep synthetic and physical ground truth separate.
- Synthetic results support claims only within the declared simulation envelope; they do not establish physical or field validation.
- All third-party assets, code, models and data remain subject to separate rights, provenance, privacy and security review.

## Gate sequence

`G1 Novelty PASS → G2 Design PASS → G3 Synthetic Data & Simulation → G4 Dataset Quality → G5 Model Implementation/Training → G6 Independent Testing/Validation`.

G1 HOLD/FAIL blocks G2 PASS. G2 HOLD blocks research-scale generation and training. A small engineering smoke test of a simulator may be conducted separately, but it must not be represented as approved research data or novelty evidence.

## Machine check

From repository root:

```bash
python research_tools/g2_design_gate.py --register docs/q1-publication/PUI89_G2_DESIGN_GATE_REGISTER_20261219.json --topic C01
python research_tools/g2_design_gate.py --register docs/q1-publication/PUI89_G2_DESIGN_GATE_REGISTER_20261219.json --all
python -m unittest discover -s tests -p "test_g2_design_gate.py" -v
```

The checker is read-only. It reports eligibility only; it does not edit decisions, approve a topic, launch a simulator, generate images/videos, download assets, train models or invoke GitHub Actions.

## Initial portfolio state

All 11 active topics are initialized as `G1 HOLD / G2 HOLD`. This reflects the current canonical registry and does not imply that any design has passed. The retired AI NOMAD second topic is excluded.
