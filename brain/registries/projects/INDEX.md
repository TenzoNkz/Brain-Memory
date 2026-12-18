# Registered Project Index

The global Brain tracks two legacy product bodies and their two owner-authorized successor repository targets. The successor targets are registered for migration planning; they do not become the live implementation authority until their migration and cutover gates pass.

| Project | Canonical repository | Branch | Brain role | Local authority |
|---|---|---|---|---|
| JE X FYZ / JE Cooler | [TenzoNkz/JEXFYZ-App](https://github.com/TenzoNkz/JEXFYZ-App) | main | Initial process and governance reference. | Its live MASTER_PROMPT.md, MEMORY_INDEX.md, CHAT_TRANSFER.md, PROJECT_STATE.md, source, tests and workflow evidence. |
| LOGOS S10 | [TenzoNkz/Logos-S10-App](https://github.com/TenzoNkz/Logos-S10-App) | main | Adopter of reusable process discipline; independent technical body. | Its live MASTER_PROMPT.md, MEMORY_INDEX.md, CHAT_TRANSFER.md, PROJECT_STATE.md, hardware and safety records, source, tests and workflow evidence. |

## Registry rules

- Project-specific details belong in the project's own repository.
- This index and the project profiles are navigation and summary records, not alternate technical authorities.
- A new project is added only after its canonical repository and owner-confirmed purpose are known.
- Record the exact commit inspected when a profile contains time-sensitive implementation or task status.


## Adoption status

See [ADOPTION_MATRIX.md](ADOPTION_MATRIX.md) for the exact Brain revision each body has consumed and its remaining adoption gaps.

## Shared-team operating model

General role authority is the Parent-as-team model clarified by DEC-BRAIN-017 / DEC-BRAIN-019: Parent Diskusi is the global Child-Diskusi equivalent for planning and team-package preparation; Parent Eksekusi is the coordinated executor equivalent to Child Code Full and Child Build App for exact READY Parent phases, paths and operations. Child repositories remain independent for work not named by the Parent package.

Historical boundary: DEC-BRAIN-023 / BRAIN-JE-LOGOS-CLEAR-001 is consumed PARTIAL / BLOCKED and must not be revived. Current Parent Eksekusi authority comes from the live READY Parent package under the Parent-as-team contract; it may include Code Full and Build App phases only when exact scope and gates are named. See DECISION_LOG.md, PARENT_EXECUTION_PACKAGE.md and ADOPTION_MATRIX.md.

## DEC-BRAIN-021 — current Child App delivery lifecycle adoption — 2026-12-06

The shared lifecycle is adopted and validated in both registered Child bodies. JE X FYZ main is 414f681253183fe34b1815b37564ebaaaed05a4e: JE-DEBUG-APK-LATEST-001 remains READY/run-only and issue #52 remains OPEN. LOGOS S10 main is fe108cd35003c4ce2c38977884bdbca43a57ad20: task LOGOS-APP-DEBUG-BUILD-004 remains COMPLETED and tasks 001/002/003 remain SUPERSEDED. Exact-SHA Source Validation and final Documentation Validation succeeded; ordinary pushes did not package an APK. Full evidence and Release/build/safety boundaries are recorded in ADOPTION_MATRIX.md, JE_X_FYZ.md and LOGOS_S10.md.

## DEC-BRAIN-022 — Owner-delegated Parent takeover

- Current applicability: Brain-Memory, JE X FYZ and LOGOS S10.
- Status: OWNER-DECIDED; active while BRAIN-PARENT-END-TO-END-TAKEOVER-001 remains open.
- Designated executor: current Parent Diskusi! conversation as single writer for all scoped tasks in the takeover.
- Parent Eksekusi and Child chats retain their independent histories/counters but must not concurrently act on the same takeover work.
- Scope includes scoped source/code repairs, tests, source/documentation CI and owner-gated Debug Build/QC/artifact runs. JE Release remains separately authorized and conditional on Debug/QC success; LOGOS Release remains unauthorized.
- Hardware/device/firmware flash/OTA/BLE/P1/physical validation and secrets/signing administration remain protected and require separate approvals/evidence.


## DEC-BRAIN-023 — current JE/LOGOS takeover — Amendment 1 — 2026-12-07

- Existing Parent Eksekusi! remains the sole executor. Parent Diskusi has prepared BRAIN-JE-LOGOS-CLEAR-001 Amendment 1 as READY_FOR_PARENT_EKSEKUSI; its previous phase remains PARTIAL / BLOCKED and immutable.
- JE main at preparation: a7d71b4c8457bc09bccc50d8a19483363cc38bde (348-entry complete tree). Task JE-DEBUG-APK-LATEST-002 remains BLOCKED after 3/3 repair cycles; the fresh scoped follow-up aligns the Debug workflow to the Release workflow's intentionally untracked Gradle-wrapper pattern. It does not add wrapper binaries.
- New JE Code Work Package: JE-DEBUG-GRADLE-BOOTSTRAP-ALIGNMENT-001, exact implementation scope is only the Debug workflow and its repository contract test. A fresh run-only Debug task JE-DEBUG-APK-LATEST-003 is created only after exact-SHA Documentation and Source Validation succeed.
- JE Release remains conditional on successful new Debug APK/QC/artifact acceptance and the separately recorded 2026-12-06 owner authorization. LOGOS main c3467d61c9719cb3b705deb2aea82ff208e0e2e8 retains task 004 COMPLETED and its existing artifact; no rebuild or Release is authorized.
- Firmware, hardware and physical validation remain separate and WAITING_OWNER / BLOCKED. No Child source, workflow, issue, build, artifact or Release was changed by Parent Diskusi.


## Owner-authorized successor repositories — DEC-BRAIN-025

The owner has selected two new Android-native successor targets. Existing repositories remain the verified legacy product authorities until their migration and cutover gates are independently accepted.

| Product family | Legacy source repository | Successor target repository | Successor platform | Current target state |
|---|---|---|---|---|
| JE Cooler X | [TenzoNkz/JEXFYZ-App](https://github.com/TenzoNkz/JEXFYZ-App) | [TenzoNkz/JE-Cooler-X-NewRepo](https://github.com/TenzoNkz/JE-Cooler-X-NewRepo) | Kotlin + Jetpack Compose (Android) | Created; README only; onboarding and migration not started |
| Logos FrostLink X | [TenzoNkz/Logos-S10-App](https://github.com/TenzoNkz/Logos-S10-App) | [TenzoNkz/Logos-FrostLink-X-NewRepo](https://github.com/TenzoNkz/Logos-FrostLink-X-NewRepo) | Kotlin + Jetpack Compose (Android) | Created; README only; onboarding and migration not started |

The new repositories are successor targets, not yet canonical replacements for deployed legacy products. See [DEC-BRAIN-025](../decisions/DECISION_LOG.md), the [JE Cooler X profile](JE_COOLER_X.md), and the [Logos FrostLink X profile](LOGOS_FROSTLINK_X.md).
