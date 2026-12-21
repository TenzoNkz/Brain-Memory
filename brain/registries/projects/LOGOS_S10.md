# Project Profile — LOGOS S10

## Identity

- Canonical repository: [TenzoNkz/Logos-S10-App](https://github.com/TenzoNkz/Logos-S10-App)
- Canonical branch: main
- Project: Peltier-based watercooling system.
- Ecosystem role: apply reusable JE repository discipline while retaining an independent DIY hardware, electrical, thermal, hydraulic, firmware and application design.

## Owner-selected hardware baseline

The project README identifies these as owner-selected, not fully verified:
- Controller: ESP32-S3 DevKitC-1 N16R8. Exact module suffix and PCB revision remain pending physical verification.
- Thermoelectric module: Peltier 12708 [12 V / 8 A]. Exact manufacturer, full variant and matching datasheet remain pending verification.

The exact component identities, datasheets, PSU, TEC driver, wiring, fusing, pump, heat exchanger, fans, coolant, sensors, protection topology, pinout and thermal envelope remain governed by the local LOGOS component, power, pinout and safety records. Never infer approval from a product title or owner-selected part label.

## Reusable process capabilities observed

The LOGOS README and Repository Guide explicitly identify JE X FYZ as the primary reusable reference for repository governance, status lifecycle, document ownership, bounded task dispatch, recovery, risk-adaptive review, validation and inventory discipline.

LOGOS local documentation adapts those patterns through:
- project-specific requirements and traceability;
- a hardware component register, power tree and pinout register;
- architecture, power/thermal design and safety/risk documents;
- research, decision, inspection and validation records;
- repository validation scripts and GitHub Actions;
- a local skills catalogue and canonical/mirror conventions.

The inspected SKILLS_INDEX.md snapshot lists nine LOGOS-focused workflows.

## Pre-adoption application and physical-operation snapshot — superseded by verified adoption below

The inspected active checkpoint describes LOGOS-APP-001 as a standalone native Android UI simulator using Kotlin and Jetpack Compose. It is a local preview, not a hardware-connected controller; BLE, Wi-Fi, USB, serial, sensors, GPIO and actuator integration are excluded from that task.

The pre-adoption 2026-11-30 00_WORK_STATUS.md snapshot (superseded after Brain adoption) reported:
- WORKSPACE: DISKUSI;
- session completed, work waiting for owner;
- LOGOS-APP-001 remains the sole CODE_WORK_PACKAGE marked READY_FOR_EXECUTION_COMMAND;
- BUILD_APP_TASK remains NONE;
- app source, APK, firmware build, hardware connection, flashing and physical operation have not been performed in that interaction;
- latest substantive documentation commit recorded there: f8d8fc30eea6308bd945e20b8bdfcb5e2c6c7d09;
- Documentation Validation for the command-name change was NOT RUN.

These are pre-adoption repository snapshots, not current task authorization. BRAIN-SHARED-001 subsequently changed LOGOS-APP-001 to DRAFT / WAITING FOR APP TEMPLATE DISCUSSION and set the unified EXECUTION_TASK slot to NONE. Re-fetch the live checkpoint before any execution decision.

## Safety and evidence principles

- Do not drive Peltier, pump or fan loads directly from ESP32 GPIO.
- Do not approve the power path, TEC voltage, current, driver, pump arrangement or GPIO allocation from generic product labels or unverified assumptions.
- Keep hot-side heat rejection, coolant circulation, sensor validity, independent protection, safe output defaults and condensation control in the engineering review.
- Owner-operated ArduinoDroid flashing is distinct from source implementation and requires its own explicit authorization.
- A simulator or successful documentation check does not demonstrate physical thermal/electrical safety.

## Key local references

- [README](https://github.com/TenzoNkz/Logos-S10-App/blob/main/README.md)
- [MASTER_PROMPT](https://github.com/TenzoNkz/Logos-S10-App/blob/main/MASTER_PROMPT.md)
- [REPOSITORY_GUIDE](https://github.com/TenzoNkz/Logos-S10-App/blob/main/REPOSITORY_GUIDE.md)
- [MEMORY_INDEX](https://github.com/TenzoNkz/Logos-S10-App/blob/main/MEMORY_INDEX.md)
- [SKILLS_INDEX](https://github.com/TenzoNkz/Logos-S10-App/blob/main/SKILLS_INDEX.md)


## Global Brain adoption target

LOGOS S10 must inherit the mature, reusable JE repository capabilities through the global Brain:
- repository forensics and exact-HEAD/tree discipline;
- bounded task/checkpoint/status lifecycle;
- canonical memory ownership, current-state/handover separation and retention hygiene;
- risk-adaptive review and fail-closed quality gates;
- evidence classification, exact-SHA validation and full-diff/read-back discipline;
- reusable code review, documentation governance, technical research and GitHub Actions triage;
- cross-repository bug impact assessment and tool/plugin compatibility evaluation.

LOGOS already has local equivalents for several shared skills. Keep those LOGOS definitions and strengthen them with the Brain/JE reference; do not replace ESP32-S3, Peltier, power/thermal, coolant, condensation, GPIO and ArduinoDroid safeguards. The native Kotlin/Jetpack Compose App and embedded Firmware requirements remain LOGOS-specific. Do not import JE Flutter code, ESP32-C3 code, BLE/P1 protocol, OTA contracts, pin maps, electrical design or product UI.


## Verified initial Brain adoption — 2026-11-30

- Adopted Brain policy revision: `a4a96884bec9964010686cbc16d87afaac218c7e`, pinned in the repository's `BRAIN_MEMORY.md`.
- Final body commit: `a6067125a9495eef0bf5e426d8bb19146bfecd5a`.
- Exact-SHA Documentation Validation: run `46310288786`, job `141494908126`, SUCCESS; 12/12 checker tests, 70 Markdown files and 76 tracked inventory files passed.
- LOGOS now uses one conversation with Diskusi! and Eksekusi!, one unified execution task slot and a shared JE-to-LOGOS skill crosswalk. Nine LOGOS-focused skills and all LOGOS hardware/safety records remain local.
- `LOGOS-APP-001` remains DRAFT / WAITING FOR APP TEMPLATE DISCUSSION; the active `EXECUTION_TASK` slot is NONE.
- No App/Firmware source, App Template implementation, build, flashing or physical operation was performed by this adoption.

## Current Child framework and execution profile — 2026-11-30

The live LOGOS S10 repository has owner-approved Flutter as its Android companion-App framework. Its canonical `app/README.md` specifies Flutter 3.50.1, Dart 3.14.0 and standalone `material_ui` 1.11.1. Its live `CHAT_TRANSFER.md` has `BUILD_APP_TASK = READY_FOR_BUILD_COMMAND — LOGOS-FLUTTER-001` and `CODE_WORK_PACKAGE = NONE`. The Flutter task remains reserved for the separate Child Build App conversation; this Parent policy adoption does not consume or authorize it.

The earlier Kotlin/Jetpack Compose statements in this profile are historical pre-decision snapshots and are superseded by the owner-approved Flutter specification/task. They are retained as chronology, not current architecture. The legacy Kotlin/Compose source is a migration input only and is not the target stack. No Flutter implementation, dependencies, lockfile, Android runner, build or APK has been verified by this Brain policy change.

LOGOS retains its local ESP32-S3, Peltier, electrical/power/thermal/hydraulic, coolant, condensation, GPIO, ArduinoDroid and physical-safety authority. The global Flutter default changes no Firmware or hardware requirement.

## DEC-BRAIN-017 shared-team adoption — 2026-12-03

LOGOS adopts the Parent-led shared-team contract. All Child roles read the complete repository. Diskusi writes decision/checkpoint/status/memory and approved task-packet records only; Code Full implements exact CODE_WORK_PACKAGE scope; Build App executes BUILD_APP_TASK and repairs minimum build blockers only within exact task REPAIR_ALLOWLIST paths/operations, default maximum three cycles. A Parent READY package is the single authorization for its exact named LOGOS paths; no duplicate Child approval is required.

The LOGOS ESP32-S3, Peltier, power, thermal, hydraulic, coolant, condensation, GPIO, ArduinoDroid, firmware and physical-safety controls remain local and binding. No high-impact or physical action is implied.

## DEC-BRAIN-019 current Parent-led reset

Parent Diskusi is global discussion authority and Parent Eksekusi is the Parent-as-team executor for exact named LOGOS paths in a READY Parent package. Parent Eksekusi may execute the LOGOS Code Full and App build/QC/artifact phases when the package explicitly names their source provenance, workflow, gates and repair scope. The Child-local Build App lane remains available for work outside the Parent package and may make only minimum task-scoped repairs described by WRITE_OBJECTIVE/WRITE_SCOPE; no folder wildcard. This reset supersedes LOGOS task 003 and clears both current Child slots to NONE while preserving completed regression and Source Validation evidence. Exact commits and validations are added after Child closeout.

## DEC-BRAIN-021 — verified Child App delivery adoption — 2026-12-06

Parent-authorized lifecycle adoption is complete at LOGOS main fe108cd35003c4ce2c38977884bdbca43a57ad20 (279-entry complete tree). Source Validation succeeded on implementation commit 585e38054d376a041055c3c308b493e260e2d6e3, run 47576846232 / job 145852010789. Documentation Validation succeeded after an assertion-only test correction on 9480b9c756f109a7a4e084cce717bf14ca5b0baf, run 47576952877 / job 145852352810 (64 repository tests, Markdown links and 174-file inventory all passed); final checkpoint/status commit fe108cd35003c4ce2c38977884bdbca43a57ad20 also passed Documentation Validation, run 47577107679 / job 145852855537. The ordinary-push Build App workflow run 47576846205 / job 145852010406 executed only its no-op step; all checkout, Android, APK and artifact steps were SKIPPED and zero artifacts were present. Task LOGOS-APP-DEBUG-BUILD-004 remains COMPLETED; 001/002/003 remain SUPERSEDED. No new task, Release workflow, signing credential, network/hardware behavior or physical operation was added. The Flutter App remains an offline/local simulator; ESP32-S3, Peltier, power, thermal, hydraulic, condensation, GPIO, Firmware and physical-safety requirements remain local and binding.
## DEC-BRAIN-023 — latest LOGOS App/build outcome — 2026-12-07

- Current repository: TenzoNkz/Logos-S10-App, main c3467d61c9719cb3b705deb2aea82ff208e0e2e8, 279-entry recursive tree, truncated=false.
- LOGOS-APP-DEBUG-BUILD-004 remains COMPLETED. Build run 47372455755 / job 145178660420 terminal SUCCESS; all substantive Flutter/Android QC, Debug APK build, metadata/checksum, one-artifact upload/download and byte-for-byte round-trip steps passed.
- App/build-input parity checked from build execution SHA b6b89cde2aa8219c07720c0a0232da0843f30e07 and validated source SHA 585e38054d376a041055c3c308b493e260e2d6e3 to pre-audit main: no app/**, Pub lock or Android build-input changes. No rebuild or new Build App task was needed.
- APK payload: 157,838,350 bytes, SHA-256 8a4ab4a7dd243310a5be863150494e61f9e12571e6ee66d7ae2e67d57a461feb. Artifact logos-s10-ultra-debug-apk ID 15860161922, archive 79,119,420 bytes, digest sha256:f091f24d979f160ee30bd69540b5dd3cbb936ecb776dae1bc1d1196bc491bb49, active until 2026-12-18 16:12:02 UTC.
- LOGOS Release remains NOT AUTHORIZED. Firmware, electrical, thermal, hydraulic, condensation, wiring/GPIO and physical safety/bench validation remain WAITING_OWNER / BLOCKED. No Firmware compilation/flashing, BLE/Wi-Fi/OTA, serial/device or actuator operation occurred.
 
## DEC-BRAIN-031 — repository-scoped LOGOS legacy Agent

Logos-S10-App has its own independent local Agent prompt/state/counter. One local Agent chat internally selects Diskusi, Code Full, Build App and Firmware modes as applicable; it is confined to the legacy repository and is not a global family Agent. Preserve the local ESP32-S3, Peltier, power, thermal, coolant, condensation, GPIO, ArduinoDroid and physical-safety controls. The live READY task LOGOS-FW-TFT28-TOUCH-001 and completed Build App/artifact history remain independent and untouched unless a local task or exact Parent package authorizes work. The Parent Agent may act here only for exact named Parent-package scope. ChatGPT's three existing Child conversations and maximum-10 counters remain unchanged. Initial Agent state is CHAT_CREATED=false / NOT STARTED / 0 / NONE; no Agent chat is created by this adoption.
