# Parent Repository Load Manifest

This file describes the recursive loading scope for Brain-Memory. It is a path map, not an authorization grant. Permission is defined by the Parent policy and the active task package.

## Mandatory load — both Parent conversations

Fetch live `main` and its complete recursive Git tree; reject `truncated=true`. Read `AGENTS.md`, this manifest, `brain/policy/MASTER_POLICY.md`, `brain/policy/OPERATING_MODEL.md`, `brain/policy/CHAT_RULES.md`, `brain/operations/MASTER_PROMPT_STANDARD.md`, `brain/operations/AI_AGENT_MASTER_PROMPT.md`, `brain/operations/AI_AGENT_SESSION_STATE.md`, `brain/operations/AI_AGENT_REPOSITORY_MATRIX.md`, `brain/operations/00_WORK_STATUS.md`, `brain/operations/CHAT_TRANSFER.md`, `brain/operations/PARENT_EXECUTION_PACKAGE.md`, `brain/operations/CHAT_TRANSFER_PROMPTS.md`, `brain/memory/MEMORY_INDEX.md`, `brain/registries/projects/INDEX.md`, the DEC-BRAIN-032 role-specific ChatGPT prompt budget and the architecture standard. Recursively load every role-relevant folder and the canonical owner of each affected fact.

## Parent Diskusi! — dedicated planning conversation

- Read Parent policy/operations, the Master Prompt Standard, global registries, relevant standards, architecture and each affected Child's live manifest, policy, status, checkpoint, task slots, requirements and evidence.
- Recursively inspect exact affected Parent/Child scopes. Parent Diskusi is the global Child-Diskusi equivalent and the planning lane of the Parent-as-team model: full repository READ/WRITE for discussion-owned requirements, research, decisions, specifications, governance, documentation, task packets, scripts/tooling and memory; no folder deny-list. It prepares the coordinated READY package and does not execute it.
- Before every response, commit and fetch back concise discussion state in the bounded Parent Diskusi region and matching status; preserve the Parent Eksekusi counter/state. Do not save private reasoning or transcripts.

## Parent Eksekusi! — dedicated implementation conversation

- Load exactly one READY package from `brain/operations/PARENT_EXECUTION_PACKAGE.md` when named by the active checkpoint/status. Re-fetch every named repository's live branch, full recursive tree, package base SHA, local policy, task slot, exact target blob SHAs, relevant source/tests/configuration and all dependencies before writing or building.
- Execute only exact repository/path/phase/operation entries in the active package. Parent Eksekusi is the Parent-as-team equivalent of Child Code Full and Child Build App for the named work; it may implement, source-validate, build/QC and verify artifacts only when each phase is explicit. Honor local Child policies and stricter safety controls; no unlisted path, inferred authorization, force-push or parallel package. Children remain independent outside the package.
- Every READY Parent execution package must include `brain/operations/CHAT_TRANSFER.md` (active execution checkpoint region only) and `brain/operations/00_WORK_STATUS.md` for mandatory per-answer persistence. If either path is absent, stop and request an explicit package amendment before execution.
- Before every response, save a concise durable execution update to those authorized locations, commit and verify exact read-back. Preserve the other Parent conversation counter. Never save private reasoning or verbatim transcripts.
- Validate exact SHAs, full changed-path allowlist, recursive tree (`truncated=false`), references, inventory, tests and exact-SHA CI. Report skipped/not-run checks distinctly.

## DEC-BRAIN-031 — repository-scoped AI Agent loading

The Brain-Memory Agent is one Parent-only conversation bound to this repository. Load its `AI_AGENT_MASTER_PROMPT.md`, `AI_AGENT_SESSION_STATE.md` and `AI_AGENT_REPOSITORY_MATRIX.md`. Every registered Child repository owns a separate local Agent conversation and matching prompt/state; no Agent emulates another repository's local identity. Parent coordination across repositories remains limited to one exact live READY Parent package. Agent counters are independent per repository, monotonic and uncapped at 10, with actual platform limits preserved. ChatGPT's split Parent/Child conversations and local starters remain unchanged, with the role-specific maxima of DEC-BRAIN-032: `Diskusi!` 10 and every execution role 5. DEC-BRAIN-030's one-family-Agent topology is superseded; its counter and ChatGPT interoperability rules remain.

## DEC-BRAIN-029 — family-wide Parent work order loading

