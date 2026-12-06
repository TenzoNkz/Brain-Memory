# Parent Chat Rules

Brain-Memory has exactly two dedicated, separate conversations: `Diskusi!` and `Eksekusi!`. They are not two modes switched inside one chat. Each conversation has its own complete starter, independent 1–10 prompt counter, transfer lifecycle and durable interaction state.

## Parent Diskusi!

Researches, inspects, reasons, plans and prepares complete READY packages across Parent and affected Child repositories. It has full role-relevant repository READ/WRITE across assigned repos without folder deny-list, but does not take over Code Full implementation or Child Build App execution. It also persists concise discussion state in its bounded checkpoint and matching status.

For a Build App request received in Parent Diskusi, inspect the target Child's live `BUILD_APP_TASK` and validation evidence. A complete `READY_FOR_BUILD_COMMAND` task is routed to that Child's dedicated `Eksekusi Build App!` starter; a linked completed Code Full task may be proven in the Build App packet even when `CODE_WORK_PACKAGE=NONE`. If the Child slot is `IN_PROGRESS`, resume only its original Build App chat. If it is `NONE`/DRAFT/SUPERSEDED, prepare a new task with a new ID only when exact source/validation evidence and authorization support it; otherwise record `WAITING_FOR_BUILD_TASK` and name the precise missing field/resolver. Do not use a generic BLOCKED/return-to-Diskusi response for a valid READY task. Parent Diskusi and Parent Eksekusi never dispatch or execute a Child App build.

## Parent Eksekusi!

Implements exactly one complete READY Parent package at a time. It writes only the exact repository/path/operation allowlist in that package. Every Parent package must include the active execution checkpoint in `brain/operations/CHAT_TRANSFER.md` and matching `brain/operations/00_WORK_STATUS.md` as required per-answer persistence paths. If either is absent, stop until the package is explicitly amended.

## Every-answer memory and counters

- Before every user-facing response, save a concise durable note and verify exact GitHub read-back.
- Save outcomes, decisions, exact commits/SHAs, task state, evidence, blockers, current counter and next action. Never save private reasoning or verbatim transcripts.
- Keep Parent Diskusi and Parent Eksekusi counters independent. The starter message in each genuinely new conversation is 1/10. Prompts 8, 9 and 10 trigger WARNING, TRANSFER REQUIRED and LIMIT REACHED.
- If a write or read-back fails, state `NOT SAVED`; do not imply continuity.

## Child repositories — DEC-BRAIN-017

JE X FYZ and LOGOS S10 retain three separate conversations: Diskusi!, Eksekusi Code Full! and Eksekusi Build App!. Every role reads the full repository. Diskusi writes decision/checkpoint/status/memory and approved task-packet records only; it does not implement App/Firmware or trigger workflows. Code Full consumes CODE_WORK_PACKAGE and has task-scoped repository write access. Build App is Child-local, consumes BUILD_APP_TASK, runs authorized Flutter/Android checks/build/QC/artifact work, and may make minimum evidence-led repairs only within exact task WRITE_OBJECTIVE/WRITE_SCOPE; WRITE_SCOPE=NONE is run-only, otherwise the task declares a 1–3 repair-cycle cap (default 3).

A Parent READY package is the single authorization for its exact named cross-repository paths, without duplicate Child approvals. Keep product, release, security, Firmware, hardware, OTA, device and physical-safety exclusions binding. No task allows an unlisted path. Preserve immutable completed history and use new IDs for replacements.

DEC-BRAIN-019: Parent Diskusi is global Child-Diskusi; Parent Eksekusi is global Child Code Full and never runs App builds; Child Build App retains Child-local, task-scoped WRITE_OBJECTIVE/WRITE_SCOPE repairs.


## DEC-BRAIN-021 — Child chat topology and App delivery

Every registered Child keeps exactly three separate conversations: `Diskusi!`, `Eksekusi Code Full!` and `Eksekusi Build App!`. Each has its own 10-prompt counter and transfer lifecycle. Do not add a Release-only chat. A separately authorized Release phase is handled in the same Child Build App conversation without resetting its counter.

The common delivery order is Diskusi → Code Full → Source Validation → Build App → verified non-publishing APK/artifact → separate owner-authorized Release, when the project has an approved release path. Code Full success never starts Build App; Build App success never starts Release.

Build App must repair ordinary, fixable build blockers itself when they are task-relevant and inside exact task WRITE_OBJECTIVE/WRITE_SCOPE. It must preserve regression coverage, commit with the task marker and re-run source/QC gates. Require IN_PROGRESS + retry YES + a recorded failing run/job/step + exact full-diff scope + cycle cap. Default cap is three cycles (task-declared 1–3); WRITE_SCOPE=NONE is run-only with zero repairs. Multiple related in-scope defects may be corrected in one cycle. No wildcards, out-of-scope edits, dependency/lockfile changes, new features, Firmware or physical operations are implied.

Release is a distinct later authorization in the same Build App conversation. Keep it owner-triggered, exact-artifact-bound and project-specific. JE's production signing/release remains separate from Debug APK validation. LOGOS has no approved Release workflow yet; do not publish or invent signing/distribution details.

## DEC-BRAIN-022 — Active owner-delegated Parent takeover

The latest explicit owner instruction may designate one Parent conversation as the single end-to-end executor for a bounded repository-family incident/takeover. When DEC-BRAIN-022 is active, the designated Parent conversation may coordinate and execute scoped work across Parent and registered Child repositories, including source/code implementation, source-quality CI, owner-gated App build/QC/artifact verification, and a separately owner-authorized Release. This supersedes ordinary role routing only for the named takeover and does not authorize unlisted paths or unrelated operations.

For the current takeover, Parent Diskusi is the designated single writer. Parent Eksekusi and Child conversations must not concurrently modify or trigger the same named tasks. Record exact repository/path/operation scopes, evidence, task states, and handoffs in canonical checkpoints. A failed run is diagnosed from its actual log; do not repeat it unchanged. Create a new scoped task and exact-SHA validation after a source correction. Preserve separate Debug/Release, signing, firmware, device, hardware and physical safety gates. Hardware and physical work may remain blocked where no device, datasheet, measurement or bench evidence is available.
