# H01 — Synthetic Privacy–Utility and Cross-Session Linkability Attack

**Recorded:** 2027-01-03  
**Canonical title:** Privacy-Preserving Identity-Free Occupancy Estimation  
**Execution status:** PASS_SYNTHETIC_ATTACK_EXECUTION_ONLY  
**Scientific gate:** HOLD  
**Evidence class:** SYNTHETIC_ONLY  
**Formal privacy guarantee:** NONE  
**Real-home validation:** NOT PERFORMED

## 1. Attack design

Ten deterministic seeds were run. Each seed generated 100 synthetic households, five sessions per household and 24 hourly bins per session (500 sessions and 12,000 household-hour observations per seed; 5,000 sessions and 120,000 hourly observations total).

Each household received a stable synthetic occupancy-routine profile. A session generated only identity-free motion, thermal and door-event channels. A threshold occupancy estimator used a weighted score from these channels. The privacy adversary received one reference session per household and attempted to link four later sessions to the correct reference among 100 candidates using minimum mean-squared distance between the 24-bin sensor-derived score sequences.

The synthetic household ID was retained only as the evaluation label for linkability; it was not supplied to the occupancy estimator or attacker features. Gaussian perturbation was applied to motion and thermal channels at sigma 0, 0.05, 0.10, 0.20, 0.30 and 0.50 to measure a synthetic privacy–utility trade-off.

Report file: `h01_privacy_linkability_report.json`  
SHA-256: `fc9b3d3e5a79a4a8d86b81930c65d0b1e5f0955c929318752ff5dd7e08478556`.

Source: `research_tools/h01_privacy_linkability_attack.py`  
Unit tests: `tests/test_h01_privacy_linkability_attack.py` — **3 passed** locally.

## 2. Privacy–utility results

| Added sensor noise sigma | Occupancy accuracy | Occupancy F1 | Cross-session linkability top-1 | Linkability top-5 |
|---:|---:|---:|---:|---:|
| 0.00 | 97.94% | 96.86% | 14.43% | 38.85% |
| 0.05 | 97.52% | 96.18% | 11.65% | 35.58% |
| 0.10 | 95.61% | 93.23% | 10.78% | 33.28% |
| 0.20 | 89.35% | 83.54% | 7.28% | 24.05% |
| 0.30 | 82.32% | 74.09% | 5.18% | 18.08% |
| 0.50 | 71.28% | 61.93% | 1.93% | 9.30% |

The random top-1 baseline is 1% (one correct household among 100 candidates); random top-5 is 5%. At zero added noise, routine-pattern linkability reached 14.43% top-1 and 38.85% top-5, materially above chance despite the absence of explicit identity features. At sigma 0.50, top-1 linkability fell to 1.93%, but occupancy accuracy also fell to 71.28%.

## 3. Interpretation

This experiment demonstrates a synthetic routine-pattern linkage risk: identity-free motion/thermal/door sequences can still carry stable cross-session behavioural signatures. Excluding face, voice and persistent identity fields does not by itself establish non-linkability.

The privacy-noise experiment shows a trade-off between occupancy utility and this particular linkability attack. It does **not** provide differential privacy, a formal privacy bound, protection against other adversaries, or a calibrated privacy mechanism. The noise values are arbitrary synthetic stress parameters.

## 4. Limitations and required next work

- Synthetic routines and nuisance patterns only; no real residents, households, homes or sensor recordings.
- Only one nearest-distance session-linkage attacker was evaluated; stronger metric learning, temporal alignment, household-layout and side-information attacks remain untested.
- The attacker uses the same 24-bin identity-free score sequence as the occupancy system; alternative representations and observation windows are not explored.
- No cross-household demographic, attribute-inference, occupancy-routine inference or membership-inference attacks were evaluated.
- No formal differential privacy mechanism, epsilon/delta accounting, or privacy composition analysis was implemented.
- The threshold occupancy estimator is a simple baseline; this report is not a full privacy-preserving model evaluation.

**H01 disposition: C — SCIENTIFIC HOLD.** The new attack closes part of the missing linkability analysis, but it is a synthetic demonstration only. Formal privacy claims, real-home adversarial testing and a validated privacy–utility frontier remain outstanding.