# Wave 75 extension — P01–P12 capture specification

This change closes the design gap between identifying missing datasets and collecting product-relevant real-world data.

- Pilot target: 50 independent scenes/episodes per topic, where practical, across at least five conditions and three capture sessions/sites. This is a feasibility target only, not statistical sufficiency or product validation.
- All 12 topics remain `NOT_COLLECTED`; transfer and synthetic data are not relabelled as product-specific real data.
- Protocol defines capture modalities, expert ground truth, diversity axes, leakage-safe split groups, metrics, privacy/safety constraints and D7/D8 exit gates.
- Checklist validator enforces one row per P01–P12, correct product mapping, required fields and fail-closed `NOT_COLLECTED` status.
- Source-ledger validator now blocks PASS when country provenance is provisional or sequence-unverified. Conditional sources can remain documented as HOLD.

Validators and specifications do not create datasets, grant licences, certify privacy, or authorize training. No Actions run, no external files downloaded, no raw media committed, and no merge/deploy.
