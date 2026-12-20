# PUI89 6-product × 12-topic portfolio execution

## Architecture

The portfolio contains **72 product-topic workstreams**, but only **12 canonical research datasets**. Each topic has one owner product. The owner pair is the primary lane; the remaining five product pairings are adaptation-review candidates, not automatic transfers of scientific validity.

| Lane | Count | Rule |
|---|---:|---|
| Primary fast-track | 12 | Execute the canonical topic pipeline once for its owner product |
| Adaptation review | 60 | Hold until product-specific compatibility, sensor, operating-domain, safety and evidence requirements are approved |

The orchestrator reuses the existing 12-topic parallel generator and audit. It does not multiply each dataset into six copies or claim that an algorithm validated for one product works on another.

## Run

Plan the complete portfolio without generating data:

    python -m research_tools.run_portfolio_72_workstreams --output-dir runs/pui89_portfolio_72

Generate and audit the 12 canonical synthetic datasets in parallel, then create the 72-entry product-topic registry:

    python -m research_tools.run_portfolio_72_workstreams --generate-synthetic-data --workers 12 --count 1200 --seed 8901 --output-dir runs/pui89_portfolio_72

The generator's worker limit is 12 topics. This is real process-level CPU parallelism, not a claim of 72 concurrent physical-product implementations. Use a lower worker count if local memory or CPU is constrained.

Optional synthetic-only classical baseline (explicit opt-in; not physical validation):

    python -m research_tools.run_portfolio_72_workstreams --generate-synthetic-data --authorize-synthetic-baseline --workers 12 --count 1200 --seed 8901 --output-dir runs/pui89_portfolio_72

## Controls

- No human annotation, manual label correction or AI pseudo-labels.
- Unsupported ground truth remains UNKNOWN.
- Synthetic data only; file integrity and deterministic semantic audits do not establish simulator fidelity or real-world accuracy.
- Deep-learning training remains disabled. The classical synthetic baseline is separately opt-in and requires both generation and `--authorize-synthetic-baseline`.
- Adaptation workstreams remain on hold until separately approved.
- No paid API, cloud GPU, paid dataset, or GitHub Actions execution is required.
- Physical, safety, customer and Q1 publication validation are not claimed.

## Evidence states

PORTFOLIO_PLAN_ONLY_NOT_EXECUTED means only the 72-pair registry was written.

SYNTHETIC_DATA_AND_AUDIT_COMPLETED is emitted only when the existing 12-topic generator and its audit return success. It still does not mean models were trained or any physical product was validated.
