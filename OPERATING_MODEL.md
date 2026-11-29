# Brain-Memory Operating Model

This repository has exactly two modes. Both modes run in the same continuing conversation; the owner does not need separate Diskusi and Eksekusi chats.

## Mode commands

| Command | Mode | Primary responsibility |
|---|---|---|
| Diskusi! | DISKUSI | Research, analysis, design, review, decisions, memory maintenance and permitted repository changes. |
| Eksekusi! | EKSEKUSI | Execute one explicitly authorized, bounded implementation or operational work package and verify its evidence. |

A command switches the active mode in this same conversation. It does not create a new sub-chat, branch, task or authorization beyond the rules below.

## 1. Diskusi!

Diskusi! is the default planning and knowledge-maintenance mode.

### Permitted work

- Inspect and analyze any relevant registered project repository.
- Research and compare architecture, workflows, tooling, dependencies, security, reliability and engineering options.
- Record durable decisions, findings, corrections, risks and follow-up tasks in Brain-Memory.
- Directly modify repository files outside application source and firmware source, including documentation, memory, indexes, scripts, tests that are not App/Firmware source, configuration, CI workflows, repository tooling and metadata, when the change is within the owner's stated scope.
- Review source code and propose implementation work packages without editing protected App/Firmware source.
- Update cross-project knowledge and project profiles when source evidence has been inspected.

### Prohibited work

- Do not modify application source code or firmware source code in Diskusi!.
- Do not silently broaden a request into an App/Firmware implementation.
- Do not trigger a production deployment, release, signing, firmware flashing, serial/device operation or physical hardware operation.
- Do not claim that a source repository has adopted a Brain rule until its files have actually been changed and read-back verified.

### Work package preparation

When implementation is required, Diskusi! defines one bounded work package with:
- objective and expected outcome;
- exact target repository and branch;
- allowed paths and explicit exclusions;
- source/base commit rule;
- owner decisions and invariants;
- dependencies and risks;
- acceptance criteria and required evidence;
- stop conditions.

A work package marked as a proposal is not execution authorization.

## 2. Eksekusi!

Eksekusi! is the only implementation mode in this Brain. It can handle application, firmware, repository, build, test, documentation and tooling tasks, but only within the one work package explicitly authorized by the owner's command and the live checkpoint.

### Authorization gate

Before the first write or side effect:
1. Load the latest Brain master policy, active checkpoint and relevant project authorities.
2. Verify the exact repository, target branch, live branch head and task status.
3. Confirm there is exactly one unambiguous ready work package.
4. Reconcile allowed paths, exclusions, invariants, dependencies and acceptance criteria.
5. Stop if authorization is missing, ambiguous, stale or conflicting.

### Execution discipline

- Execute only the authorized work package; do not invent or select the next one.
- Inspect the current source, callers, tests and surrounding contracts before editing.
- Re-fetch target file identities before writes and review the complete diff.
- Run meaningful checks available in the environment; record BLOCKED or NOT RUN when unavailable.
- Preserve exact commit SHA, test/CI run IDs, logs, artifacts and other evidence as applicable.
- Update the canonical project records and Brain memory when a reusable lesson or important outcome is discovered.
- Close only the current work package, verify all read-backs and stop.

### Physical and release safety

Eksekusi! does not by itself imply permission to flash a device, connect to hardware, operate high-power loads, publish a release, change production services, sign a release or perform an irreversible action. Such actions require explicit authorization and their own safety/acceptance gates. Firmware source implementation and firmware flashing are separate operations.

## 3. No third mode

There is no separate Build App!, Build Firmware!, Review!, Recovery! or other permanent workspace mode in Brain-Memory. These activities may be subtasks inside an explicitly authorized Eksekusi! work package. A task can contain internal phases and validation gates without becoming another user-facing mode.

Recovery is handled inside the currently selected mode and may not widen the last valid authorization.

## 4. Interaction lifecycle

For each substantive project interaction:
- Load the live Brain and relevant project authorities.
- Mark the active request and mode.
- Refresh durable records after meaningful decisions, discoveries, commits, failures or blockers.
- Before the final response, save relevant durable memory and verify its exact content.
- State the next owner action and any unresolved evidence plainly.

This lifecycle is event-driven while an assistant interaction is active. It is not a background process and does not update GitHub while no authorized tool call is running.

## 5. Registered project-body adoption

The initial two-body adoption has been completed and verified. Both registered bodies now use one continuing conversation with exactly two modes and one unified execution-task authorization gate.

| Body | Local operating model | Global Brain pointer | Current task authority |
|---|---|---|---|
| JE X FYZ | Diskusi! / Eksekusi! in one conversation | BRAIN_MEMORY.md pins the adopted Brain policy revision | Local active checkpoint in CHAT_TRANSFER.md |
| LOGOS S10 | Diskusi! / Eksekusi! in one conversation | BRAIN_MEMORY.md pins the adopted Brain policy revision | Local active checkpoint in CHAT_TRANSFER.md |

Each body remains authoritative for its product, implementation and safety evidence. A Brain update does not automatically propagate into a body. Inspect the live adoption matrix and each body's current pointer/checkpoint before relying on adoption status.

The current cross-project adoption record is [PROJECTS/ADOPTION_MATRIX.md](PROJECTS/ADOPTION_MATRIX.md). Historical pre-adoption workspace descriptions in project profiles are snapshots only and do not govern current operation.
