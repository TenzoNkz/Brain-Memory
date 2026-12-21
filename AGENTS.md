# Brain-Memory — Agent Entry

Load the complete recursive Git tree from live `main`; require `truncated=false`. Read the manifest, Parent policy, operating model, chat rules, [Master Prompt Standard](brain/operations/MASTER_PROMPT_STANDARD.md), status snapshot and active checkpoint before acting. Every ordinary owner request is compiled internally into a role-aware Master Prompt before substantive action; the owner does not need a special prefix.

## Exact Parent roles

**ChatGPT interface:** Brain-Memory uses two dedicated, separate continuing conversations (Parent `Diskusi!` and `Eksekusi!`); each registered JE/LOGOS Child keeps three dedicated conversations. These are actual ChatGPT chats, not mode switches inside ChatGPT. Use the matching starter from `brain/operations/CHAT_TRANSFER_PROMPTS.md`.

**Repository-scoped AI Agent interface (DEC-BRAIN-031):** one independent Agent conversation is bound to each Git repository. Brain-Memory's Agent is Parent-only (Parent Diskusi/Eksekusi); each JE/LOGOS repository owns a separate local Agent prompt/state/counter and internal local modes. The Parent Agent coordinates Child work only through one exact live READY Parent package. Load `brain/operations/AI_AGENT_MASTER_PROMPT.md`, `AI_AGENT_SESSION_STATE.md` and `AI_AGENT_REPOSITORY_MATRIX.md`. No global family Agent or role-based Agent subchats are created. Each Agent counter is monotonic and has no fixed 10-message cap, subject to platform limits. ChatGPT's separate Parent/Child chats and per-chat 10-message lifecycle remain unchanged.

- `Diskusi!`: global Child-Diskusi equivalent across registered repositories. Full repository READ/WRITE for discussion-owned requirements, research, specs, decisions, docs, governance, task packets and memory; no folder deny-list. It prepares the team plan and READY package but does not execute Child implementation, App builds or external effects. Compile ordinary owner messages into a complete Master Prompt using live Brain context and this active role. Persist concise durable discussion state in the bounded Parent Diskusi region and current status.
- `Eksekusi!`: Parent-as-team executor equivalent to the Child `Eksekusi Code Full!` and `Eksekusi Build App!` roles for every named repository in one exact READY Parent package. It may implement, source-validate, build/QC and verify artifacts only when the package explicitly names those phases, paths, operations and gates. Re-fetch live heads/blobs, preserve history, serialize per-repository commits, validate exact SHAs and read back every changed path. It does not silently take over unrelated Child work; Children remain independent outside the package.

Under DEC-BRAIN-029, an owner request to handle all work in a named project family is one family-wide Parent work order: inventory all linked legacy/successor repositories and active actionable work, prepare one per-repository scope matrix, and execute it through the existing Parent Eksekusi lane. Do not issue a separate Child owner prompt for every repo. This does not merge or replace repositories: preserve each Child's independent history, identity, task state, local controls and three-chat topology; Child work outside the Parent package remains independent.

Each Parent conversation has its own independent counter with a role-specific maximum under DEC-BRAIN-032: `Diskusi!` remains 10 and `Eksekusi!` is 5. The starter message is 1/10 for Diskusi and 1/5 for Eksekusi. The Child repositories retain their separate three-conversation model with the same role split — Diskusi 10, Code Full 5, Build App 5 — and may work independently when a Parent package does not name them.

## Child role contract

- Default Child `Diskusi!` policy remains governed by each project's adopted Master Policy. For JE Cooler X / JEXFYZ and Logos FrostLink X / LOGOS under DEC-BRAIN-026, Diskusi is planning, research, decision and memory only: no App/Firmware implementation, implementation tests, CI/workflow code or builds. This project-family exception supersedes older general wording that allowed ordinary non-App/non-Firmware code edits.
- Other Child `Diskusi!` roles retain their explicitly adopted local write boundaries; do not copy the JE/LOGOS exception to unrelated repositories.
- Child `Eksekusi Code Full!` has full task-scoped repository read/write.
- Child `Eksekusi Build App!` remains the ordinary Child-local Build App lane for its own READY BUILD_APP_TASK and App build/QC/artifact work. A task may authorize minimum evidence-led repairs only through exact `WRITE_OBJECTIVE` and `WRITE_SCOPE`; `WRITE_SCOPE=NONE` is run-only. Parent Eksekusi may execute Code Full and Build App phases together when the live active Parent package explicitly names their repositories, operations and gates.

## Non-negotiable repository hygiene

Use `docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md` as structural authority. Preserve exact common root files/directories and equivalent relative paths. Keep Parent app/firmware/hardware indexes free of Child payload. Keep skill mirrors byte-identical, archives immutable, and every tracked file represented once in the inventory.

New/modified text uses UTF-8 without BOM, LF, exactly one final newline and no trailing whitespace. Do not invent product facts, physical safety values, test outcomes, releases, flashes, device operations or evidence. A skipped or failed gate is not a pass.

