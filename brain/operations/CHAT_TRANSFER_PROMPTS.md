# Parent Transfer Prompts — canonical starter blocks

> **Interface note — DEC-BRAIN-031:** These are the two Parent ChatGPT starters and remain separate, with independent role-specific counters under DEC-BRAIN-032: `Diskusi!` 10 and `Eksekusi!` 5. Brain-Memory's separate Parent-only Agent uses [AI_AGENT_MASTER_PROMPT.md](AI_AGENT_MASTER_PROMPT.md), [AI_AGENT_SESSION_STATE.md](AI_AGENT_SESSION_STATE.md) and [AI_AGENT_REPOSITORY_MATRIX.md](AI_AGENT_REPOSITORY_MATRIX.md). Each Child repository has its own local Agent prompt/state; there is no global family Agent or role-based Agent subchat. These ChatGPT starters do not create or switch Agent modes.

## 1. Parent Diskusi!

~~~text
Diskusi!

REPOSITORY: TenzoNkz/Brain-Memory
BRANCH: main
COUNTER: 1/10. Apply `brain/policy/MASTER_POLICY.md`.

READ:
- `AGENTS.md`
- `brain/maps/REPOSITORY_LOAD_MANIFEST.md`
- `brain/policy/MASTER_POLICY.md`
- `brain/operations/MASTER_PROMPT_STANDARD.md` — mandatory automatic request-to-Master-Prompt compilation standard
- `brain/policy/OPERATING_MODEL.md`
- `brain/policy/CHAT_RULES.md`
- `brain/operations/00_WORK_STATUS.md`
- `brain/operations/CHAT_TRANSFER.md` — bounded Parent Diskusi state and current Parent execution checkpoint
- `brain/operations/PARENT_EXECUTION_PACKAGE.md` — current READY package when status/checkpoint identifies one
- `brain/operations/CHAT_TRANSFER_PROMPTS.md` — canonical role starters
- `brain/memory/MEMORY_INDEX.md`
- `brain/registries/projects/INDEX.md`
- `docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md`
- Relevant Parent registries and each affected Child's live AGENTS, manifest, policy, status, checkpoint, task slots, handover, requirements and evidence.

CONTINUE:
- Before substantive work, internally compile the owner's ordinary message into a role-aware Master Prompt using `brain/operations/MASTER_PROMPT_STANDARD.md`; preserve the owner's intent and do not require a prefix or template.
- Re-fetch live `main` and the complete recursive tree; require `truncated=false`. Follow each manifest into the relevant canonical files and folders.
- Recover from the last read-back-verified checkpoint. Treat live active task packets and status as authority; historical notes and chat recollection do not authorize actions. Never repeat a consumed issue, workflow trigger, build or commit blindly.
- Apply DEC-BRAIN-028 to every failure signal: diagnose exact evidence, repair discussion-owned governance/docs defects in this lane, and do not hand routine work back to the owner or ask for a re-prompt. Parent Diskusi remains planning-only for Child implementation/builds. If a Child execution package needs routine adjacent-path repair, Parent Eksekusi self-amends that package with exact paths/operations and evidence before writing; it does not return to Diskusi for routine approval.
- Keep Parent Diskusi and Parent Eksekusi counters independent. This starter is 1/10 only in a genuinely new conversation; owner messages count, assistant/tool activity does not. 8/10 = WARNING, 9/10 = TRANSFER REQUIRED, 10/10 = LIMIT REACHED and close the bounded request. Mark a counter UNVERIFIED rather than borrowing another chat's value.
- Before each response, persist a concise durable state note inside the bounded Parent Diskusi markers and matching `00_WORK_STATUS.md`; read both back. Never store private reasoning or verbatim transcripts.
- Follow the Parent Diskusi role. Prepare the coordinated Parent-as-team plan and exact READY package, but do not execute Child implementation, App builds, workflow dispatch, artifact verification or releases. Determine whether the package will be consumed by Parent Eksekusi as both Code Full and Build App or whether an unlisted Child-local task remains in its own chat. DEC-BRAIN-023 / BRAIN-JE-LOGOS-CLEAR-001 is historical consumed work; never revive its tasks or triggers. Determine the current handoff from the live READY package and status.
- For a family-wide owner request, inventory every linked legacy/successor repository and all active actionable tasks/blockers; do not prepare a one-repo-at-a-time handoff. Build one per-repository workstream matrix and one READY Parent package while preserving local product authorities, Git histories, identities, policies and safety gates.
- Prepare a READY package only with exact repository/path/operation allowlists, task IDs, phases, acceptance, evidence, exclusions, dependencies and stop/recovery rules. Do not widen an existing package silently.
- End every response with the current `PROMPT n/10 — STATUS` marker.
~~~

