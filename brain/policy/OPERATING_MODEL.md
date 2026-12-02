# Brain-Memory Operating Model

Brain-Memory is the Parent Repository and canonical Shared Brain. It uses exactly two dedicated, separate continuing Parent conversations: Diskusi! and Eksekusi!. Each conversation has its own complete starter, independent prompt counter and durable state. These are not modes switched inside one chat.

## Parent conversation contract

| Dedicated conversation | Function | Repository write boundary |
|---|---|---|
| Diskusi! | Research, inspect, reason, design and agree what should change across Parent and Child repositories. | Save-state only: text inside PARENT_DISKUSI_STATE_START / PARENT_DISKUSI_STATE_END in brain/operations/CHAT_TRANSFER.md plus the matching current snapshot in brain/operations/00_WORK_STATUS.md. No other Parent or Child path may be changed. |
| Eksekusi! | Implement exactly one complete READY package at a time across its named repositories. | Only exact repository/path/operation entries in that package. Every package also includes the active execution checkpoint in brain/operations/CHAT_TRANSFER.md and matching brain/operations/00_WORK_STATUS.md for per-answer persistence. |

The owner moves between Parent conversations by pasting the complete matching starter into the other dedicated chat. A command never switches the active conversation in-place. Parent Diskusi and Parent Eksekusi have independent counters and handoff state.

## 1. Diskusi! — cross-repository design and planning only

Diskusi is where the owner and Brain decide what should be researched, designed, corrected, added, removed or refactored across the repository family.

It must:
- Load live Parent and affected Child repositories through their brain/maps/REPOSITORY_LOAD_MANIFEST.md.
- Inspect current source, files, structure, task state, evidence, dependencies and local constraints before proposing changes.
- Define the intended outcome, exact repositories and paths, dependencies, invariants, acceptance checks, risks and stop conditions.
- Record the discussion/save-state and a complete execution package in the bounded Parent Diskusi save-state region.
- Mark the package READY_FOR_EXECUTION only when all material decisions, scope, authorization and evidence are complete; otherwise retain DRAFT and name the concrete blocker.

It must not:
- Change code, documentation, configuration, prompts, tests, workflows, scripts, source or any other ordinary file in Parent or Child repositories.
- Commit staged implementation changes to any Child.
- Start implementation, builds, deployments, releases, signing, flashing, serial/device activity or physical operations.

The only permitted writes in Parent Diskusi are concise durable notes inside the PARENT_DISKUSI_STATE_START / PARENT_DISKUSI_STATE_END markers in brain/operations/CHAT_TRANSFER.md and the related interaction snapshot in brain/operations/00_WORK_STATUS.md. Before every user-facing reply, commit and read back the note. Record decisions, package state, evidence pointers, blockers, counter and next action; never record private reasoning or verbatim transcripts. Do not edit checkpoint metadata outside the bounded markers, execution evidence, other Parent files or any Child file.

## 2. Eksekusi! — implement the agreed cross-repository package

Eksekusi is a separate Parent implementation conversation. It executes exactly one active READY Parent package, which may contain coordinated changes across Brain-Memory and multiple named Child repositories.

Before writing:
1. Re-fetch live main HEAD and the complete recursive tree for each named repository; require truncated=false.
2. Read each repository's current master authority, load manifest, active checkpoint, status, relevant requirements, source, tests, configuration, skills and safety records.
3. Confirm the package's exact repository/path allowlist, operations, dependencies, invariants, acceptance criteria and stop conditions.
4. Re-fetch each target blob SHA immediately before its write and serialize writes per repository.
5. Stop on an unlisted path, stale baseline, unclear requirement, conflicting checkpoint or local safety/permission issue.

Implementation rules:
- One READY Parent package can contain all approved work across multiple repositories. Do not split one approved cross-repository change into redundant owner prompts.
- Parent execution may edit a Child App/Firmware/code path only when that exact path and operation are listed in the Parent package. This is a Parent-authorized cross-repository task, not a silent takeover of a Child-local task slot. Child technical, App/Firmware ownership, testing and safety requirements remain binding.
- Child-local work not named by the Parent package remains in the Child's own task slots and dedicated conversations.
- Follow each repository's required validation. Repair failures within the authorized scope instead of abandoning a fixable task; never weaken tests or gates to manufacture a pass.
- Before every user-facing reply, persist a concise execution checkpoint to the active checkpoint in brain/operations/CHAT_TRANSFER.md and matching brain/operations/00_WORK_STATUS.md. Both paths must be included in the READY package's metadata allowlist. If either is missing, do not start the package until it is explicitly amended. Commit, fetch and verify exact read-back before replying.
- Persist outcomes, task state, exact SHAs/commits, validation evidence, blockers, current counter and next action only. Never store private reasoning or full chat transcripts. If persistence fails, report NOT SAVED.
- Physical hardware, firmware flashing/upload, serial/device control, power/load energization, production services, signing, release publication and irreversible external actions require separate explicit owner authorization and their own safety gates. A repository task alone does not imply them.
- Review the full diff, prove every changed path is allowlisted, verify read-back and exact final SHAs, and record actual checks and NOT-RUN/BLOCKED evidence.

## 3. Child-local workflows remain distinct

