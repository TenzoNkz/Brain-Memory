# Project Profile — Logos FrostLink X

## Identity and migration state

- Successor product name: Logos FrostLink X.
- Successor repository: [TenzoNkz/Logos-FrostLink-X-NewRepo](https://github.com/TenzoNkz/Logos-FrostLink-X-NewRepo), branch main.
- Status: OFFLINE LOCAL SIMULATOR SOURCE VALIDATED; NON-PUBLISHING DEBUG APK VERIFIED; no production cutover or physical-device acceptance.
- Legacy source authority: [TenzoNkz/Logos-S10-App](https://github.com/TenzoNkz/Logos-S10-App), branch main, current inspected main `4b53d13cd3fa3bde9e03ba31f4bf9668df95577b`, 283 recursive entries, truncated=false; the live legacy repository and its Firmware/Build App tasks remain untouched.
- Current successor main `67c5eb636d1ca86836f79d2442dfe7a57f84fec78911085d7fd87b1d74686890` (104 recursive entries; complete) contains the offline SIM-only Kotlin/Compose successor. AndroidX refresh and Debug task 004 are COMPLETED on validated source SHA/tree `e33d43e200dd82b7ac97cc52fa6819c50403ff2384c6b5ca581caf32cb85ebb1` / `e9af4d8d591431089be88d7b9704164ccdfc5c39acba445aa929d831921a66a4`; catalog pins are Core KTX 1.20.0 and Activity Compose 1.13.1, with AGP 9.4.1, KGP 2.5.0 and Compose BOM 2026.12.00 unchanged. Docs 50756864325 / 156626466514 SUCCESS; Source 50756864362 / 156626466304 SUCCESS; Debug 50757412350 / 156628263136 SUCCESS. History import remains WAITING_OWNER_DECISION; no production cutover or physical-device acceptance is claimed.
- Governing decision: [DEC-BRAIN-025](../decisions/DECISION_LOG.md).

## Owner-selected platform

Kotlin + Jetpack Compose for the Android application. This project-specific choice does not change Brain's global Flutter default for unrelated projects.

The Android Gradle project should live under app/ so the shared repository root contract remains intact. Research and pin the Kotlin, Compose, Android Gradle Plugin, Gradle, JDK, SDK and dependency versions against official stable releases before the first implementation commit.

ESP32-S3 firmware and embedded TFT rendering remain separate C/C++ deliverables. Kotlin/Compose is not an ESP32 firmware language or runtime.

## Legacy product baseline — source-inspected

The predecessor Logos-S10-App contains a Flutter Android application, product/system requirements, hardware and power/thermal records, Firmware planning and a READY one-sketch bench task.

Important legacy facts that must retain their evidence labels:

- Owner-selected ESP32-S3 DevKitC-1 N16R8; exact module suffix (N16R8 versus N16R8V), vendor and PCB revision remain physically unverified.
- Owner-selected Peltier 12708 [12 V / 8 A]; exact manufacturer, variant and matching datasheet remain unverified.
- The logical wiring baseline records two displays: 2.8-inch SPI TFT (owner-reported ST7789, 240×320) with likely XPT2046 touch identified from a photo, and 1.8-inch SPI TFT (owner-reported ST7735, 128×160). Actual VCC/backlight ratings, 3V3 current margin, touch identity, physical continuity and shared-MISO tri-state behavior remain unverified.
- The owner-selected wiring reference is hardware/WIRING_FINAL_BASELINE.md in the legacy repo. It is a logical routing baseline, not an energization approval.
- The old App specification describes an offline local simulator only. It does not currently authorize BLE, Wi-Fi, USB, serial, GPIO, sensors, actuators or hardware control. SIM telemetry must never be presented as measured data.
- LOGOS-FW-TFT28-TOUCH-001 remains a live READY Child Code Work Package in the legacy repository for one 2.8-inch ST7789/likely-XPT2046 open-AP/local-OTA bench sketch. It is not a whole-product controller implementation and must not be duplicated, silently reassigned or treated as hardware verified.

## Proposed successor architecture — planning baseline

- app/ — standalone Android Gradle project using Kotlin and Jetpack Compose.
- Presentation — Compose design system, navigation, control/lighting/telemetry views and accessibility.
- Domain — typed system state, reducer/use cases, explicit interlock semantics and simulation models.
- Data — local repositories and, only after separate protocol approval, a transport adapter for the selected device link.
- Simulation — deterministic fake repositories/state for the initial app, visibly labelled SIM.
- Future device integration — isolated interfaces with no active BLE/Wi-Fi transport until the firmware protocol, device authorization, command/ACK semantics, telemetry schema and safety behavior are approved and tested.
- Testing — reducer/state-transition tests, display/view-model state tests, Compose UI tests, accessibility/contrast/target-size checks and simulator reproducibility tests.

Do not import the old Flutter package into the active Kotlin app tree. Preserve legacy source/history and migrate product requirements, assets, hardware records, datasheet provenance, safety limits and test evidence selectively into canonical documents.

## Migration phases

1. Inventory every tracked legacy path, asset/license, requirement, hardware identity, wiring record, safety constraint, app state transition and firmware/task record.
2. Preserve the complete legacy source/history and produce a file-by-file disposition map; keep the old repository unchanged.
3. Establish FrostLink X product identity, app ID, branding, display matrix, simulation requirements and explicit device-control boundary.
4. Bootstrap the native Kotlin/Compose app and exact-SHA validation/build workflow.
5. Rebuild the simulator UI/state model with deterministic tests and owner-reviewed UI acceptance.
6. Design and separately authorize the versioned firmware communication/security protocol before adding real device control.
7. Validate the Android build/artifact; release, firmware compile/flash and physical bench acceptance remain separate authorization/evidence gates.

## Open decisions / exclusions

- Final app ID, display branding/branding credit, versioning and parallel-install versus replacement behavior: WAITING_OWNER before release.
- BLE/Wi-Fi device protocol, App-device authorization, telemetry semantics, firmware control path and actuator state transitions: NOT APPROVED / NOT SPECIFIED.
- No firmware rewrite, compile/flash, open OTA deployment, BLE/Wi-Fi/serial/GPIO/device access, load energization, physical test, signing, production Release or publication is authorized by this profile.
- Old Logos-S10-App remains the legacy source of truth until successor migration and cutover acceptance are complete.


## Conversation and autonomous delivery model

Governing operating decision: [DEC-BRAIN-026](../decisions/DECISION_LOG.md). Logos FrostLink X uses three separate conversations, each with its own complete starter, prompt counter, active checkpoint and transfer prompt:

- **Diskusi!** is planning and memory only: requirements, research, architecture decisions, migration plans, CODE_WORK_PACKAGE / BUILD_APP_TASK design, safety requirements, acceptance criteria and durable handoff. It does not implement App/Firmware source, implementation tests or CI workflows, nor run builds.
- **Eksekusi Code Full!** owns the task's approved implementation scope. It autonomously diagnoses and repairs App/source/test/workflow failures inside the exact paths and pre-authorized repair envelope, runs required source validation, and persists every verified repair SHA. Routine in-scope failures do not go back to Diskusi. Any ESP32 firmware task must remain a separate embedded C/C++ work item with its own exact scope and hardware/safety gates.
- **Eksekusi Build App!** consumes the linked BUILD_APP_TASK after exact-SHA source validation, autonomously repairs Android App/Gradle/build failures inside the declared repair envelope, revalidates every new SHA and repeats fresh task triggers where required. It verifies application/package identity, version, APK integrity, artifact download/round-trip and SHA-256. Default successor output is a verified Debug APK/artifact; production release requires a separately named approved target and complete signing/publication gates.

Each lane must persist concise durable state to its owning GitHub repository before each assistant response and leave a read-back-verified closeout checkpoint. Record exact source/tree/commit SHAs, workflow run/job/step, test outcomes, artifact IDs/hashes, blockers and next action. Never store transcripts, private reasoning or secrets. An execution task must include a pre-authorized repair envelope; continue independently through routine failures and stop only for a concrete external dependency, missing authority/permission, security or safety gate, or required scope expansion not covered by the task. Report such blockers directly to the owner, not to Diskusi for routine triage.

FrostLink X starts in the existing decision's visibly SIM-labelled simulator mode. This conversation topology does not authorize BLE/Wi-Fi/device control, firmware flashing, power/load energization or physical testing. Adoption in the legacy Logos-S10-App repository requires its own inspected, bounded policy/prompt update. Parent Brain remains on its separate two-chat topology.


## Automatic Master Prompt behavior

Under [DEC-BRAIN-027](../decisions/DECISION_LOG.md), every ordinary owner message in the Logos FrostLink X conversation family is automatically compiled into a role-aware Master Prompt. No special prefix or prompt template is required from the owner. The compiler enriches the instruction from live LOGOS repository state and this profile, preserves the requested intent, and includes exact scope, simulation/device-control boundary, electrical/thermal/hydraulic safety constraints, repair envelope, acceptance evidence and GitHub closeout. Diskusi, Code Full and Build App each receive a different Master Prompt matching their role; no task silently changes lanes. Apply [MASTER_PROMPT_STANDARD.md](../../operations/MASTER_PROMPT_STANDARD.md). The full prompt is shown only when requested, when it is the deliverable, or for a paste-ready transfer.


## Parent unified migration execution result — 2026-12-12

## Logos FrostLink X successor — current Parent migration disposition — 2026-12-12

- Main: `e68db5facc6d8b55f520c469cab90a135f3bd18c6e3dd4d3d65b73e4e678c677`; complete recursive tree `aeba6a6ae457c750f801fc01ee48738c3597655604169d35591d74009688ae28`, 103 entries, `truncated=false`.
- Documentation Validation run `48848147897`, job `150206053409`, exact SHA `e68db5facc6d8b55f520c469cab90a135f3bd18c6e3dd4d3d65b73e4e678c677`: SUCCESS; repository contract tests, layout, Markdown links/fragments, tracked inventory and forbidden-artifact checks all passed.
- Android Source Validation run `48848147869`, job `150206053383`, same exact SHA: IN_PROGRESS at last GitHub read-back. JDK 17, SDK setup, Android 37.2/API 36 packages, official Gradle wrapper/distribution verification, lint, unit tests and Debug compilation are SUCCESS. Emulator creation remains IN_PROGRESS; Compose instrumentation has NOT RUN; terminal Source Validation result is NOT VERIFIED.
- The live history-import request remains BLOCKED: legacy LOGOS Git is SHA-1 (40-character IDs) and successor Git is SHA-256 (64-character IDs); direct cross-format fetch fails with mismatched algorithms. No snapshot, squash, rewrite or legacy mutation is authorized. Build App task `LOGOS-FROSTLINK-ANDROID-DEBUG-001` remains BLOCKED pending verified import and successful exact-SHA validation; no Debug APK artifact exists and no artifact is claimed.
- Disposition: NATIVE SCAFFOLD AND DOCUMENTATION VALIDATION VERIFIED; ANDROID SOURCE VALIDATION IN PROGRESS; HISTORY IMPORT BLOCKED; BUILD APP / APK NOT AUTHORIZED. The app remains an offline SIM-only simulator; no BLE, Wi-Fi, USB, serial, GPIO, sensors, actuators, Firmware, production Release, signing or physical acceptance is implemented or implied.

## Current successor Debug delivery closeout — 2026-12-21

- Current Child main: `TenzoNkz/Logos-FrostLink-X-NewRepo` / `57cd8409cd314a0cc1b663d36ddd96097feeaed2588dcf380621123f7accb12f` (104 entries; complete).
- Validated native source SHA/tree: `ac9c4bfefc3cc6ec15fd5d37bcb864fc2db9ccb043f338588a1e0bbd8f4309e8` / `22765fc55a683aad73b399394e95a66461799a418288006343286fb0f6e9a083`. Docs `50710279218 / 156479002731 / SUCCESS`; Source `50710279309 / 156479033956 / SUCCESS`; Debug `50710690920 / 156480245934 / SUCCESS`; final checkpoint Docs `50711615483 / 156483161830 / SUCCESS`.
- Debug APK: `com.horizon.logoss10ultra.debug`, 19,980,178 bytes, SHA-256 `7c88a035e7e27ad61948d188b1fd5a3c47a97922cff2fb4fd8d7a62f6f0e695d`. Artifact `17399608497`; archive 19,420,941 bytes, SHA-256 `8af5e821667cb63da852c60c1a0ff1fb35bbc7a7e556749c89b4547bd7ea11d6`; exact one-APK upload/download and byte cmp PASS.
- Result: `LOGOS-FROSTLINK-ANDROID-DEBUG-001` COMPLETED — DEBUG_APK_ARTIFACT_VERIFIED. App remains offline/local SIM-only; no BLE/Wi-Fi/Firmware/device/physical claim. Legacy history import remains WAITING_OWNER_DECISION; legacy Logos-S10-App and Firmware task remain unchanged.


## AndroidX dependency refresh and Debug-004 terminal closeout — 2026-12-21

- Current child main: `67c5eb636d1ca86836f79d2442dfe7a57f84fec78911085d7fd87b1d74686890`; recursive tree 104 entries; truncated=false.
- Completed Code Work Package: `LOGOS-FROSTLINK-DEPENDENCY-REFRESH-001`. Exact validated source SHA/tree: `e33d43e200dd82b7ac97cc52fa6819c50403ff2384c6b5ca581caf32cb85ebb1` / `e9af4d8d591431089be88d7b9704164ccdfc5c39acba445aa929d831921a66a4`.
- Dependency catalog: Core KTX 1.20.0 and Activity Compose 1.13.1. Retained AGP 9.4.1, Kotlin Gradle Plugin 2.5.0, Compose BOM 2026.12.00, Gradle 9.8.1 and JDK17. No Lifecycle or Coroutines dependency was added.
- Documentation Validation run/job: 50756864325 / 156626466514 / SUCCESS. Android Source Validation: 50756864362 / 156626466304 / SUCCESS, including API36 Compose instrumentation (not skipped), instrumentation report upload and emulator cleanup.
- Guarded non-publishing Debug task `LOGOS-FROSTLINK-ANDROID-DEBUG-004`: run/job 50757412350 / 156628263136 / SUCCESS. Application ID `com.horizon.logoss10ultra.debug`; exactly one APK, 20,013,134 bytes; SHA-256 `7f19891c397a2c69ba7d85ba1642a3ce58ef40a7fc0e97d1fc00e4a380397a86`.
- Artifact 17419176206 (`logos-frostlink-x-debug-apk-e33d43e200dd82b7ac97cc52fa6819c50403ff2384c6b5ca581caf32cb85ebb1`); archive 19,448,711 bytes; SHA-256 `f3464e98aed135e8d0c7354799e0503ab13c5549927171f5a37dae9e467ae16b`. Exact bounded visibility gate verified artifact ID/name/run/non-expired state; download by artifact ID yielded one APK; size/hash matched; byte-for-byte cmp SUCCESS.
- Tasks 002/003 and first task004 preflight remain immutable failed history; task 001 remains prior completed artifact history. Legacy history import remains WAITING_OWNER_DECISION; no import/rewrite. Product remains offline SIM-only, exactly Control and Lighting, no BLE/network/device/hardware. No Release, Firmware or physical operation.


 
## DEC-BRAIN-031 — repository-scoped Logos FrostLink X Agent

Logos-FrostLink-X-NewRepo has its own independent repository-bound Agent prompt/state/counter. One local Agent chat internally selects Diskusi, Code Full and Build App modes; it does not emulate legacy Logos-S10-App or other repository identities and does not create role-based Agent subchats. Preserve the Kotlin/Compose offline/local SIM-only scope, current completed Debug evidence, history-import WAITING_OWNER_DECISION and all BLE/network/device/Firmware/physical exclusions. The Parent Agent may operate here only for exact work delegated through one current READY Parent package. ChatGPT's existing three separate Child conversations and maximum-10 counters remain unchanged. Initial Agent state is CHAT_CREATED=false / NOT STARTED / 0 / NONE; no Agent chat is created by this adoption.
