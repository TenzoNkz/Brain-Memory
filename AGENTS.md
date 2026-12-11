# Brain-Memory — Agent Entry

Load the complete recursive Git tree from live `main`; require `truncated=false`. Read the manifest, Parent policy, operating model, chat rules, [Master Prompt Standard](brain/operations/MASTER_PROMPT_STANDARD.md), status snapshot and active checkpoint before acting. Every ordinary owner request is compiled internally into a role-aware Master Prompt before substantive action; the owner does not need a special prefix.

## Exact Parent roles

Brain-Memory uses two dedicated, separate continuing conversations. Start each from its complete matching block in `brain/operations/CHAT_TRANSFER_PROMPTS.md`; never use the commands as mode switches in one chat.

- `Diskusi!`: global Child-Diskusi equivalent across registered repositories. Full repository READ/WRITE for discussion-owned requirements, research, specs, decisions, docs, governance, task packets and memory; no folder deny-list. It does not take over Code Full implementation or App-build execution. Compile ordinary owner messages into a complete Master Prompt using live Brain context and this active role. Persist concise durable discussion state in the bounded Parent Diskusi region and current status.
- `Eksekusi!`: global Child Code Full equivalent across all named repositories. Compile the active READY Parent package into a complete execution Master Prompt, consume exactly one package and write only its exact allowlisted paths/operations. Re-fetch live heads/blobs, preserve history, serialize commits, validate exact SHAs and read back every changed path. It may run source-level checks/tests but never an App build or Child Build App workflow unless an explicit live owner-authorized exception names it.

Each Parent conversation has its own independent 10-message counter. Its starter message is 1/10. The Child repositories retain their separate three-conversation model.

## Child role contract

- Default Child `Diskusi!` policy remains governed by each project's adopted Master Policy. For JE Cooler X / JEXFYZ and Logos FrostLink X / LOGOS under DEC-BRAIN-026, Diskusi is planning, research, decision and memory only: no App/Firmware implementation, implementation tests, CI/workflow code or builds. This project-family exception supersedes older general wording that allowed ordinary non-App/non-Firmware code edits.
- Other Child `Diskusi!` roles retain their explicitly adopted local write boundaries; do not copy the JE/LOGOS exception to unrelated repositories.
- Child `Eksekusi Code Full!` has full task-scoped repository read/write.
- Child `Eksekusi Build App!` remains the ordinary Child-local Build App lane for its own READY BUILD_APP_TASK and App build/QC/artifact work. A task may authorize minimum evidence-led repairs only through exact `WRITE_OBJECTIVE` and `WRITE_SCOPE`; `WRITE_SCOPE=NONE` is run-only. Parent Eksekusi ordinarily does not run or trigger App builds, except when the live active package explicitly invokes DEC-BRAIN-023 for its exact named repositories and operations.

## Non-negotiable repository hygiene

Use `docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md` as structural authority. Preserve exact common root files/directories and equivalent relative paths. Keep Parent app/firmware/hardware indexes free of Child payload. Keep skill mirrors byte-identical, archives immutable, and every tracked file represented once in the inventory.

New/modified text uses UTF-8 without BOM, LF, exactly one final newline and no trailing whitespace. Do not invent product facts, physical safety values, test outcomes, releases, flashes, device operations or evidence. A skipped or failed gate is not a pass.

## DEC-BRAIN-017 — registered Child execution contract

Parent remains Diskusi!/Eksekusi!. Registered Children retain three independent conversations. All Child roles read the full recursive repository. Diskusi writes decisions, checkpoints, task packets and memory only; Code Full implements its exact CODE_WORK_PACKAGE; Build App executes BUILD_APP_TASK and repairs only paths/operations in its REPAIR_ALLOWLIST, normally for no more than three cycles. A READY Parent package is the single authorization for its exact cross-repository paths; do not ask for duplicate Child approval. Preserve each project's product, technical, security and safety constraints.

## DEC-BRAIN-019 — Parent global roles and Child Build App write contract
Parent Diskusi is global Child-Diskusi equivalent; Parent Eksekusi is global Child Code Full equivalent and never executes App builds. Child Build App is Child-local and uses task-declared WRITE_OBJECTIVE/WRITE_SCOPE. Product, Firmware, security, release and physical safety gates remain binding.

## DEC-BRAIN-022 — Active owner-delegated Parent takeover

The latest explicit owner instruction may designate one Parent conversation as the single end-to-end executor for a bounded repository-family incident/takeover. When DEC-BRAIN-022 is active, the designated Parent conversation may coordinate and execute scoped work across Parent and registered Child repositories, including source/code implementation, source-quality CI, owner-gated App build/QC/artifact verification, and a separately owner-authorized Release. This supersedes ordinary role routing only for the named takeover and does not authorize unlisted paths or unrelated operations.

For the current takeover, Parent Eksekusi is the designated single writer under DEC-BRAIN-023 and package BRAIN-JE-LOGOS-CLEAR-001. Parent Diskusi prepares and persists the handoff only; Parent Eksekusi executes the named code, Build App, QC and separately pre-authorized JE Release work. Child conversations must not concurrently modify or trigger these tasks.


## DEC-BRAIN-026 / DEC-BRAIN-027 — product autonomy and automatic Master Prompt

For JE Cooler X / JEXFYZ and Logos FrostLink X / LOGOS, use three independent product conversations: Diskusi!, Eksekusi Code Full!, and Eksekusi Build App!, with role-matched starters and independent counters. Diskusi plans only. Code Full and Build App autonomously repair routine, evidence-backed failures within exact package paths and a pre-authorized repair envelope. No fixed retry cap applies to new tasks in these two product families; every retry must correct a distinct observed root cause, preserve gates, and pass exact-SHA validation. Blind/no-change/infinite retries are prohibited. Genuine external, permission, security, owner-decision, scope or safety blockers are recorded with evidence and a resolver.

Under DEC-BRAIN-027, every ordinary owner message is normalized into a role-aware Master Prompt before substantive work. See `brain/operations/MASTER_PROMPT_STANDARD.md`. Parent remains exactly two conversations; the Master Prompt never switches lanes or grants new authority.
