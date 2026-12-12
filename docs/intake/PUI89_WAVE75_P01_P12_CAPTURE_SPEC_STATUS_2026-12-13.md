# Wave 75 extension — P01–P12 capture specification

This addition closes the design gap between identifying missing datasets and actually collecting usable real-world data. It provides one operational capture/annotation specification and a machine-checked checklist row for every topic.

- Pilot target: 50 independent scenes/episodes per topic, where practical, across at least five conditions and three capture sessions/sites. This is a feasibility pilot target only, not a statistically powered training-set size or product-validation claim.
- All 12 topics remain `NOT_COLLECTED`; no synthetic or transfer-only data is relabelled as product-specific real data.
- The protocol defines capture modalities, expert ground truth, diversity axes, leakage-safe split groups, metrics, privacy and physical safety constraints, and D7/D8 exit gates.
- The checklist validator enforces exactly one row per P01–P12, correct product mapping, required specification fields and a fail-closed `NOT_COLLECTED` status.
- Source-ledger validator is tightened so provisional/sequence-unverified country declarations cannot be promoted to PASS. Conditional sources may remain documented as HOLD.

## Validation boundary
The validators are code and documentation changes only. They do not create datasets, grant licences, certify privacy, or authorize model training. No Actions run, no external files downloaded, no raw media committed, and no merge/deploy.
