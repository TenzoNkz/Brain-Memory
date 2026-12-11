# Project Profile — JE Cooler X

## Identity and migration state

- Successor product name: JE Cooler X.
- Successor repository: [TenzoNkz/JE-Cooler-X-NewRepo](https://github.com/TenzoNkz/JE-Cooler-X-NewRepo), branch main.
- Status: OWNER-DECIDED SUCCESSOR TARGET — repository created; migration and onboarding NOT STARTED.
- Legacy source authority: [TenzoNkz/JEXFYZ-App](https://github.com/TenzoNkz/JEXFYZ-App), branch main, inspected at e0483cfb78fef252fff6e49b315c76a95b7174eb, 368 recursive entries, truncated=false.
- The successor repo currently contains only README.md. No Android project, Kotlin source, Compose UI, workflow, policy or migration inventory is present yet.
- Governing decision: [DEC-BRAIN-025](../decisions/DECISION_LOG.md).

## Owner-selected platform

Kotlin + Jetpack Compose for the Android application. This project-specific choice does not change Brain's global Flutter default for unrelated projects.

The Android Gradle project should live under app/ so the shared repository root contract remains intact. The exact Kotlin, Compose, Android Gradle Plugin, Gradle, JDK, SDK and dependency versions must be researched against current official stable releases and pinned together in a reproducible version catalog/wrapper before implementation. Do not select versions by floating latest ranges.

ESP32-C3 firmware remains a separate embedded C/C++ deliverable. Jetpack Compose is not the firmware language or runtime.

## Legacy system baseline — source-inspected

The predecessor repository combines the Flutter Android App, ESP32-C3 Firmware, tests, hardware/safety documentation, scripts and Actions workflows.

Key legacy capabilities and contracts to inventory and preserve where still required:

- BLE scanning, GATT connection lifecycle, bonding/encrypted write behavior, serialized P1 command writes, ACK waiters, session generation fencing, reconnect behavior and telemetry frame parsing.
- P1 commands and telemetry are a deployed wire contract. The old Flutter implementation includes pure protocol modules such as p1_command_contract.dart, p1_frame_decoder.dart and p1_telemetry_contract.dart; these are migration references, not Kotlin architecture to copy line-for-line.
- Dashboard control/state, Voltage/Peltier/Fan/RGB settings, adaptive mode behavior, notifications, floating/foreground monitor services, settings and persisted data must be catalogued against source and test evidence before reimplementation.
- The predecessor includes ESP32-C3 Firmware V7.3 at firmware/sketches/JEXFYZ-V7.3/JEXFYZ-V7.3.ino, source blob b891086129888ad79d7c510271dcca1c2c675187. This is source evidence only, not Arduino compile, BIN identity, installed firmware or physical acceptance.
- Existing signed release target is jexfyz-latest (Release ID 403010611 in the legacy project record). Do not modify the old release or signing identity as part of the new repository bootstrap.

## Security and compatibility gates

The legacy docs/interfaces/BLE_APP_AUTH.md explicitly records secure official-App-only command authorization as BLOCKED / NOT IMPLEMENTED. Bonded Just Works encryption and SYNC_READY are not proof of genuine App identity. The successor must not claim stronger command authorization until a compatible Firmware protocol, trusted enrollment/recovery backend, device-bound authorization and replay-resistant session challenge have been designed, tested and independently accepted.

The old Firmware/OTA policy and physical safety contracts remain protected. Do not weaken thermal/fault safe states, voltage/Peltier transition ordering, BLE/P1 framing, OTA recovery, signing or permission checks to simplify the Kotlin rewrite.

## Proposed successor architecture — planning baseline

- app/ — standalone Android Gradle project using Kotlin and Jetpack Compose.
- Presentation — Compose screens, reusable design system and UI state.
- Domain — typed device state, use cases and protocol-independent models.
- Data/transport — BLE/GATT adapter, P1 framing/command codec, ACK/session coordinator and repositories.
- Persistence — explicit migration plan for existing preferences/database; keep secrets in Android Keystore/approved encrypted storage, not plain preferences.
- Background behavior — service/notification/foreground work only where supported by Android policy and actual product requirements.
- Testing — pure Kotlin protocol tests with golden frames captured from the legacy contract, state/reducer tests, fake GATT transport tests, reconnect/ACK timeout tests, Compose UI tests and accessibility checks.
- Avoid copying Flutter files into the active Android source tree. Retain complete legacy content/history under a separately identified, immutable archive or linked history import.

## Migration phases

1. Inventory all tracked legacy paths, asset licenses, data schemas, Firebase/config references, Android package/signing identity and exact P1/Firmware contracts.
2. Create a file-by-file disposition map and import the legacy source/history without replacing the old repository.
3. Confirm the new product identity, applicationId, upgrade-versus-parallel-install path, signer compatibility, backend/Firebase ownership and release target.
4. Bootstrap the native Kotlin/Compose Android project and automated validation.
5. Reimplement the UI/state model and P1/BLE transport with contract and regression tests.
6. Verify device/Firmware compatibility and security gates on a separately authorized test path; run Debug APK/QC and only then consider release authorization.

## Open decisions / exclusions

- applicationId, display branding/version, upgrade-versus-parallel-install, signing continuity and Firebase/backend migration: WAITING_OWNER before any release.
- Secure App identity authorization: BLOCKED until its trusted backend and compatible Firmware design are approved and implemented.
- No production Release, new secrets, Firebase production deployment, Firmware rewrite, compile/flash, OTA, BLE hardware operation, device/serial/GPIO access or physical test is authorized by this profile.
- Old JEXFYZ-App remains the legacy source of truth until successor migration and cutover acceptance are complete.
