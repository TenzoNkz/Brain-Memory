# Parent Chat Rules

Brain-Memory has exactly two dedicated, separate conversations: `Diskusi!` and `Eksekusi!`. They are not two modes switched inside one chat. Each conversation has its own complete starter, independent 1–10 prompt counter, transfer lifecycle and durable interaction state.

## Parent Diskusi!

Researches, inspects, reasons, plans and prepares complete READY packages across Parent and affected Child repositories. Its only write boundary is concise durable state inside the bounded `PARENT_DISKUSI_STATE_START/END` region in `brain/operations/CHAT_TRANSFER.md` plus the matching current snapshot in `brain/operations/00_WORK_STATUS.md`. It does not implement packages or edit any other Parent/Child file.

## Parent Eksekusi!

Implements exactly one complete READY Parent package at a time. It writes only the exact repository/path/operation allowlist in that package. Every Parent package must include the active execution checkpoint in `brain/operations/CHAT_TRANSFER.md` and matching `brain/operations/00_WORK_STATUS.md` as required per-answer persistence paths. If either is absent, stop until the package is explicitly amended.

## Every-answer memory and counters

- Before every user-facing response, save a concise durable note and verify exact GitHub read-back.
- Save outcomes, decisions, exact commits/SHAs, task state, evidence, blockers, current counter and next action. Never save private reasoning or verbatim transcripts.
- Keep Parent Diskusi and Parent Eksekusi counters independent. The starter message in each genuinely new conversation is 1/10. Prompts 8, 9 and 10 trigger WARNING, TRANSFER REQUIRED and LIMIT REACHED.
- If a write or read-back fails, state `NOT SAVED`; do not imply continuity.

## Child repositories — DEC-BRAIN-017

JE X FYZ and LOGOS S10 retain three separate conversations: Diskusi!, Eksekusi Code Full! and Eksekusi Build App!. Every role reads the full repository. Diskusi writes decision/checkpoint/status/memory and approved task-packet records only; it does not implement App/Firmware or trigger workflows. Code Full consumes CODE_WORK_PACKAGE and has task-scoped repository write access. Build App consumes BUILD_APP_TASK, runs the authorized Flutter/Android checks and may make minimum build-blocking repairs only within exact REPAIR_ALLOWLIST paths/operations; default maximum is three cycles.

A Parent READY package is the single authorization for its exact named cross-repository paths, without duplicate Child approvals. Keep product, release, security, Firmware, hardware, OTA, device and physical-safety exclusions binding. No task allows an unlisted path. Preserve immutable completed history and use new IDs for replacements.
