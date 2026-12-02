# Brain-Memory — Agent Entry

Load the complete recursive Git tree from live `main`; require `truncated=false`. Read the manifest, Parent policy, operating model, chat rules, status snapshot and active checkpoint before acting.

## Exact Parent roles

- `Diskusi!`: research, plan and maintain Parent save-state only. Its only write boundary is the bounded `PARENT_DISKUSI_STATE_START/END` region in `brain/operations/CHAT_TRANSFER.md` and the matching current snapshot in `brain/operations/00_WORK_STATUS.md`.
- `Eksekusi!`: implement the approved READY package across exactly named repositories and paths. Re-fetch every live branch and exact base SHA before writes; use non-force commits; verify exact read-back and CI.

## Child role contract

- Child `Diskusi!` may modify all Child repository files except `app/**` and `firmware/**`.
- Child `Eksekusi Code Full!` has full task-scoped repository read/write.
- Child `Eksekusi Build App!` is strictly repository read-only and performs checks/build/QC only. It never repairs or commits files; return every file defect to Code Full.

## Non-negotiable repository hygiene

Use `docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md` as structural authority. Preserve exact common root files/directories and equivalent relative paths. Keep Parent app/firmware/hardware indexes free of Child payload. Keep skill mirrors byte-identical, archives immutable, and every tracked file represented once in the inventory.

New/modified text uses UTF-8 without BOM, LF, exactly one final newline and no trailing whitespace. Do not invent product facts, physical safety values, test outcomes, releases, flashes, device operations or evidence. A skipped or failed gate is not a pass.
