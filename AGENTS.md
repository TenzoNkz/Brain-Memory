# Brain-Memory — Agent Entry

Load the complete recursive Git tree from live `main`; require `truncated=false`. Read the manifest, Parent policy, operating model, chat rules, status snapshot and active checkpoint before acting.

## Exact Parent roles

Brain-Memory uses two dedicated, separate continuing conversations. Start each from its complete matching block in `brain/operations/CHAT_TRANSFER_PROMPTS.md`; never use the commands as mode switches in one chat.

- `Diskusi!`: dedicated research/planning conversation. Its only write boundary is concise durable state inside the bounded `PARENT_DISKUSI_STATE_START/END` region in `brain/operations/CHAT_TRANSFER.md` and the matching current snapshot in `brain/operations/00_WORK_STATUS.md`. Persist and verify both before every reply.
- `Eksekusi!`: dedicated implementation conversation. Consume exactly one READY Parent package. Re-fetch every live branch and exact base/blob SHA before writes; honor the exact allowlist; persist concise execution state in the active checkpoint and matching current status before every reply, using only those paths when authorized by the package. Use non-force commits; verify exact read-back and CI.

Each Parent conversation has its own independent 10-message counter. Its starter message is 1/10. The Child repositories retain their separate three-conversation model.

## Child role contract

- Child `Diskusi!` may modify all Child repository files except `app/**` and `firmware/**`.
- Child `Eksekusi Code Full!` has full task-scoped repository read/write.
- Child `Eksekusi Build App!` is strictly repository read-only and performs checks/build/QC only. It never repairs or commits files; return every file defect to Code Full.

## Non-negotiable repository hygiene

Use `docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md` as structural authority. Preserve exact common root files/directories and equivalent relative paths. Keep Parent app/firmware/hardware indexes free of Child payload. Keep skill mirrors byte-identical, archives immutable, and every tracked file represented once in the inventory.

New/modified text uses UTF-8 without BOM, LF, exactly one final newline and no trailing whitespace. Do not invent product facts, physical safety values, test outcomes, releases, flashes, device operations or evidence. A skipped or failed gate is not a pass.

## DEC-BRAIN-017 — registered Child execution contract

Parent remains Diskusi!/Eksekusi!. Registered Children retain three independent conversations. All Child roles read the full recursive repository. Diskusi writes decisions, checkpoints, task packets and memory only; Code Full implements its exact CODE_WORK_PACKAGE; Build App executes BUILD_APP_TASK and repairs only paths/operations in its REPAIR_ALLOWLIST, normally for no more than three cycles. A READY Parent package is the single authorization for its exact cross-repository paths; do not ask for duplicate Child approval. Preserve each project's product, technical, security and safety constraints.
