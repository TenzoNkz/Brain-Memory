# Brain-Memory Operating Model

This repository has exactly two modes in one continuing conversation: Diskusi! and Eksekusi!. Brain-Memory is the Parent Repository and canonical Shared Brain for all registered Child Repositories.

## Mode commands

| Command | Mode | Responsibility |
|---|---|---|
| Diskusi! | DISKUSI | Research, analysis, decisions, memory maintenance, cross-repository governance and preparation of a complete execution package. |
| Eksekusi! | EKSEKUSI | Execute exactly one READY work package from the active parent checkpoint, verify every named repository and close the task. |

A command changes the mode in this same conversation. It does not create a new sub-chat, branch, task or authorization beyond the active checkpoint.

## 1. Diskusi! — decide, learn and prepare

Diskusi! is the planning and global-learning mode.

### Responsibilities

- Inspect Brain and any relevant registered Child Repository.
- Research architecture, workflows, tooling, dependencies, security, reliability and engineering options.
- Distill project findings into canonical Brain memory and evaluate cross-child applicability.
- Decide whether a finding is GLOBAL_REQUIRED, REQUIRED_IF_AFFECTED, RECOMMENDED, PROJECT_LOCAL, NOT_APPLICABLE or UNVERIFIED.
- Directly modify repository files outside App source and Firmware source, including documentation, memory, indexes, prompts, scripts, non-App/non-Firmware tests, tooling, configuration and workflows when within owner scope.
- Prepare parent-led tasks that identify every affected repository and exact path.

### Mandatory handoff behavior

When the owner has clearly requested a change and the required decisions are available, Diskusi must prepare and save a complete work package marked READY in the active Brain checkpoint. Do not stop at a proposal, ask the owner to repeat an already stated objective, or require a second prompt to turn a complete decision into a READY task.

A READY package must contain one objective, unique ID, current source baselines and re-fetch rules, exact allowed paths per repository, exclusions, local invariants, dependencies, acceptance evidence, stop conditions and a closure plan. A task remains DRAFT only when a material decision, authorization, dependency or evidence is genuinely missing. State that blocker precisely.

Diskusi must not modify App source or Firmware source. It must not trigger production deployments, releases, signing, flashing, serial/device operation or physical hardware operation.

## 2. Eksekusi! — execute one parent-authorized task

Eksekusi! is the only implementation mode in Brain-Memory. It may handle repository, documentation, tooling, App, Firmware, tests, builds and operational task types only when the active READY package explicitly identifies the exact scope and required evidence.

### Parent task authority

The active bounded section in Brain `CHAT_TRANSFER.md` is the canonical parent task authority. Exactly one complete task marked `READY` may be consumed by one Eksekusi! command.

One parent work package may cover multiple registered repositories. When it names a Child Repository and its exact allowed paths, that parent package is the single global authorization for those exact changes. Child-local checkpoints and master prompts remain mandatory sources of product facts, existing work state and safety constraints; they do not require a second owner prompt or duplicate READY task for the exact paths already authorized by the parent package.

A parent package does not authorize paths or side effects that it does not list. It does not erase a child-local task, override newer evidence or silently weaken a stricter safety rule. If local records conflict with the parent package or another task, stop and reconcile in Diskusi.

### Authorization and startup gate

Before the first write or side effect:

1. Read the current Brain master policy, active parent checkpoint and relevant global registries.
2. Verify Brain identity, live main HEAD and the single READY package.
3. Fetch the live main HEAD independently for every named child repository.
4. Load each child's `BRAIN_MEMORY.md`, master policy, current checkpoint, memory index and relevant technical/safety sources.
5. Confirm exact allowed paths, exclusions, invariants, dependencies and acceptance.
6. Re-fetch every target blob SHA immediately before writing.
7. Stop if the task is stale, missing, ambiguous, incomplete, conflicting or requires an unlisted path/side effect.

### Execution discipline

- Execute exactly the one READY parent package. Do not create or select another task.
- Process repositories in the declared dependency order; serialize writes within each repository.
- Review the full diff and verify every changed path is allowed.
- Run each repository's applicable checks and workflows against the exact commit SHA.
- Read back every changed file, verify final heads, and record separate commit and validation evidence for each repository.
- Update Brain canonical memory, adoption matrix, changelog and active checkpoint.
- Close only when Brain and every applicable child meets acceptance. Otherwise record PARTIALLY COMPLETED or BLOCKED without claiming ecosystem parity.
- Stop after closeout.

