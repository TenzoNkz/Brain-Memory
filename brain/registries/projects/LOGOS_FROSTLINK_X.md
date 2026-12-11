# Project Profile — Logos FrostLink X

## Identity and migration state

- Successor product name: Logos FrostLink X.
- Successor repository: [TenzoNkz/Logos-FrostLink-X-NewRepo](https://github.com/TenzoNkz/Logos-FrostLink-X-NewRepo), branch main.
- Status: OWNER-DECIDED SUCCESSOR TARGET — repository created; migration and onboarding NOT STARTED.
- Legacy source authority: [TenzoNkz/Logos-S10-App](https://github.com/TenzoNkz/Logos-S10-App), branch main, inspected at ea1e7b45971700d70d0c72f88f446a793134c0ef, 282 recursive entries, truncated=false.
- The successor repo currently contains only README.md. No Android project, Kotlin source, Compose UI, workflow, policy or migration inventory is present yet.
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
