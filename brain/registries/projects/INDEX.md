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

## DEC-BRAIN-030 — Unified one-chat AI Agent / split-chat ChatGPT interoperability

- One persistent AI Agent chat may handle Parent Diskusi/Eksekusi and Child Diskusi/Code Full/Build App as internal virtual roles across the connected family; its prompt counter is monotonic and has no fixed 10-message cap, but each owner message is counted.
- ChatGPT remains split into the existing Parent two chats and Child three chats, each with its own maximum-10 counter. The Agent and ChatGPT share task/checkpoint state, not conversation counters.
- The unified Agent prompt does not merge JE/Logos repositories or change task slots, product policy, build gates or safety permissions. Cross-surface handoffs re-fetch canonical GitHub state.
- Canonical prompt/state: `brain/operations/AI_AGENT_UNIFIED_MASTER_PROMPT.md` and `brain/operations/AI_AGENT_SESSION_STATE.md`.

## DEC-BRAIN-022 / DEC-BRAIN-029 — Family-wide Parent team takeover

- The original DEC-BRAIN-022 owner-delegated cross-repository objective remains in force, but its one-off designation of Parent Diskusi as the sole implementation/build executor is superseded by the owner's 2026-12-21 clarification in DEC-BRAIN-029.
- Current routing: Parent Diskusi inventories all linked repositories and prepares one coordinated READY Parent package covering the family; the existing Parent Eksekusi conversation is the single coordinated executor for every named Code Full, validation, Build App/QC and artifact phase in that package.
- One package covers all actionable authorized workstreams across the named family, including relevant legacy and successor repositories. It needs no duplicate owner prompts, Child-local approvals or per-repo handoffs for exact listed work.
- JE, Logos and their legacy/successor repositories remain independent: separate Git histories, product identities, local policies, task records, commits, validation and safety evidence. Child lanes remain active for all work not named by the Parent package.
- The current live package and its active executor are always taken from Parent status/checkpoint; never revive historical tasks or open a parallel executor. Parent execution preserves Release/signing, security, Firmware, hardware/device and physical gates.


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

 
## DEC-BRAIN-031 — one repository-scoped Agent per Git repository

Five independent Agent conversations are defined: Brain-Memory Parent, legacy JEXFYZ-App, JE-Cooler-X-NewRepo, legacy Logos-S10-App and Logos-FrostLink-X-NewRepo. Every repository has a local Agent prompt, session state and monotonic owner-message counter initialized NOT STARTED / 0; this package does not create any Agent chat.

The Brain-Memory Agent is Parent-only and coordinates Child work only through one exact live READY Parent package. Each Child Agent operates only in its own repository, with applicable local modes internal to that one chat. No global family Agent or role-based Agent subchats exist. Git repositories, policies, task states and evidence remain independent.

ChatGPT topology is unchanged: two Parent chats and three Child chats per registered Child, with independent maximum-10 counters and existing starters. DEC-BRAIN-030 is historical for its global topology; preserve its counter and cross-surface continuity semantics. See `brain/operations/AI_AGENT_REPOSITORY_MATRIX.md`.