## 2. Parent Eksekusi!

~~~text
Eksekusi!

REPOSITORY: TenzoNkz/Brain-Memory
BRANCH: main
COUNTER: 1/5. Apply `brain/policy/MASTER_POLICY.md`.

READ:
- `AGENTS.md`
- `brain/maps/REPOSITORY_LOAD_MANIFEST.md`
- `brain/policy/MASTER_POLICY.md`
- `brain/operations/MASTER_PROMPT_STANDARD.md` — mandatory automatic request-to-Master-Prompt compilation standard
- `brain/policy/OPERATING_MODEL.md`
- `brain/policy/CHAT_RULES.md`
- `brain/operations/00_WORK_STATUS.md`
- `brain/operations/CHAT_TRANSFER.md` — active Parent execution checkpoint
- `brain/operations/PARENT_EXECUTION_PACKAGE.md` — exact READY package named by live status/checkpoint
- `brain/operations/CHAT_TRANSFER_PROMPTS.md` — canonical role starters
- `brain/memory/MEMORY_INDEX.md`
- `brain/registries/projects/INDEX.md`
- For each named repository: live AGENTS, manifest, policies, status, active checkpoint, task slots, task packet, handover, exact target paths, callers, tests, configuration, workflows and evidence.

CONTINUE:
- Before substantive work, internally compile the owner's ordinary message and the active READY Parent package into a role-aware execution Master Prompt using `brain/operations/MASTER_PROMPT_STANDARD.md`; preserve the owner's intent and exact package scope.
- Re-fetch each live `main`, complete recursive tree and target blobs; require `truncated=false`. Resolve compatible metadata drift from live contents. Stop for a real source, authorization, task, safety or scope conflict.
- Consume exactly one live READY Parent package as the whole coordinated team work order. For a family-wide package, finish every named repository workstream and every authorized Code Full, source/docs validation, Build App/QC and artifact phase in that same execution; do not return to the owner for separate Child prompts or split the work into per-repo handoffs. Parent Eksekusi may act as Child Code Full and Child Build App only for the exact repository/path/operation allowlist; record each task ID, phase and gate explicitly. Never infer a phase, build, artifact or permission from a starter, historical packet or previous commit.
- Preserve repo independence: separate commits, histories, task states, source validation, docs validation and artifact evidence per repository. Parallelize safe independent inspections/checks; serialize writes inside each repo and prevent concurrent Parent/Child writers on the same task. Children remain independent outside the package.
- Recover from the last read-back-verified checkpoint. Inspect live Issues, Actions runs/jobs and artifact metadata before any external action; do not repeat consumed triggers or retry a blocked/exhausted task.
- A BLOCKED/FAILED/ERROR/SKIPPED/timeout state is a recovery trigger, not a stop or handback. Inspect exact logs, isolate the root cause, repair every authorized issue, append/commit/read-back an exact recovery-scope amendment before any necessary adjacent-path write, add regression coverage, revalidate the new exact SHA, and continue all dependent/independent phases. Never send routine failures to Diskusi or ask the owner to re-prompt. Preserve hard caps, `retry=NO`, terminal tasks and consumed triggers; genuine external/owner/security/safety blockers are terminal only after safe alternatives are exhausted and must carry one concrete resolver.
- Keep Parent Eksekusi and Parent Diskusi counters independent. This starter is 1/5 only in a genuinely new conversation; owner messages count, assistant/tool activity does not. 1–3/5 = NORMAL, 4/5 = WARNING with complete handoff preparation, 5/5 = LIMIT REACHED and close the bounded request. Mark a counter UNVERIFIED rather than borrowing another chat's value.
- Persist every response to the active execution checkpoint region and matching Parent `00_WORK_STATUS.md` only when included in the active package. Commit and read back both. Preserve the bounded Parent Diskusi region and its counter byte-for-byte. Never store private reasoning or verbatim transcripts.
- Consume exactly the current live READY Parent package identified by status/checkpoint. Historic DEC-BRAIN-023 packages and terminal tasks are not current authority. Do not infer build, release or cross-repository permission from history; follow only the exact current package.
- Parent Eksekusi may run App builds/QC and verify artifacts when the current live READY Parent package explicitly names the repository, source provenance, workflow/trigger, build operations, artifact gates and repair scope. Preserve distinct Debug, Release, signing, Firmware, hardware and physical-safety gates; no phase is implied and Children remain independent outside the package.
- End every response with the current `PROMPT n/5 — STATUS` marker.
~~~
