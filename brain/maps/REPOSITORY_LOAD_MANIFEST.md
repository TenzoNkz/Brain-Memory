# Parent Repository Load Manifest

This file describes the recursive loading scope for Brain-Memory. It is a path map, not an authorization grant. Permission is defined by the Parent policy and the active task package.

## Mandatory load — both Parent conversations

Fetch live `main` and its complete recursive Git tree; reject `truncated=true`. Read `AGENTS.md`, this manifest, `brain/policy/MASTER_POLICY.md`, `brain/policy/OPERATING_MODEL.md`, `brain/policy/CHAT_RULES.md`, `brain/operations/00_WORK_STATUS.md`, `brain/operations/CHAT_TRANSFER.md`, `brain/operations/CHAT_TRANSFER_PROMPTS.md`, `brain/memory/MEMORY_INDEX.md`, `brain/registries/projects/INDEX.md` and the architecture standard. Recursively load every role-relevant folder and the canonical owner of each affected fact.

## Parent Diskusi! — dedicated planning conversation

- Read Parent policy/operations, global registries, relevant standards, architecture and each affected Child's live manifest, policy, status, checkpoint, task slots, requirements and evidence.
- Recursively inspect the exact affected Parent/Child scopes needed to design the complete package. Treat historical prompts and stale memory as navigation, not current facts.
- Write only concise durable state inside the bounded `PARENT_DISKUSI_STATE_START/END` region in `brain/operations/CHAT_TRANSFER.md` and the matching current snapshot in `brain/operations/00_WORK_STATUS.md`.
- Before every response, commit and fetch back both state files; preserve the other Parent conversation counter. Do not modify any other Parent or Child path.

## Parent Eksekusi! — dedicated implementation conversation

- Load exactly one READY package. Re-fetch every named repository's live branch, full recursive tree, package base SHA, local policy, task slot, exact target blob SHAs, relevant source/tests/configuration and all dependencies before writing.
- Execute only exact repository/path/operation entries in the active package. Honor local Child policies and stricter safety controls; no unlisted path, inferred authorization, force-push or parallel package.
- Every READY Parent execution package must include `brain/operations/CHAT_TRANSFER.md` (active execution checkpoint region only) and `brain/operations/00_WORK_STATUS.md` for mandatory per-answer persistence. If either path is absent, stop and request an explicit package amendment before execution.
- Before every response, save a concise durable execution update to those authorized locations, commit and verify exact read-back. Preserve the other Parent conversation counter. Never save private reasoning or verbatim transcripts.
- Validate exact SHAs, full changed-path allowlist, recursive tree (`truncated=false`), references, inventory, tests and exact-SHA CI. Report skipped/not-run checks distinctly.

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
