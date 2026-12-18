# AI NOMAD — Physical Camera Privacy and Cybersecurity Requirements

**Date:** 2026-12-18  
**Product:** AI NOMAD  
**Related canonical topic:** N02 — Privacy-Preserving Context-Aware Travel Environment Perception  
**Status:** PROPOSED — requirements documented in a draft; implementation and verification remain outstanding.

## 1. Owner-controlled physical camera disable and opaque sliding lens covers

- Fit every camera module with its own manually operated, opaque physical sliding lens cover; a cover on only one camera is insufficient for a multi-camera 360° system.
- The cover must have mechanically stable OPEN/CLOSED positions, resist unintended movement during drops and vibration, and make its physical state obvious to the owner.
- The cover must block the optical path when CLOSED. A software overlay, electronic blur, or disabled preview is not a physical privacy cover.
- Provide a clearly identifiable, manually operated physical camera-power switch in addition to the lens covers.
- The OFF position must electrically disconnect power from every camera sensor module, not merely hide the video preview or send a software command.
- The switch must be designed so software, firmware, remote commands, and network access cannot override the OFF state.
- Use a mechanically visible state indicator. The indicator must reflect the actual hardware power state, not only a software-reported state.
- Camera power must remain off after reboot, update, crash, or loss/restoration of network connectivity while the switch remains OFF.
- Re-enabling camera power must require deliberate physical action by the owner.
- Test for residual capture paths, including secondary cameras and any camera-equipped accessory.


## 2A. Owner-controlled wheel parking lock and anti-theft immobilization

- Provide a dedicated wheel-lock / parking-lock function to help prevent unauthorized rolling or removal while AI NOMAD is parked.
- Engage the mechanical wheel lock only after independent signals confirm the unit is stationary. A single possibly faulty speed estimate must not be sufficient; define a stationary-confirmation window and sensor-fault handling in the design specification.
- Add an independent movement interlock that prevents lock engagement or release while the unit is moving. Remote commands must never abruptly immobilize a moving unit.
- Require deliberate owner authorization for locking and unlocking. Provide a local physical release and a documented manual recovery method for battery depletion, controller failure, lost connectivity or emergency evacuation.
- Power loss or a controller crash must not cause an unexpected wheel lock while moving. Define and test safe state transitions for power loss in both moving and parked states.
- Detect and report attempted forced movement while parked, but distinguish a wheel-lock event from a verified theft event; avoid claiming theft prevention is guaranteed.
- Keep wheel-lock control isolated from camera privacy controls. Camera Privacy Mode must not silently disable the parking lock or safety alerts.
- If location sharing is offered, keep it separate from the wheel lock and require explicit owner consent; do not use remote location data alone to trigger immobilization.

### Wheel-lock verification tests

- Verify the lock cannot engage or release during motion, including sensor disagreement, delayed messages, reboot and network loss.
- Verify parking lock effectiveness on defined test surfaces and gradients, with payload limits stated.
- Verify local/manual release under depleted-battery and controller-failure scenarios.
- Verify no sudden wheel lock occurs during power interruption or firmware fault while moving.
- Record wear, contamination, water ingress, impact and repeated-cycle tests before making durability claims.

## 2. No unauthorized image or audio egress

- Default to no cloud upload, no remote live view, and no third-party image sharing.
- Do not include a remote camera activation feature.
- Keep image processing on-device where feasible. If a future feature requires data export, require a separate, explicit owner action and clearly disclose destination, purpose, data type, and duration.
- Provide a hardware or independently verifiable network-disable option for camera data paths where feasible.
- Deny outbound image/audio transfer by default using network allowlisting and least-privilege service permissions.
- Do not collect audio by default; provide a separate physical or explicit owner-controlled audio setting if audio functionality is ever introduced.
- Keep an owner-visible, tamper-evident audit record of permitted exports and security-relevant configuration changes, without logging sensitive image content.
- Verify that crash reports, diagnostics, backups, telemetry, and support bundles do not silently include image/audio data.

## 3. Cybersecurity baseline

- Secure boot and signed firmware updates; reject unsigned or downgraded firmware.
- Unique device credentials; no shared default passwords.
- Owner authentication for settings, stored recordings, and any authorized export.
- Encrypt stored data using modern, maintained cryptographic libraries and protect encryption keys in hardware where available.
- Minimize exposed services and ports; disable unused radios, interfaces, debug access, and development endpoints in production.
- Apply least privilege and isolate camera processing from storage, networking, and motor/control functions.
- Validate and authenticate software updates; provide a documented vulnerability-reporting and patch process.
- Rate-limit and log authentication failures; protect against brute-force access.
- Do not expose recordings through unauthenticated local APIs, companion apps, or network shares.
- Provide a secure factory-reset and owner data-erasure process.

## 4. Threat model and acceptance tests

Threats to assess include unauthorized remote activation, malware or compromised firmware, stolen device access, insecure companion-app pairing, malicious update packages, exposed debug interfaces, accidental data leakage through telemetry, and physical tampering with the camera switch.

