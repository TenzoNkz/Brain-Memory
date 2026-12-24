# Project Profile — JE Cooler X

## Identity and migration state

- Successor product name: JE Cooler X.
- Successor repository: [TenzoNkz/JE-Cooler-X-NewRepo](https://github.com/TenzoNkz/JE-Cooler-X-NewRepo), branch main.
- Status: FLUTTER SUCCESSOR SOURCE VALIDATED; NON-PUBLISHING DEBUG APK VERIFIED; production cutover and official-App authorization NOT COMPLETE.
- Legacy source authority: [TenzoNkz/JEXFYZ-App](https://github.com/TenzoNkz/JEXFYZ-App), branch main, current inspected main `97d6b58fb9f36aea783f088933c9f5fd2161e463`, 369 recursive entries, truncated=false; Validation Only run `50717480116 / 156501843737` passed on this exact SHA. The repository remains read-only apart from the package-authorized governance pointer.
- Current successor main `a7be995daa161ff51b4a0885cc04e1e08bd8866c391533a0fed81484577c869e` (127 recursive entries; complete) contains the native Kotlin/Compose successor. AndroidX refresh is COMPLETED on validated source SHA/tree `63102b3078c582667acb9498912ac7cc69dec23c2d28ec1a644027d909e485d7` / `0884055d2a2e4c4fc80e2c52311cd127734bd5958ddb25eebfe2692b8923e311`; catalog pins are Core KTX 1.20.0, Activity Compose 1.13.1, Lifecycle 2.11.1, Coroutines 1.11.0, with AGP 9.4.1, KGP 2.5.0 and Compose BOM 2026.12.00 unchanged. Docs 50755768443 / 156622889923 SUCCESS; Source 50755768514 / 156622955748 SUCCESS; Debug 50756255947 / 156624480567 SUCCESS. Task JE-COOLER-X-ANDROID-DEBUG-004 is COMPLETED; the 2026-12-21 terminal closeout below records the exact APK and artifact digests. Production cutover and official-App authorization remain NOT COMPLETE.
- Governing decision: [DEC-BRAIN-025](../decisions/DECISION_LOG.md).
- Current framework — Flutter, not Kotlin. The owner-directed Flutter reversion (`BRAIN-JE-LOGOS-FLUTTER-REVERSION-001`, reserved decision DEC-BRAIN-033) replaced the Compose successor with a Dart/Flutter App under `app/`; every Kotlin/Compose statement in this profile is historical evidence for tasks 001–004 only.
- Current Flutter evidence — main `3b28172fed631e5de5466746d0ce9cc3162984ae314ce2827001cc6335adb977`; source stage commit `7926c8c58375db066bb6406a372903a50802c76d95a687977ac71b05079a23f2`, tree `d5b7d631c3e77ffc3dd13efeef96baab40ae2a9f792fde245068c15c18b6c814`; Flutter 3.50.3 / Dart 3.14.3. Flutter Source Validation `50898432832 / 157112376099 / SUCCESS`; guarded Debug `50898937106 / 157114099947 / SUCCESS`; one APK `com.horizontalzzz.jexfyz.debug`, 178,421,947 bytes, SHA-256 `a719e79e03172922b7b710b4dd8d0b0d7b7ac55c0c88de59b63386d82f3a23ac`, artifact `17478674462 / je-cooler-x-debug-apk` (archive 98,931,813 bytes) re-downloaded and re-hashed independently. Code Work Package `JE-COOLER-X-FLUTTER-MIGRATION-001` IN_PROGRESS; Build App task `JE-COOLER-X-FLUTTER-DEBUG-001` COMPLETED — DEBUG_APK_ARTIFACT_VERIFIED.

## Platform — superseded selection

The earlier owner selection of Kotlin + Jetpack Compose is superseded. The owner directed a full return to Flutter, and the successor App is now Dart/Flutter under `app/` with the same package identity, P1 contract and product behaviour. This project-specific history does not change Brain's global Flutter default for unrelated projects.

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


## AndroidX dependency refresh and Debug-004 terminal closeout — 2026-12-21

- Current child main: `a7be995daa161ff51b4a0885cc04e1e08bd8866c391533a0fed81484577c869e`; recursive tree 127 entries; truncated=false.
- Completed Code Work Package: `JE-COOLER-X-DEPENDENCY-REFRESH-001`. Exact validated source SHA/tree: `63102b3078c582667acb9498912ac7cc69dec23c2d28ec1a644027d909e485d7` / `0884055d2a2e4c4fc80e2c52311cd127734bd5958ddb25eebfe2692b8923e311`.
- Dependency catalog: Core KTX 1.20.0, Activity Compose 1.13.1, Lifecycle 2.11.1, Coroutines 1.11.0. Retained AGP 9.4.1, Kotlin Gradle Plugin 2.5.0, Compose BOM 2026.12.00, Gradle 9.8.1, JDK17 and SDK contract.
- Documentation Validation run/job: 50755768443 / 156622889923 / SUCCESS. Android Source Validation: 50755768514 / 156622955748 / SUCCESS, including API35 Compose/local-storage instrumentation (not skipped), emulator boot and cleanup.
- Guarded non-publishing Debug task `JE-COOLER-X-ANDROID-DEBUG-004`: run/job 50756255947 / 156624480567 / SUCCESS. Application ID `com.horizontalzzz.jexfyz.debug`; exactly one APK, 20,210,660 bytes; SHA-256 `8d8c11a7f9ff1411122d5061f67d79dc0b283659280624b451e2bae73fec5e94`.
- Artifact 17419226715 (`je-cooler-x-debug-63102b3078c582667acb9498912ac7cc69dec23c2d28ec1a644027d909e485d7`); archive 19,649,968 bytes; SHA-256 `e61edb8f0382b0a6cb36fa87204bcd3624813d550a49c747ec24b641565bc0c2`. Exactly one APK downloaded, size/hash matched and byte-for-byte cmp SUCCESS.
- Tasks 002/003 remain immutable failures; task 001 remains prior completed artifact history. JE official-App identity remains NOT IMPLEMENTED / fail-closed. Legacy JEXFYZ-App remains read-only. No Release/signing/Firmware/device/physical action.


 
## DEC-BRAIN-031 — repository-scoped JE Cooler X Agent

JE-Cooler-X-NewRepo has its own independent repository-bound Agent prompt/state/counter. One local Agent chat internally selects Diskusi, Code Full and Build App modes; it does not emulate the legacy JEXFYZ repository or other Child identities and does not create role-based Agent subchats. Local task slots and native Kotlin/Compose source authority remain independent. Official-App identity remains NOT IMPLEMENTED / fail-closed; preserve BLE/P1 trust, security, signing, Release and physical-device gates. Parent execution may write here only under an exact live READY Parent package. ChatGPT's existing three separate Child chats and maximum-10 counters remain unchanged. Initial Agent state is CHAT_CREATED=false / NOT STARTED / 0 / NONE; no Agent chat is created by this adoption.


## Live successor baseline and pending Parent UI work order — 2026-12-23

The opening identity/migration bullets and older source snapshots above are historical and were not refreshed when the successor moved to Flutter. For current routing, use this live verified baseline:

- Successor `TenzoNkz/JE-Cooler-X-NewRepo` / `main`: HEAD `74ef6e041581591a391ea504473e3c0cdaaf34e81a32382e7acae5ffcc09a0f2`; recursive tree 386 entries, `truncated=false`.
- Current framework: Flutter 3.50.3 / Dart 3.14.3, under `app/`; Kotlin/Compose references describe completed historical tasks only.
- Last validated App-source commit: `83dbd82a8e7a168ad2f983778507a8795f04bf14114b711173ccddabc233c032`; Android Source Validation run `51283773754` SUCCESS and Documentation Validation run `51283773830` SUCCESS. Current `74ef6e0` is docs-only; Documentation Validation run `51287158602` SUCCESS.
- Latest published App release: v1.4.3 from source commit `83dbd82`; Release run `51285490405` SUCCESS, published (`isDraft=false`) with six assets. No new release is authorized by the current UI package.
- Current Parent work order: `BRAIN-JE-COOLER-X-INDICATOR-POPUP-001`, `READY_FOR_PARENT_EKSEKUSI`, in `brain/operations/PARENT_EXECUTION_PACKAGE.md`. It covers a V2 rework of all ten status glyph kinds and restoration of the Bluetooth modal on Home icon tap, with one dependent non-publishing Debug task. Parent Eksekusi must freshly re-fetch all targets and exact current task/workflow state before the first Child write.
- The Child status/checkpoint still contain stale task summary material from earlier native/Kotlin phases; do not treat those stale SHAs, paths, task IDs or artifacts as the current Flutter baseline. Preserve immutable history, and reconcile current task projection only within the exact Parent package allowlist.
- Legacy `TenzoNkz/JEXFYZ-App` remains read-only source/behavior authority. Official-App identity remains NOT IMPLEMENTED / fail-closed; P1/BLE trust, firmware authority and all hardware/physical-safety boundaries remain unchanged.
- Parent Diskusi preparation did not write the JE successor, alter its task slots, dispatch a workflow, build an APK, create an artifact, or publish/modify a Release.

## Indicator/popup work order — execution in progress — 2026-12-24

- Parent package `BRAIN-JE-COOLER-X-INDICATOR-POPUP-001` is consumed and IN_PROGRESS in the existing Parent Eksekusi chat (PROMPT 2/5); do not create a second executor/task. Code task `JE-COOLER-X-INDICATOR-REWORK-001`; Build task `JE-COOLER-X-INDICATOR-DEBUG-001`.
- Current successor main `0e7c7b5834f8e8be6ee43ad139be642a9334aa2b52fc751f275f4cbd53277fd3`, recursive tree 388 entries, `truncated=false`. Source implementation commit `8637fcb42f0f30b2a109f092474902b926d8b482d1119855eaca2f6d3ccd4ab9`; later `0e7c7b5` updates Child checkpoint/status only.
- Implemented behavior: Home Bluetooth opens modal in both connected/disconnected states; connected state displays the current device name/status without a scan and exposes explicit Disconnect; disconnected scan and permission flow remains under the single existing BLE owner. Existing ten-kind icon system/goldens were preserved; this increment does not yet implement a V2 icon redesign.
- Source validation on `8637fcb4`: run `51371771552` / job `158718244609` FAILED only at `Dart format verification`; three files need formatting (`app/lib/connection_sheet.dart`, `app/lib/dashboard_home_tab.dart`, `app/test/widget_test.dart`). Analyzer, widget/unit/accessibility tests and final whitespace/layout steps were skipped. Docs on `8637fcb4`: `51371771478 / 158718243733` SUCCESS. Docs on latest `0e7c7b5`: `51372520300 / 158720860714` SUCCESS. Debug `51372143603 / 158719647353` SKIPPED; no APK/artifact.
- Existing Parent Eksekusi must apply pinned formatter to those exact three files, commit the exact task marker, rerun Docs + Android Source Validation on the same final SHA, then complete the one non-publishing Debug APK and artifact verification only if both gates pass. All old workflow events remain immutable; no blind retries.
- Deliverable remains one installable, non-publishing Debug APK. This package does not authorize production Release/signing/AAB/store publication, Firmware, OTA, BLE hardware, device, GPIO, serial/USB or physical operations. No APK exists yet; owner device acceptance remains a separate gate.

## Scope completion gate — icon V2 is still open — 2026-12-24

The Bluetooth popup behavior is implemented and committed, but the currently active Child increment explicitly preserved the existing ten-kind glyph geometry/motion/goldens. That does not complete the owner's requested total rework of all status indicators. Keep Parent package `BRAIN-JE-COOLER-X-INDICATOR-POPUP-001` and Code task `JE-COOLER-X-INDICATOR-REWORK-001` IN_PROGRESS until the actual icon V2 changes are implemented and tested.

After icon V2, the existing Parent Eksekusi must format every Dart source/test path changed by the complete task; expand the current formatter workflow check only after a separate exact DEC-BRAIN-028 amendment for newly listed files. Then validate Docs and Android Source on one exact SHA and complete only the one non-publishing Debug APK. The app is not ready yet; no APK/artifact exists for this task.