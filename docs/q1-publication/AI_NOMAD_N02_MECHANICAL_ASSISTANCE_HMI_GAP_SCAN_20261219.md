# AI NOMAD N02 — Mechanical Assistance and Human–Machine Interaction Gap Scan

**Date:** 19 December 2026  
**Branch:** `feat/nomad-n02-mechanical-interaction-gap-scan-20261219`  
**Status:** DOCUMENTED / DISCOVERY SCREEN ONLY  
**Decision:** No replacement N02 title selected. No novelty PASS.

## 1. Purpose

This scan follows rejection of the structural-fatigue candidate. It examines three proposed research lanes for smart luggage:

1. adaptive physical assistance;
2. mechanical intelligence / interaction-state estimation;
3. human–machine interaction (HMI), including user intent, shared control and override.

The objective is to avoid adding another perception model or relabelling a known luggage function as a research contribution. This is a preliminary discovery screen, not a legal opinion, systematic review, official patent-register search or complete claim chart.

## 2. Executive decision

**Do not implement a new N02 model or simulator from these lanes yet.** The most obvious versions are already crowded:

- force-proportional powered assistance and constant-thrust control are directly disclosed in luggage patents;
- user-force-based assist mode switching and manual fallback are also disclosed;
- handle twisting/sliding gestures for steering and speed control are disclosed;
- human-intent inference, haptic communication and shared physical control are mature robotics research areas;
- luggage ergonomics and biomechanical load analysis have established literature.

Therefore, this scan does not designate a Novelty-PASS candidate. It records what to exclude and identifies a narrower question for further verification: **how an assistive luggage system can detect and safely resolve disagreement between user intent and autonomous assistance, while preserving immediate user override and predictable manual control under uncertain mechanical interaction.** This remains a hypothesis for screening only; shared-control literature means it is not presumed novel.

## 3. Closest luggage-specific patent disclosures

| ID | Public document | Relevant disclosure | Preliminary collision |
|---|---|---|---|
| P1 | CN110547575A — Intelligent power-assisted luggage case with constant thrust. https://patents.google.com/patent/CN110547575A/en | Handle pressure sensor measures human horizontal thrust; PID adjusts motor speed to maintain a target hand force; gyroscope detects slope and supports uphill/downhill assistance/braking. | VERY HIGH for force-proportional assistance and constant-effort control. |
| P2 | EP3598918A2 / EP3598918B1 — Smart luggage case and method for controlling assisting luggage. https://patents.google.com/patent/EP3598918B1/en | Detects power-wheel operating parameters before and after user-applied external force; compares states to control wheel motion; describes assist and non-assist/manual movement modes. | VERY HIGH for interaction-triggered mode changes and manual fallback. |
| P3 | US20190387851A1 — Smart luggage case and method for controlling assisting luggage. https://patents.google.com/patent/US20190387851A1/en | User force, wheel/motor state, handle manipulation and body posture used to control movement and steering; describes manual movement when power is off. | VERY HIGH for force/gesture-based steering and powered/manual modes. |
| P4 | EP3264933 — Motorized luggage. https://patents.google.com/patent/EP3264933 | Power assist activates based on user pull detected from wheel rotation or handle force; motor speed can match the user's pull. | VERY HIGH for pull-responsive motor assistance. |
| P5 | US20200187617A1 — Luggage article control handle. https://patents.google.com/patent/US20200187617A1/en | Sliding/twisting handle input and magnitude are sensed to control wheel direction and speed. | VERY HIGH for handle-gesture HMI. |
| P6 | US20070131462A1 — Motor control apparatus for pushed or pulled article. https://patents.google.com/patent/US20070131462A1/en | Handle force transducer controls motorized wheel speed; explicitly includes suitcase/luggage. | VERY HIGH for force-based power assistance. |
| P7 | US20190008249A1 — Motorized luggage. https://patents.google.com/patent/US20190008249A1/en | Motorized luggage with force-responsive speed and user-presence / wristband-related control. | HIGH for basic motorized luggage assistance. |

These records are public discovery sources. Their official legal status, family relationships, priority data and claim histories still require register verification.

## 4. Closest research literature