Required tests before making security claims:
- Verify electrically that camera sensor power is absent in physical OFF state.
- Verify no camera frames can be acquired or transmitted while OFF.
- Inspect network traffic across boot, normal use, errors, updates, and diagnostics; confirm no image/audio egress by default.
- Attempt unauthorized camera activation through every software and network interface.
- Verify secure boot, signed-update rejection, credential handling, storage encryption, and access controls.
- Conduct an independent security assessment and penetration test before public claims of strong resistance to compromise.

## 5. Product claims and limits

Do not claim that AI NOMAD is “unhackable,” “impossible to penetrate,” or guarantees that images can never leave the device. State only specific, tested protections and their limits. Physical access, supply-chain compromise, implementation defects, and unknown vulnerabilities remain possible risks.

## 6. Evidence status

- Requirements: **PROPOSED / DOCUMENTED IN DRAFT**.
- Hardware switch and electrical camera cutoff: **NOT YET IMPLEMENTED**.
- No-egress network configuration: **NOT YET IMPLEMENTED**.
- Secure boot, encryption, authentication, and update controls: **NOT YET IMPLEMENTED**.
- Threat-model testing and independent penetration testing: **NOT YET TESTED**.
- Legal/privacy review: **NOT YET VERIFIED**.
- N02 research novelty and Q1 suitability: **HOLD**.

This document does not authorize hardware purchases, cloud services, data collection, deployment, or any claim of tested security.


## 7. Impact resistance and post-impact sensor integrity

### 7.1 Mechanical protection requirements
- Establish a product-level hazard analysis for foreseeable transport events: drops, corner/edge impacts, rolling vibration, compression, rough handling, wheel and handle loads, and environmental exposure.
- Design shell, frame, corners, wheel/handle mounts and closures as a coordinated load path. Consider replaceable corner guards and energy-absorbing internal mounts for cameras, compute, storage and sensor modules.
- Prevent battery puncture/crushing, connector disengagement, cable pinching, enclosure ingress and unintended activation of controls during impact. Battery safety requires a separate applicable-standard review before hardware selection.
- Protect sensor optical/acoustic paths from obstruction or displacement. Mechanical protection must not create untested camera blind spots or defeat physical privacy covers.
- Do not claim indestructibility, ballistic resistance, or guaranteed protection of the owner. Ordinary luggage impact resistance is a separate property from certified protective equipment.

### 7.2 Post-impact sensor-health gate
- Detect candidate impact events using available direct measurements (for example, accelerometer/gyroscope signals); define thresholds only after sensor characterization and hazard analysis.
- Following a qualifying impact, perform health checks for sensor power, communication, timestamp continuity, saturation/stuck values, calibration drift indicators, mounting displacement where measurable, and cross-sensor consistency.
- Track sensor-health state separately from the inferred environment/event state. A model prediction is not proof that a sensor remains calibrated or physically intact.
- If a sensor fails or confidence in its integrity is insufficient, mark its output **SENSOR_UNTRUSTED / UNKNOWN**, prevent it from silently contributing as trusted evidence, notify the owner, and require an appropriate inspection or recalibration before restoring affected functions.
- Preserve a minimal local diagnostic record (impact event, affected module, health-check result and time) without silently attaching image/audio data. Apply the existing privacy, retention and access-control requirements.
- Safety functions must enter a defined degraded mode when required sensing is unavailable; clearly communicate which alerts/perception capabilities are unavailable. Do not promise equivalent safety after camera/sensor disablement or damage.

### 7.3 Verification plan — not yet executed
- Define and justify test levels, payloads, orientations, impact surfaces, repetitions and environmental conditions from the product hazard analysis and applicable luggage/electrical/battery standards.
- Test representative face, edge and corner drops; rolling vibration; compression; wheel/handle loads; temperature and water/dust exposure as applicable.
- Before and after each test, inspect shell cracks, seams, closures, wheel/handle mounts, battery enclosure, wiring, connectors, camera alignment, privacy shutters and sensor mounts.
- Compare sensor calibration and measurements against traceable references before and after impact; verify fault detection, **SENSOR_UNTRUSTED / UNKNOWN** behavior, owner notification and safe degraded mode.
- Verify that a damaged or displaced camera cannot bypass its physical shutter or hardware power cutoff, and that impact does not cause unintended wheel locking.
- Record raw test data, equipment calibration, test configuration, failures and repairs. A test is PASS only against predeclared acceptance criteria; absent evidence remains NOT YET TESTED.

### 7.4 Evidence status
- Mechanical design and materials: **PROPOSED / NOT YET SELECTED**.
- Sensor isolation and mounting: **PROPOSED / NOT YET IMPLEMENTED**.
- Post-impact diagnostics and degraded-mode firmware: **NOT YET IMPLEMENTED**.
- Drop, vibration, compression and environmental tests: **NOT YET TESTED**.
- Independent durability or safety certification: **NOT YET VERIFIED**.
