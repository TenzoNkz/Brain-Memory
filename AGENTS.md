# Brain-Memory — Agent Entry

Load the complete recursive Git tree from live `main`; require `truncated=false`. Read the manifest, Parent policy, operating model, chat rules, status snapshot and active checkpoint before acting.

## Exact Parent roles

Brain-Memory uses two dedicated, separate continuing conversations. Start each from its complete matching block in `brain/operations/CHAT_TRANSFER_PROMPTS.md`; never use the commands as mode switches in one chat.

- `Diskusi!`: global Child-Diskusi equivalent across registered repositories. Full repository READ/WRITE for discussion-owned requirements, research, specs, decisions, docs, governance, task packets and memory; no folder deny-list. It does not take over Code Full implementation or App-build execution. Persist concise durable discussion state in the bounded Parent Diskusi region and current status.
- `Eksekusi!`: global Child Code Full equivalent across all named repositories. Consume exactly one READY Parent package and write only its exact allowlisted paths/operations. Re-fetch live heads/blobs, preserve history, serialize commits, validate exact SHAs and read back every changed path. It may run source-level checks/tests but never an App build or Child Build App workflow.

Each Parent conversation has its own independent 10-message counter. Its starter message is 1/10. The Child repositories retain their separate three-conversation model.

## Child role contract

- Child `Diskusi!` may modify all Child repository files except `app/**` and `firmware/**`.
- Child `Eksekusi Code Full!` has full task-scoped repository read/write.
- Child `Eksekusi Build App!` remains Child-local. It runs its own READY BUILD_APP_TASK and App build/QC/artifact work. A task may authorize minimum evidence-led repairs only through exact `WRITE_OBJECTIVE` and `WRITE_SCOPE`; `WRITE_SCOPE=NONE` is run-only. Parent Eksekusi never runs or triggers App builds.

## Non-negotiable repository hygiene

Use `docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md` as structural authority. Preserve exact common root files/directories and equivalent relative paths. Keep Parent app/firmware/hardware indexes free of Child payload. Keep skill mirrors byte-identical, archives immutable, and every tracked file represented once in the inventory.

New/modified text uses UTF-8 without BOM, LF, exactly one final newline and no trailing whitespace. Do not invent product facts, physical safety values, test outcomes, releases, flashes, device operations or evidence. A skipped or failed gate is not a pass.

## DEC-BRAIN-017 — registered Child execution contract

Parent remains Diskusi!/Eksekusi!. Registered Children retain three independent conversations. All Child roles read the full recursive repository. Diskusi writes decisions, checkpoints, task packets and memory only; Code Full implements its exact CODE_WORK_PACKAGE; Build App executes BUILD_APP_TASK and repairs only paths/operations in its REPAIR_ALLOWLIST, normally for no more than three cycles. A READY Parent package is the single authorization for its exact cross-repository paths; do not ask for duplicate Child approval. Preserve each project's product, technical, security and safety constraints.

## DEC-BRAIN-019 — Parent global roles and Child Build App write contract
Parent Diskusi is global Child-Diskusi equivalent; Parent Eksekusi is global Child Code Full equivalent and never executes App builds. Child Build App is Child-local and uses task-declared WRITE_OBJECTIVE/WRITE_SCOPE. Product, Firmware, security, release and physical safety gates remain binding.

## DEC-BRAIN-022 — Active owner-delegated Parent takeover

The latest explicit owner instruction may designate one Parent conversation as the single end-to-end executor for a bounded repository-family incident/takeover. When DEC-BRAIN-022 is active, the designated Parent conversation may coordinate and execute scoped work across Parent and registered Child repositories, including source/code implementation, source-quality CI, owner-gated App build/QC/artifact verification, and a separately owner-authorized Release. This supersedes ordinary role routing only for the named takeover and does not authorize unlisted paths or unrelated operations.

For the current takeover, Parent Diskusi is the designated single writer. Parent Eksekusi and Child conversations must not concurrently modify or trigger the same named tasks. Record exact repository/path/operation scopes, evidence, task states, and handoffs in canonical checkpoints. A failed run is diagnosed from its actual log; do not repeat it unchanged. Create a new scoped task and exact-SHA validation after a source correction. Preserve separate Debug/Release, signing, firmware, device, hardware and physical safety gates. Hardware and physical work may remain blocked where no device, datasheet, measurement or bench evidence is available.