Each registered Child Repository retains three independent conversations with three separate complete starters:
- **Diskusi!** — research, design and direct maintenance of ordinary in-scope files and non-App/non-Firmware implementation code. App/Firmware implementation source and App-owned implementation/verification tests remain protected.
- **Eksekusi Code Full!** — owns approved Flutter App implementation and Firmware source as a single `.ino` sketch through **CODE_WORK_PACKAGE**. It performs source-level verification and closes at an exact SHA before issuing the dependent App build task.
- **Eksekusi Build App!** — after successful Code Full closeout, consumes **BUILD_APP_TASK** for read-only dependency, formatter-check, analyzer, tests, Android build/QC and artifact verification. It must not create, edit, delete, move, format-in-place or commit any file. Every file defect returns to Code Full; no repair exception applies.

Firmware is manually compiled by the owner in ArduinoDroid. ChatGPT must report that operation as OWNER-MANUAL / NOT VERIFIED until owner evidence is supplied. Existing IN_PROGRESS work remains in its original conversation and allowlist.

The first non-empty line of each Child starter is exactly its bare command token: `Diskusi!`, `Eksekusi Code Full!` or `Eksekusi Build App!`. No `@Thinking` prefix, duplicate command, task title or appended words belong in a starter. Code Full and Build App starters are each sent once as the complete message; only Diskusi accepts additional owner context.

These are three separate conversations, not mode switches in one Child chat. For new implementation work, CODE_WORK_PACKAGE is completed first and Code Full issues the dependent BUILD_APP_TASK only after successful exact-SHA closeout. A standalone build rerun may use a previously verified source SHA. CODE_EXECUTION_TASK and APP_EXECUTION_TASK are retired names, not active aliases. A Parent package may authorize exact cross-repository paths without duplicating a Child task slot, but does not change the Child's local topology or override local safety requirements.

## 4. Flutter default for Android/mobile companion Apps

Flutter is the default and required framework for Android/mobile companion Apps in every registered Child and future registered Child. A different framework requires explicit owner approval and a documented project-local exception with rationale and compatibility evidence. Flutter/Dart SDK and package versions remain pinned and tested per project; Brain does not impose a single global version. This standard does not apply to Firmware, embedded display drivers, non-mobile interfaces or explicitly required platform-native interop. Product UI, domain behavior, hardware boundaries and safety evidence remain Child-local.

## 5. Transfer prompts and live loading

Transfer prompts are stable loaders, not project documentation. They must point to brain/maps/REPOSITORY_LOAD_MANIFEST.md and the live repository structure. Do not duplicate hardware specifications, architecture descriptions, current task details or large source excerpts in a transfer prompt. The manifest points to folders recursively so source content may evolve without rewriting the prompt.

The manifest is a path map, not a permission grant. Load current canonical files and recursive folder contents from live main; preserve exact source provenance and do not infer missing facts.

## 6. Synchronization, evidence and closeout

- GitHub is durable shared memory. Parent and Child repositories are separate; each change requires its own verified commit and read-back.
- Record owner decisions, reusable findings and adoption outcomes in their canonical owners. Keep implementation evidence local and link it from Brain.
- Distinguish source inspection, static checks, tests, CI, builds, releases and physical validation. Never claim one as another.
- Update Parent checkpoint, Child checkpoints/statuses and the adoption matrix after the work is verified.
- Close only when every package acceptance criterion is met in every named repository. Otherwise record the exact blocker and partial state.

## 7. Ten-prompt maximum per conversation

Each Parent conversation and every Child subchat uses its own local counter with a hard operating maximum of 10 owner/user messages. One separately submitted user message equals one prompt, even when it contains multiple instructions or concerns multiple repositories. Assistant responses and tool calls do not count.

A message in Parent Diskusi increments only the Parent Diskusi counter; a message in Parent Eksekusi increments only the Parent Eksekusi counter. Work on JE/LOGOS inside either Parent chat does not increment a Child counter. Each Child's Diskusi!, Eksekusi Code Full! and Eksekusi Build App! conversations continue counting independently. The first user message pasting each complete starter into its new conversation is 1/10.

Append `PROMPT n/10 — STATUS` at the end of every assistant response. Use NORMAL for 1–7, WARNING at 8, TRANSFER REQUIRED at 9 and LIMIT REACHED at 10. Warn at 8; create a complete ready-to-paste Transfer Prompt at 9; at 10, close only the current bounded request, report exact state and hand off. Do not start a new scope at 10. Transfer includes source count and task/evidence state; the new conversation counter starts at 1/10.

If a counter cannot be verified, say UNVERIFIED rather than guessing. The limit is an operating convention intended to reduce context growth; it is not enforced by the ChatGPT client and cannot guarantee freedom from lag or force-close.


## Owner-mandated repository alignment and Child role model — 2026-12-02

This rule supersedes older wording where it conflicts with the common Parent/Child layout.

- Parent, JE X FYZ and LOGOS S10 use the exact shared root skeleton and canonical relative paths in `docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md`.
- Parent has README-only `app/`, `firmware/` and `hardware/` indexes; no Child source, BOM or pin map is copied into Parent.
- Child Diskusi may edit every repository path except `app/**` and `firmware/**`.
- Child Code Full has full repository read/write access for the approved task. Product, safety and evidence limits remain binding.
- Child Build App is strictly repository read-only. It executes checks/build/QC only and never changes or commits files. Any defect requiring a file change returns to Code Full.
- No Build App repair allowlist or exception applies. `CODE_WORK_PACKAGE` precedes `BUILD_APP_TASK`.
- Structural cleanliness is mechanically checked. New/modified text uses UTF-8 without BOM, LF and exactly one final newline; Markdown has consistent hierarchy/indentation and no trailing whitespace.
