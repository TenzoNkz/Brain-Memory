# Project Profile — JE Cooler X

## Identity and migration state

- Successor product name: JE Cooler X.
- Successor repository: [TenzoNkz/JE-Cooler-X-NewRepo](https://github.com/TenzoNkz/JE-Cooler-X-NewRepo), branch main.
- Status: NATIVE KOTLIN/COMPOSE SUCCESSOR SOURCE VALIDATED; NON-PUBLISHING DEBUG APK VERIFIED; production cutover and official-App authorization NOT COMPLETE.
- Legacy source authority: [TenzoNkz/JEXFYZ-App](https://github.com/TenzoNkz/JEXFYZ-App), branch main, current inspected main `97d6b58fb9f36aea783f088933c9f5fd2161e463`, 369 recursive entries, truncated=false; Validation Only run `50717480116 / 156501843737` passed on this exact SHA. The repository remains read-only apart from the package-authorized governance pointer.
- Current successor main `cc252b20d5839a81efa36feee8532e98ddbdf29577adf41be36b9fed8e271e64` (127 recursive entries; complete) contains the native Kotlin/Compose successor. Exact source SHA `6564110e6eb80c523015d0e6eeff9123851e158a4ecd0d342b5e29f9c29e74e9` passed same-SHA Documentation and Android Source Validation; the non-publishing Debug task and artifact round-trip are COMPLETED. Exact run/job and APK evidence is recorded in the 2026-12-21 closeout below. Production cutover and official-App authorization remain NOT COMPLETE.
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


## Conversation and autonomous delivery model

Governing operating decision: [DEC-BRAIN-026](../decisions/DECISION_LOG.md). The JE Cooler X product family uses three separate conversations, each with its own complete starter, prompt counter, active checkpoint and transfer prompt:

- **Diskusi!** is planning and memory only: requirements, research, architecture decisions, change plans, CODE_WORK_PACKAGE / BUILD_APP_TASK design, acceptance criteria and durable handoff. It does not implement App/Firmware source, implementation tests or CI workflows, nor run builds.
- **Eksekusi Code Full!** owns the task's approved implementation scope. It must diagnose and repair source/test/workflow failures autonomously inside the package's exact paths and pre-authorized repair envelope, validate every new SHA and close with evidence. Routine in-scope failures do not go back to Diskusi.
- **Eksekusi Build App!** consumes the linked BUILD_APP_TASK after exact-SHA source validation, autonomously repairs App/build failures inside the declared repair envelope, revalidates each repair SHA and repeats fresh task triggers as required. It verifies package/application identity, version, signer where applicable, APK integrity, artifact download/round-trip and SHA-256. Default successor output is a verified Debug APK/artifact; production release needs a separately named approved release target and complete signing/publication gates.

Each lane must persist concise durable state to its owning GitHub repository before each assistant response and leave a read-back-verified closeout checkpoint. Record exact source/tree/commit SHAs, workflow run/job/step, test outcomes, artifact IDs/hashes, blockers and next action. Do not store transcripts, private reasoning or secrets. An execution task must include a pre-authorized repair envelope; continue independently through routine failures and stop only for a concrete external dependency, missing authority/permission, security or safety gate, or required scope expansion not covered by the task. Report such blockers directly to the owner rather than routing them back to Diskusi.

This is the target workflow for the successor product. Adoption in the legacy JEXFYZ-App repository requires its own inspected, bounded policy/prompt update. Parent Brain remains on its separate two-chat topology.


## Automatic Master Prompt behavior

Under [DEC-BRAIN-027](../decisions/DECISION_LOG.md), every ordinary owner message in the JE Cooler X conversation family is automatically compiled into a role-aware Master Prompt. No special prefix or prompt template is required from the owner. The compiler enriches the instruction from live JE repository state and this profile, preserves the requested intent, and includes exact scope, protected BLE/GATT/P1 and security constraints, repair envelope, acceptance evidence and GitHub closeout. Diskusi, Code Full and Build App each receive a different Master Prompt matching their role; no task silently changes lanes. Apply [MASTER_PROMPT_STANDARD.md](../../operations/MASTER_PROMPT_STANDARD.md). The full prompt is shown only when requested, when it is the deliverable, or for a paste-ready transfer.


## Parent unified migration execution result — 2026-12-12

## JE Cooler X successor — current Parent migration disposition — 2026-12-12

- Main: `51f5cb32546e9db9c516f732bbf7acd453096b6ae2a1be610d28825cc8d5b7c8`; complete recursive tree `035a8e2b8b3fcafce58f54c67fa10d58d2deebea2a8ee000de2e475b4878ab6a`, 48 entries.
- A native Kotlin/Compose/Gradle scaffold and initial BLE/P1/domain/storage source were committed. A complete file-by-file migration, exact-SHA validation and source/build acceptance were NOT achieved.
- Scope audit found two added source paths that are not in the Parent package's exact JE successor ADD list: `app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/DeviceStateReducer.kt` and `app/src/main/kotlin/com/horizontalzzz/jexfyz/domain/protocol/P1AckWaiters.kt`. This is a real allowlist conflict. No further JE successor writes were made after discovery. No DELETE/rollback was attempted because DELETE is not currently authorized either.
- Disposition: PARTIAL / BLOCKED BY SCOPE CONFLICT. The two exact files and the full compare are recorded as visible evidence; a successor package/owner authorization must resolve retention or removal before work resumes. No production identity, BLE-device runtime, official-App trust, OTA, Firmware, Release, signing or physical test is claimed.
- Security invariant: legacy `SYNC_READY`, BLE bonding/encryption and protocol-valid frames do not authenticate the official App. Trusted enrollment/backend/Firmware grant remains NOT IMPLEMENTED / BLOCKED.

## Current successor Debug delivery closeout — 2026-12-21

- Current Child main: `TenzoNkz/JE-Cooler-X-NewRepo` / `cc252b20d5839a81efa36feee8532e98ddbdf29577adf41be36b9fed8e271e64` (127 entries; complete).
- Validated native source SHA/tree: `6564110e6eb80c523015d0e6eeff9123851e158a4ecd0d342b5e29f9c29e74e9` / `b0016db335ac2a9576fb0cac534904dba593a0da8f6c935535cfe43cf5ec23c1`. Docs `50713100050 / 156487875355 / SUCCESS`; Source `50713099980 / 156487875110 / SUCCESS`; Debug `50713476208 / 156489080743 / SUCCESS`; final checkpoint Docs `50714253073 / 156491593516 / SUCCESS`.
- Debug APK: `com.horizontalzzz.jexfyz.debug`, 20,128,548 bytes, SHA-256 `6e1541060ee3d91f68a787660a953a88e9a11aeab8989f88b3a0685404764a2b`. Artifact `17401681727`; archive 19,569,370 bytes, SHA-256 `631a07016a12b125b8f65356e9d38b1ac59b9280bb7c63f11988cda536a2235f`; exact one-APK upload/download, hash and byte cmp PASS.
- Result: `JE-COOLER-X-ANDROID-DEBUG-001` COMPLETED — DEBUG_APK_ARTIFACT_VERIFIED. No Release/signing/publication, device install or official-App identity claim. Official-App identity remains NOT IMPLEMENTED / fail-closed. Legacy JEXFYZ-App remains read-only.
