# PUI89 asset intake and quarantine — controlled entry path

## Open intake path
1. Register an asset candidate with exact source, ownership/control, processing location, access method and evidence references.
2. Screen via `tools.training.asset_intake_gate.screen_asset_candidate`.
3. Only legally public or contributor-authorized files may enter quarantine. No login-wall bypass, scraping restrictions bypass, or unauthorized redistribution.
4. `tools.training.quarantine_intake.quarantine_local_file` copies a supplied file into a content-addressed, permission-restricted local quarantine, hashes it during copy and writes an intake sidecar. It never extracts archives or authorizes training.
5. Complete asset-level rights, commercial AI training, adaptation, privacy, annotation and origin/control/processing review.
6. Run the existing training manifest gate. Founder approval and the full real-data checklist remain mandatory before training.

## Decision meanings
- REJECT: prohibited China origin/control/processing or access-control bypass.
- HOLD: missing source/access/provenance evidence.
- CONDITIONAL: quarantine may be permitted, but training rights/review evidence remains incomplete.
- PASS: metadata screening passed; this is still not training authorization.

## Safety boundaries
- No network downloading is implemented. The caller must supply an authorized file already obtained lawfully.
- The quarantine utility is a local offline component, not a deployed secure binary quarantine service.
- No binary media or model weights are committed to Git.
- The utility does not unpack archives, run executables, decode media, or mark files TRAIN-READY.
- Real training remains closed until Founder/legal approval, file SHA-256, commercial rights, privacy, non-China source/beneficial owner/processing, annotation, grouped splits and zero-cost compute are all evidenced.