## DEC-BRAIN-017 — registered Child execution contract

Parent remains the two-lane Parent-as-team model: `Diskusi!` prepares and `Eksekusi!` executes. Registered Children retain three independent conversations and remain independent outside the active Parent package. All Child roles read the full recursive repository. Diskusi writes decisions, checkpoints, task packets and memory only; Code Full implements its exact CODE_WORK_PACKAGE; Build App executes BUILD_APP_TASK and repairs only paths/operations in its REPAIR_ALLOWLIST, normally for no more than three cycles. A READY Parent package is the single authorization for its exact named repository/phase/path/operation entries; do not ask for duplicate Child approval for those entries. Preserve each project's product, technical, security and safety constraints.

## DEC-BRAIN-019 — Parent global roles and Child Build App write contract
Parent Diskusi is global Child-Diskusi equivalent; Parent Eksekusi is the Parent-as-team executor equivalent to Child Code Full and Child Build App for exact named package phases. Child Build App remains available for Child-local work and uses task-declared WRITE_OBJECTIVE/WRITE_SCOPE. Product, Firmware, security, release and physical safety gates remain binding.

## DEC-BRAIN-022 — Active owner-delegated Parent takeover

The latest explicit owner instruction may designate one Parent conversation as the single end-to-end executor for a bounded repository-family incident/takeover. When DEC-BRAIN-022 is active, the designated Parent conversation may coordinate and execute scoped work across Parent and registered Child repositories, including source/code implementation, source-quality CI, owner-gated App build/QC/artifact verification, and a separately owner-authorized Release. This supersedes ordinary role routing only for the named takeover and does not authorize unlisted paths or unrelated operations.

DEC-BRAIN-023 / BRAIN-JE-LOGOS-CLEAR-001 is historical consumed work and is not current authority. Parent Eksekusi must consume only the live READY Parent package named in current status/checkpoint. Re-fetch its scope and evidence; never revive old tasks, issues, runs or release triggers.


## DEC-BRAIN-026 / DEC-BRAIN-027 — product autonomy and automatic Master Prompt

For JE Cooler X / JEXFYZ and Logos FrostLink X / LOGOS, use three independent product conversations: Diskusi!, Eksekusi Code Full!, and Eksekusi Build App!, with role-matched starters and independent counters. Diskusi plans only. Code Full and Build App autonomously repair routine, evidence-backed failures within exact package paths and a pre-authorized repair envelope. No fixed retry cap applies to new tasks in these two product families; every retry must correct a distinct observed root cause, preserve gates, and pass exact-SHA validation. Blind/no-change/infinite retries are prohibited. Genuine external, permission, security, owner-decision, scope or safety blockers are recorded with evidence and a resolver.

Under DEC-BRAIN-027, every ordinary owner message is normalized into a role-aware Master Prompt before substantive work. See `brain/operations/MASTER_PROMPT_STANDARD.md`. Parent remains exactly two conversations; the Master Prompt never switches lanes or grants new authority.


## DEC-BRAIN-028 — mandatory autonomous blocked recovery

Treat `BLOCKED`, `FAILED`, `ERROR`, `SKIPPED`, timeout and failed preflight as diagnostic signals, never automatic stop/handback states. The active lane must inspect exact run/job/step evidence, isolate root cause, repair all authorized and independent work, validate on the new exact SHA and continue downstream phases. Do not ask Diskusi to solve routine execution failures. A necessary adjacent repository-local path may be added only through a committed recovery-scope amendment listing exact repository/path/operation and evidence before the write; no wildcard. Product, security, permission, secrets, release, firmware, hardware, physical-safety and irreversible-operation boundaries, hard retry caps and consumed triggers remain binding. A genuine external dependency is a terminal blocker only after safe alternatives and independent work are exhausted, with one concrete resolver. See section 6 of `brain/operations/MASTER_PROMPT_STANDARD.md`.

## DEC-BRAIN-032 — role-specific ChatGPT prompt budgets

ChatGPT owner-message maxima are role-specific. `Diskusi!` lanes — Parent and every registered Child — remain capped at 10 owner messages with the 1–7 NORMAL, 8 WARNING, 9 TRANSFER REQUIRED, 10 LIMIT REACHED lifecycle. Parent `Eksekusi!`, Child `Eksekusi Code Full!` and Child `Eksekusi Build App!` are capped at 5 owner messages with 1–3 NORMAL, 4 WARNING / complete handoff preparation, 5 LIMIT REACHED and close.

Counters stay independent per conversation and are never reset, truncated or borrowed on adoption. An execution conversation whose verified count is below 5 keeps that count under the `n/5` denominator; one at or above 5 closes at the next safe response with a complete handoff and no new scope; an unverified count is labelled UNVERIFIED. The per-repository AI Agent counter from DEC-BRAIN-031 remains monotonic and uncapped. DEC-BRAIN-032 changes only the ChatGPT prompt budget; task authorization, package scope, repository independence and every product, security, Release, Firmware, hardware and physical-safety gate are unchanged.
