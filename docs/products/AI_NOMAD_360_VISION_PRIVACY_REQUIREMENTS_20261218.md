# AI NOMAD 360° Vision — Privacy-by-Design Product Requirements

**Date:** 2026-12-18  
**Product:** AI NOMAD  
**Related canonical research topic:** N02 — Privacy-Preserving Context-Aware Travel Environment Perception  
**Status:** PROPOSED — product requirements only; not implemented, tested, or validated.

## 1. Purpose

Add privacy protection to the proposed luggage-mounted 360° vision and owner-safety alert system. The system should help the owner understand nearby hazards and relevant travel events without identifying, profiling, or unnecessarily retaining images of other people.

A 360° field of view is a design target, not a verified coverage claim. Camera blind spots, occlusion, stitching artifacts, low light, and motion blur must be measured.

## 2. Privacy principles

1. **Purpose limitation:** Process surrounding imagery only for owner-authorized safety alerts, luggage security, and explicitly enabled incident recording.
2. **No identity recognition:** Do not perform face recognition, person re-identification, biometric identification, or identity profiling.
3. **Data minimization:** Prefer transient on-device perception outputs (object class, direction, approximate distance, motion, and risk) over retaining raw video.
4. **Local-first processing:** Process video locally where feasible. No automatic cloud upload or remote streaming by default.
5. **Owner control:** Provide accessible camera pause/shutter controls, recording controls, and clear status indicators.
6. **Transparency:** Show a visible recording indicator when recording is active. Do not disguise camera operation.
7. **Security:** Encrypt stored footage and protect access with owner authentication. Do not expose recordings through an unauthenticated interface.
8. **Retention limits:** Use configurable short retention, event-based storage where possible, and owner-controlled deletion. Do not retain footage indefinitely by default.
9. **Privacy-aware output:** Avoid storing or displaying identifiable bystander details in alerts. Where feasible, blur faces and vehicle registration plates in retained footage without attempting to identify them.
10. **Legal compliance:** Before deployment, assess applicable privacy, surveillance, audio-recording, and data-protection laws in each operating jurisdiction.

## 3. Functional requirements

| ID | Requirement | Acceptance evidence |
|---|---|---|
| PRIV-01 | Camera pause/shutter control must stop image capture. | Verify capture stops when privacy control is enabled. |
| PRIV-02 | A clear indicator must show when video is being recorded. | Inspect indicator in every recording mode. |
| PRIV-03 | Raw video must remain local by default; cloud transfer requires explicit owner opt-in. | Network and storage audit. |
| PRIV-04 | Face recognition and person re-identification must be absent. | Model, dependency, and behavior audit. |
| PRIV-05 | Safety alerts should use non-identifying descriptions (e.g. “moving object approaching from rear”). | Scenario tests and output review. |
| PRIV-06 | Retained footage must be encrypted and access-controlled. | Storage and access-control tests. |
| PRIV-07 | Owner must be able to configure retention and delete recordings. | Functional deletion and retention tests. |
| PRIV-08 | Privacy zones or camera-off periods should be configurable. | Functional tests in configured zones/modes. |
| PRIV-09 | Audio recording must be off by default and separately opt-in, subject to local law. | Configuration and capture audit. |
| PRIV-10 | Bystander face/plate redaction should be applied to retained footage where technically feasible; raw originals should not be retained longer than necessary. | Redaction quality and residual-data tests. |
| PRIV-11 | System must indicate camera obstruction, unavailable views, and degraded visibility rather than imply full 360° awareness. | Occlusion and lens-failure tests. |
| PRIV-12 | Owner safety alerts must not claim a person is suspicious based solely on appearance, protected traits, or proximity. | Decision-rule and scenario audit. |

## 4. Safety and reliability boundaries

