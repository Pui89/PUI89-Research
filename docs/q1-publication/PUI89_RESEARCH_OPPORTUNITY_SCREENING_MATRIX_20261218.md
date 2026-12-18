# Research Opportunity Screening Matrix

**Status:** IMPLEMENTED (code and template) / TESTED: NOT YET VERIFIED  
**Purpose:** Fast, repeatable triage of candidate research directions before substantial implementation.

## What it does

A dependency-free Python CLI reads a CSV of candidate research opportunities, checks ten scored dimensions (0–2 each), identifies missing evidence and hard blockers, calculates a transparent completeness-weighted score, and writes a ranked CSV report.

Dimensions:
1. Problem importance
2. Novelty evidence
3. Research-question clarity
4. Contribution distinctness
5. Synthetic-experiment feasibility
6. Dataset/model rights clearance
7. Baseline feasibility
8. Protocol readiness
9. Evidence access
10. Journal fit

## Safety against false novelty claims

The tool is a triage aid, not a novelty detector:
- Novelty status is always `NOT_ESTABLISHED`.
- Q1 status is always `NOT_ASSESSED`.
- A high score cannot override incomplete evidence.
- Novelty, contribution distinctness and rights clearance are hard gates.
- A score of 2 for novelty, contribution, rights or protocol requires a corresponding evidence reference.
- Even the best outcome is `PRIORITIZE_FOR_HUMAN_REVIEW`, never GO, NOVELTY PASS or Q1 READY.
- The person reviewing the evidence must verify full texts, closest-work distinctions and rights.

## Run locally (Python standard library only)

From the repository root:

```bash
python scripts/screen_research_opportunities.py --input docs/q1-publication/research_opportunity_candidates_template.csv --output artifacts/research_opportunity_screening.csv
```

Fill in the blank scores (0, 1 or 2) and evidence-reference columns in a copy of the template before screening. Do not use fabricated references. Scores:
- 0 = absent / not demonstrated
- 1 = partial / uncertain
- 2 = documented evidence supports the criterion

## Output decisions

- `INVALID_INPUT`: one or more scores are not integers 0–2.
- `HOLD_FOR_EVIDENCE`: required scores/evidence missing or any hard gate incomplete.
- `PRIORITIZE_FOR_HUMAN_REVIEW`: all required evidence fields and hard gates complete, and score at least 75%.
- `LOWER_PRIORITY_REVIEW`: evidence gates complete but score below 75%.

These are screening labels only. They do not establish research validity, novelty or journal quartile.

## N02 initial handling

The template contains canonical N02 title only. Scores and evidence are intentionally blank; do not pre-score N02 or convert its current Novelty HOLD into PASS. Populate only after reviewing the actual prior-art and evidence records.

## Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -p "test_opportunity_screening.py" -v
```

Tests are authored but have not been run as part of this implementation. No Actions are required.
