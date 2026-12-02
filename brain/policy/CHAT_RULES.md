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

## Child repositories

JE X FYZ and LOGOS S10 keep their three separate conversations: `Diskusi!`, `Eksekusi Code Full!` and `Eksekusi Build App!`. Child Build App is strictly repository read-only; every file defect returns to Code Full. This Parent topology change does not alter Child starters, task slots or project-local policies.

