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
