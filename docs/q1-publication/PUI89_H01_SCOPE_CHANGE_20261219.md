# H01 Scope Change Record — AI HOME

**Date:** 19 December 2026  
**Status:** DOCUMENTED / IMPLEMENTED ON REVIEW BRANCH / NOT TESTED  
**Portfolio:** 11 active research topics across six products  
**Authority:** Canonical 11-Topic Research Registry

## Change

- **Former H01:** Privacy-Preserving Identity-Free Occupancy Estimation.
- **New H01:** Adaptive Household Activity and Appliance-State Estimation.
- **Thai title:** การประมาณสถานะกิจกรรมภายในบ้านและสถานะการทำงานของเครื่องใช้ไฟฟ้าแบบปรับตัวได้

The former H01 research scope is retired. The new H01 keeps the same topic ID and product ownership (AI HOME) but changes the research question and experimental targets. This is a recorded scope migration, not a new topic or an additional product.

## New research scope

Estimate a predefined set of observable household task/activity states and appliance operating states from temporally aligned observations. Quantify uncertainty when observations are occluded, stale, contradictory or affected by sensor faults.

### Automatic ground truth

Use only deterministic sources:
- Scripted simulator task/activity states and transition timestamps.
- Appliance finite-state-machine states and transition timestamps.
- Known scene geometry, object/appliance pose and visibility.
- Deterministic sensor outputs, calibration metadata and injected fault states.

No human annotation, manual label correction or pseudo-labels are permitted. Ambiguous states must be marked UNKNOWN.

### Boundaries

- H01 estimates defined activity/task and appliance operating states; it does not control appliances.
- H02 remains responsible for household hazard detection and evidence assessment.
- H01 does not claim intent recognition, health inference, long-term personal habit profiling, certified hazard detection, appliance fault diagnosis or real-home validation.

## Affected artifacts

- Canonical 11-topic registry.
- English and Thai research repository READMEs.
- 11-topic research protocol H01 section.
- English and Thai H01 collision-audit supersession notices.
- Shared AI Core H01 intake manifest, dataset map, evaluation contract, training-execution record and coverage matrix.
- English and Thai AI HOME website research-scope sections and research portfolio.

## Evidence and gates

- Topic identity/scope migration: DOCUMENTED on this review branch.
- Literature/claim-level novelty screening for the new H01 scope: HOLD / NOT YET SCREENED.
- Dataset rights and file-level admission: NOT APPROVED.
- Implementation, training, tests and validation: NOT YET VERIFIED.
- Website deployment: NOT DEPLOYED; review branch only.

The change does not imply that the new topic is novel, implemented, trained, tested or validated.