When the owner requests all work/blockers across a named project family, load every linked legacy and successor repository listed in the live Project Index and Adoption Matrix, not only the latest successor or one currently mentioned repo. For each repository load its AGENTS, manifest, local Master Policy, status/checkpoint, active task slots and packets, project profile, relevant source/tests/workflows and current CI evidence. Build one per-repository workstream matrix for the single Parent package. Keep independent task IDs, Git histories, exact allowlists, validation runs and commits; parallelize read-only work where safe, serialize writes per repository. Child lanes remain available for tasks outside the named Parent package.

## Canonical ownership

- `brain/policy/`: Parent policy and operating authority.
- `brain/operations/`: separate Parent starter prompts, status, bounded Diskusi save-state, active Eksekusi checkpoint and synchronization.
- `brain/memory/`: durable Parent memory, project state, changelog and handover.
- `brain/maps/`: load manifests, inventories, profiles and navigators.
- `brain/registries/`: sole Parent authority for cross-project shared records.
- `docs/`: shared standards, specifications and procedures.
- `evidence/`: exact-SHA evidence; never fabricate a pass or commit generated binaries.
- `app/`, `firmware/`, `hardware/`: Parent README indexes only.
- `.agents/skills/`: canonical skills; `.github/skills/`: byte-identical mirrors.
- `archive/`: immutable historical records.
- `scripts/` and `tests/`: mechanical repository checks.

Children inherit common governance from live Parent `main`, but keep product source, hardware, safety and physical evidence local. Parent registries are linked, not copied. Child role boundaries are specified in the architecture standard.

## DEC-BRAIN-017 shared-team load contract

Every Child role loads the full recursive repository tree and may read all paths. Diskusi loads policy, requirements, memory, task records and relevant source for planning, but its writes are limited to canonical decision/checkpoint/status/memory/task-packet records. Code Full recursively loads its complete task scope and implementation dependencies. Build App recursively loads App, tests, Android configuration, designated workflow, task packet and exact repair allowlist. It may write only task-declared repair paths and operations; default repair cap is three cycles. The manifest is a load map, not extra authorization.

## DEC-BRAIN-019 role loading
Parent Eksekusi loads each named repository as the Parent-as-team equivalent of Child Code Full and Child Build App. It writes, builds and verifies only the READY Parent package's exact repository/path/phase/operation allowlist. A package that includes App/build work must provide source provenance, workflow/trigger, artifact/QC gates, exact repair scope and stop conditions. Child Build App loads its own BUILD_APP_TASK and remains available for Child-local work outside the Parent package. Product, Firmware, security, release and physical safety records remain binding.

## DEC-BRAIN-022 — Active owner-delegated Parent takeover

The latest explicit owner instruction may designate one Parent conversation as the single end-to-end executor for a bounded repository-family incident/takeover. When DEC-BRAIN-022 is active, the designated Parent conversation may coordinate and execute scoped work across Parent and registered Child repositories, including source/code implementation, source-quality CI, owner-gated App build/QC/artifact verification, and a separately owner-authorized Release. This supersedes ordinary role routing only for the named takeover and does not authorize unlisted paths or unrelated operations.

DEC-BRAIN-023 / BRAIN-JE-LOGOS-CLEAR-001 is historical consumed work and is not current authorization. Parent Eksekusi consumes only the live READY Parent package identified in current status/checkpoint; re-fetch its exact repository/path scope before writing.


## DEC-BRAIN-026 / DEC-BRAIN-027 load requirements

For substantive tasks in Brain-Memory or the JE Cooler X / JEXFYZ and Logos FrostLink X / LOGOS families, the Master Prompt Standard is mandatory input. Load the live Parent decision log entries DEC-BRAIN-017, DEC-BRAIN-019, DEC-BRAIN-026, DEC-BRAIN-027, DEC-BRAIN-028 and DEC-BRAIN-029, applicable successor/legacy project profile, exact active task packet, and the role-matched starter. Apply the DEC-BRAIN-028 blocked-recovery loop: failures trigger autonomous diagnosis/repair in the active lane, not routine handback to Diskusi; any adjacent repair path requires an exact committed recovery-scope amendment before writing. The standard is an instruction compiler and context map, not authorization to expand paths or switch lanes. Parent remains two coordinated team conversations; the named product families retain three independent Child conversations.

## DEC-BRAIN-032 load requirement

Load DEC-BRAIN-032 with the policy set. ChatGPT owner-message maxima are role-specific: every `Diskusi!` chat — Parent and each registered Child — stays at 10 with the 8/9/10 lifecycle, while Parent `Eksekusi!`, Child `Eksekusi Code Full!` and Child `Eksekusi Build App!` are capped at 5 with 4/5 WARNING and 5/5 LIMIT REACHED. The per-repository AI Agent counter stays monotonic and uncapped. This load requirement describes the budget only; it does not change folder scope, task authorization or any repository permission.