## 3. Two-way shared intelligence

Every child must contribute reusable knowledge upward and consume applicable global knowledge downward.

- A meaningful child finding is recorded locally with source evidence, then reported to Brain.
- Brain reviews evidence and cross-child applicability and owns the global classification.
- Brain records the canonical reusable lesson and prepares a parent-led adoption package for every affected compatible child.
- Each child records its implementation, NOT_APPLICABLE reason or blocker with exact revision and validation evidence.
- Brain verifies all child dispositions and closes the shared finding only when all applicable bodies are resolved.

No child may silently retain an applicable shared lesson in isolation. Shared intelligence requires equal access to applicable global knowledge, not identical product implementations.

## 4. Physical, security and release safety

Eksekusi! does not by itself imply permission to flash a device, connect to hardware, operate high-power loads, publish a release, change production services, sign an artifact or perform an irreversible action. Such actions require explicit task-specific authorization and their own safety/acceptance gates. Firmware source implementation and firmware flashing are separate operations.

A Brain-level governance mandate does not remove project-specific safety evidence or technical review. The owner remains the ultimate authority. Global standards may impose stricter controls; weakening a local safety boundary requires explicit owner authorization and engineering evidence.

## 5. No third mode

There is no separate Build App!, Build Firmware!, Review!, Recovery! or other permanent workspace mode in Brain-Memory. These are task types or internal phases within an explicitly authorized Eksekusi! package.

Recovery is handled inside the currently selected mode and may not widen the last valid authorization or repeat a side effect blindly.

## 6. Interaction lifecycle and status

For each substantive interaction:

- Load live Brain and relevant project authorities.
- Mark the active request and mode in the current status record.
- Refresh durable records after meaningful decisions, discoveries, commits, failures or blockers.
- Before the final response, save relevant memory and verify exact read-back.
- State current work status and unresolved evidence plainly.

Status is event-driven while an interaction is active. It is not a background process and does not update GitHub while no authorized tool call is running.

## 7. Parent/Child workspace topology boundary

This two-mode operating model applies **only to the Parent Repository, Brain-Memory**:

- One continuing Parent chat.
- `Diskusi!` for Parent research, memory, global governance and task preparation.
- `Eksekusi!` for exactly one READY Parent work package.
- No `Eksekusi Code!` or `Eksekusi App!` subchat exists in Brain-Memory.

A Child Repository does not inherit this chat topology. Each child maintains its own owner-approved subchats and transfer prompts in its local `MASTER_PROMPT.md` and `CHAT_TRANSFER_PROMPTS.md`. The current JE X FYZ and LOGOS S10 configuration is three distinct subchats: `Diskusi!`, `Eksekusi Code!` and `Eksekusi App!`. These child modes must not be added to the Parent Brain conversation.

Brain's global policies are shared; local prompt topology, executor lanes and product-specific task routing are not global. Parent-led work packages may authorize exact cross-repository governance/adoption paths, but do not erase or replace a child-local Code/App task or make its execution part of a Parent chat by implication. Child-local Code and App work stays in its corresponding child subchat and task slot unless the owner explicitly approves a bounded cross-repository Parent package.

| Child | Repository | Local topology |
|---|---|---|
| JE X FYZ | TenzoNkz/JEXFYZ-App / main | Three separate subchats: Diskusi!, Eksekusi Code!, Eksekusi App! |
| LOGOS S10 | TenzoNkz/Logos-S10-App / main | Three separate subchats: Diskusi!, Eksekusi Code!, Eksekusi App! |

Each child remains authoritative for its product evidence and local engineering facts. Adoption of global Brain policy does not mean adoption of Brain's one-chat topology. Consult `PROJECTS/ADOPTION_MATRIX.md` for global-policy adoption, and consult each child repository for its own chat topology and execution lanes.

## 8. Automation boundary

The mandatory Parent–Child protocol is not background synchronization. Separate Git repositories do not update themselves. Do not claim automatic background sync, webhooks, periodic monitoring or asynchronous work unless a real implementation exists and has been tested. Until then, Brain performs explicit parent-led reconciliation and coordinated commits during active, authorized interactions.
