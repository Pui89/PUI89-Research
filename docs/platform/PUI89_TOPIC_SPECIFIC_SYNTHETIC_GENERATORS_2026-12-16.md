# PUI89 Topic-Specific Synthetic Generators — Current Implementation Contract

**Updated:** 20 December 2026  
**Canonical authority:** `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`  
**Source:** `src/pui89_core/topic_generators.py`  
**CLI:** `src/pui89_core/topic_cli.py`  
**Tests:** `tests/test_topic_generators.py` and `tests/test_topic_registry.py`  
**Status:** GENERATOR SOURCE PRESENT FOR ALL 12 TOPICS; TEST EXECUTION NOT YET VERIFIED.

## Portfolio coverage

| ID | Canonical target | Synthetic ground-truth source | Current source-level boundary |
|---|---|---|---|
| C01 | Four observable external-appearance groups | Generator appearance parameters and deterministic four-bin rules | Not biological maturity, internal quality, cultivar or harvest readiness |
| C02 | Occlusion-aware 3D target localization | Known 3D target geometry, calibrated pinhole projection, visibility and injected pixel noise | Simplified camera; no physical camera calibration or manipulation-safety claim |
| S01 | Robot-specific terrain traversability | Terrain geometry and declared robot limits | Simplified terrain thresholds; no universal or physical-safe label |
| S02 | Terrain-vibration vs robot-anomaly attribution | Separate simulator-known excitation components, noisy measurements and injected dropout | Simplified vibration model; not field-validated diagnosis |
| H01 | Identity-free occupancy state | Anonymous simulator occupancy state and identity-free noisy channels | No face/biometric/persistent identity data; privacy threat-model testing remains open |
| H02 | Multimodal home-hazard evidence state | Simulator hazard state, sensor-response thresholds, freshness and injected faults | Distinct hazard families are not false sensor conflicts; redundant-sensor conflict model remains open |
| N01 | Luggage handling-event reconstruction | Rigid-body event state, contact impulse and event-conditioned inertial measurements | Simplified event episodes; impact is not proof of damage |
| N02 | Cooling degradation and energy-aware control | Lumped thermal-RC simulator, injected cooling faults, transient healthy reference, fan energy and sensor faults | Uncalibrated thermal model; no product thermal-safety or physical-performance claim |
| V01 | Temporal road-hazard state | Latent road/water geometry and noisy camera/radar/wheel-speed observations | Simplified observation model; no wading or safe-crossing claim |
| V02 | Asynchronous multimodal vehicle-risk evidence | Latent hazard state, modality quality, source timestamps and injected faults | Simplified asynchronous fusion; advisory only, no steering/braking authority |
| M01 | Rider-view flood-hazard assessment | Latent water/road geometry and visibility-dependent camera measurement noise | UNKNOWN when reference/quality is insufficient; never authorizes riding |
| M02 | Two-wheel stability anomaly under sensor faults | Declared simplified two-wheel yaw dynamics and injected sensor faults | Not a validated vehicle model or riding-safety certification |

## Generate and validate locally

From the repository root, using Python 3.10+ and the standard library:

```bash
python -m pui89_core.topic_cli generate-all --count 100 --seed 89 --out artifacts/topic_synthetic
python -m pui89_core.topic_cli validate-all --input artifacts/topic_synthetic --seed 89
python -m pytest -q tests/test_topic_generators.py tests/test_topic_registry.py
```

The generator writes one JSONL dataset and SHA-256 manifest per topic. The validator checks topic identity, record integrity, explicit synthetic data class, ground-truth provenance, forbidden label fields and UNKNOWN/null consistency. Generation does not authorize training.

## Mandatory label and evidence rules

- No human annotation, expert-created labels, manual label correction, manual boxes/masks, AI pseudo-labels or clustering-derived labels.
- Permitted ground truth is limited to deterministic synthetic geometry, simulator states, physics, independently defined sensor measurements, calibrated geometry, versioned deterministic rules and traceable metadata.
- AI predictions are never ground truth. If a target is unobservable, calibration is inadequate or evidence conflicts, emit `UNKNOWN` with a null value.
- Keep synthetic ground truth, independent physical measurements and operational labels in separate evidence strata.
- Record generator version, seed, coordinate frames, units, calibration, assumptions, formula/rule version, provenance and SHA-256.
- Split by independent scene/object/episode/site/route, not adjacent frames. Lock test sets before model selection.

## Evidence status — do not overstate

The source and tests exist in the repository. The current batch records focused tests as added but not executed. Therefore:
- Generator source: **IMPLEMENTED IN SOURCE**.
- Test execution: **NOT YET VERIFIED**.
- Dataset rights approval: **NOT YET VERIFIED** for external assets; synthetic generator code is not a substitute for third-party asset rights.
- Model training: **NOT STARTED / NOT CLAIMED**.
- Novelty: **HOLD** pending topic-specific claim-level literature and patent review.
- Physical validation: **NOT STARTED / NOT CLAIMED**.

A passing software test would verify only the encoded software invariants. It would not establish simulator physical validity, real-world accuracy, scientific novelty, product safety or Q1 publication readiness.