| ID | Work | Relevance | Implication |
|---|---|---|---|
| L1 | Jung, Haight & Hallbeck (2007), “Biomechanical and physiological analyses of a luggage-pulling task.” DOI: 10.2486/indhealth.45.756. https://pubmed.ncbi.nlm.nih.gov/18212470/ | Uses 3D kinematics, inverse dynamics, joint loads and physiological measures to study luggage pulling under handle, wheel, load and geometry variations. | Generic ergonomic load assessment is not new. |
| L2 | “A review on the usability of wheeled luggage” (2022). https://doi.org/10.1080/23311916.2022.2143038 | Reviews luggage handling, ergonomics, posture and asymmetric arm loading. | Broad usability/ergonomics framing is already covered. |
| L3 | Li et al. (2022), “A review on interaction control for contact robots through intent detection.” DOI: 10.1088/2516-1091/ac8193. https://iopscience.iop.org/article/10.1088/2516-1091/ac8193 | Reviews intent inference, haptic exchange, human–robot effort sharing and predictive assistance. | Generic intent-aware assistance and haptic interaction are established fields. |
| L4 | “Biosignal-Based Human–Machine Interfaces for Assistance and Rehabilitation: A Survey” (2021). https://www.mdpi.com/1424-8220/21/20/6863 | Surveys biosignal-based interfaces for assistive and robotic control. | Adding EMG/EEG or generic biosignal control is not a sufficient novelty claim. |
| L5 | “Assistive Robotics for Upper Limb Physical Rehabilitation: A Systematic Review and Future Prospects” (2024). https://link.springer.com/article/10.1186/s10033-024-01056-y | Reviews assist-as-needed, impedance control and adaptive assistance. | Generic adaptive assistance / impedance control is established. |
| L6 | “Tangible Collaboration: A Human-Centered Model for Sharing Control With an Actuated-Interface” (CHI 2022). https://www.youtube.com/watch?v=HgGZAGIlw6I | Studies adaptive shared control, non-verbal cues, and user acceptance/override in physical interfaces. | User override and communication of autonomous intent have prior art outside luggage. |

## 5. Element-level collision matrix

| Proposed idea | Screen result | Why |
|---|---|---|
| Assist motor proportional to handle force | REJECT AS NOVELTY CLAIM | P1, P3, P4, P6 |
| Maintain constant pulling force / constant thrust | REJECT AS NOVELTY CLAIM | P1 |
| Switch assist mode when user pushes/pulls | REJECT AS NOVELTY CLAIM | P2, P3 |
| Manual fallback when battery is exhausted | REJECT AS NOVELTY CLAIM | P2, P3 |
| Twist/slide handle to steer or control speed | REJECT AS NOVELTY CLAIM | P3, P5 |
| Generic intent recognition for physical assistance | REJECT AS NOVELTY CLAIM | L3–L6 |
| Generic impedance/admittance or assist-as-needed control | REJECT AS NOVELTY CLAIM | L3, L5 |
| Generic luggage ergonomics / pulling-force analysis | REJECT AS NOVELTY CLAIM | L1, L2 |
| Explicit detection and resolution of disagreement between user intent and autonomous assistance, with bounded override latency and manual-control transparency under uncertain handle/wheel mechanics | OPEN QUESTION ONLY | Potentially testable, but must be searched against shared-control, conflict-aware HRI, arbitration, passivity/safety and luggage-specific patent claims before any novelty decision. |

## 6. Narrow question to investigate next (not an approved topic)

**Screening question:** In a powered-assist luggage system, can a deterministic, uncertainty-aware interaction supervisor distinguish (a) intentional user command, (b) user resistance/override, and (c) ambiguous or conflicting handle/wheel interaction, and transition to a bounded, predictable assistance state without compromising manual controllability?

Possible measurable outcomes, if the question survives prior-art review:

- intent-conflict detection precision/recall in a declared simulator;
- override recognition latency;
- maximum unintended assistance impulse / force excursion;
- time to return to transparent manual mode;
- control discontinuity at mode transition;
- false override and missed override rates;
- robustness to handle-force bias, wheel slip, payload mass, slope and sensor dropout;
- explicit safe/unknown state when intent cannot be inferred.

This is not yet a scientific contribution. Similar mechanisms may exist in shared autonomy, physical HRI, impedance/passivity control, assistive device arbitration and motorized luggage patents.

## 7. Required next screening before any implementation

1. Search patent claims for conflict-aware assistance, user override, shared-control arbitration, passivity, force/torque limits and mode-transition control in powered carts, wheelchairs, exoskeletons, mobile robots and luggage.
2. Review full text and claims of P1–P7; verify official registers, families, priority dates, legal status and prosecution history.
3. Review L3–L6 and foundational shared-control / passivity / control-barrier literature; identify exact methods and evaluation protocols.
4. Define whether the contribution is a new formal safety property, a new identifiability result, or a new evaluation benchmark. A mere integration of known controllers is insufficient.
5. If no distinct claim survives, reject this lane and do not force an N02 replacement.

## 8. PUI89 governance and implementation status

- N01 remains unchanged.
- No N02 replacement title is approved by this document.
- No new model is added to any model registry.
- No perception model is added.
- No dataset is downloaded or approved.
- No generator, controller, simulator, firmware, training, experiment or physical validation is implemented.
- No safety certification, physical-world performance or Q1 readiness is claimed.
- This memo does not edit the canonical topic registry or reactivate a retired topic.

**Current result: DISCOVERED / SCREENED PRELIMINARILY — NO NOVELTY PASS.**