- The system is an alerting aid, not a security guard, emergency service, or guarantee of personal safety.
- A camera mounted on luggage may not share the owner's exact viewpoint and may be blocked by the owner's body, other luggage, crowds, or the environment.
- Risk alerts must communicate uncertainty and avoid asserting intent or criminal behavior.
- The owner remains responsible for decisions and should be directed toward safe exits or emergency services where appropriate.
- Recording and privacy controls must not obstruct emergency egress or create unsafe mechanical deployment behavior.

## 5. Research alignment — N02

Potential research question for screening:

**Can luggage-mounted panoramic perception estimate owner-relative collision and environmental risk while minimizing identifiable bystander information and explicitly accounting for occlusion and uncertainty?**

Possible measurable outcomes:
- collision-risk prediction performance and warning lead time;
- false-alert rate and missed-risk rate;
- performance under camera occlusion, low light, motion blur, and partial camera failure;
- privacy leakage or re-identification resistance of retained outputs;
- compute, latency, storage, and energy costs.

Synthetic ground truth may be generated from simulator geometry, object trajectories, and camera poses. AI predictions must not be used as ground truth. Human annotation and pseudo-labels are not permitted under PUI89's labeling policy. Synthetic results must be reported separately from any future physical-camera validation.

## 6. Evidence status and gates

- Requirements: **DOCUMENTED** when this file is reviewed and accepted; currently **PROPOSED**.
- Implementation: **NOT YET IMPLEMENTED**.
- Tests: **NOT YET TESTED**.
- Privacy/legal review: **NOT YET VERIFIED**.
- Physical 360° coverage and camera performance: **NOT YET VERIFIED**.
- Research novelty / Q1 suitability: **HOLD — requires primary-paper prior-art audit**.

This document does not authorize camera purchase, cloud services, data collection, deployment, or claims of tested privacy protection.


## 7. 360° wearer-relative area-risk assessment and five-level indicator

- Estimate risk by direction relative to the wearer, using only sensor sectors whose coverage and health are currently supported by evidence.
- A configurable scan radius is a design requirement; numerical range values remain TBD until validated for each sensor and environment.
- Keep sector-level risk outputs separate. Do not average a high-risk direction into a low overall score.
- Display five ordered evidence-based risk levels on the backpack light bar. The indicator is not a guarantee that a location is safe.
- Display **UNKNOWN** when evidence is insufficient, sensors are unhealthy, inputs conflict, or a sector is occluded/unobserved. Never convert missing evidence to green.
- Display confidence and last-update time where practical. When cameras are physically off, only non-camera evidence may be used; affected sectors must be UNKNOWN if remaining evidence is insufficient.
- Do not infer criminal intent or identify people. Alerts should describe observable hazards, direction, distance bands (if validated), and motion.

## 8. Emergency SOS signaling to compatible responders

- Provide an owner-controlled SOS path using a legally permitted and compatible communication provider/network, potentially LoRaWAN via a provisioned gateway, cellular service or a supported satellite SOS provider.
- Police, military, rescue services and public-safety centers are not assumed to monitor ordinary LoRa/LoRaWAN transmissions. Receiving requires a compatible service or formally authorized agency integration.
- Never transmit on restricted agency radio frequencies without explicit authorization and approved equipment.
- Share location only with explicit owner consent or a clearly reviewed lawful emergency policy. Minimize payload data and authenticate messages.
- Show transmission and receiver acknowledgement as separate states; “sent” must not be represented as “received” or “help dispatched.”
- Test loss of coverage, gateway failure, packet loss, stale location, spoofing, replay, low battery, acknowledgement timeout and recovery before claiming reliability.

## 9. Evidence status

- Risk indicator policy: **PROPOSED / DOCUMENTED**; UNKNOWN behavior is user-approved but not implemented.
- SOS radio hardware and end-to-end responder connection: **NOT YET SELECTED / IMPLEMENTED / TESTED**.
- Public-safety agency integration: **NOT ESTABLISHED**; formal authorization and compatible receiver required.
- 360° coverage, radius, risk thresholds and calibration: **NOT YET VERIFIED**.
