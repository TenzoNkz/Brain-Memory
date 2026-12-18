# Cross-Repository Shared Brain Protocol

## 1. Parent–Child model and canonical ownership

Tenzo Brain-Memory is the Parent Repository and the canonical Shared Brain. Every registered project repository is a Child Repository / project body.

Brain owns global governance, reusable knowledge, shared bug/tool/skill intelligence, common engineering standards, cross-child applicability decisions and coordinated task orchestration. Each child owns its product-specific requirements, architecture, source code, tests, releases, hardware records and physical evidence.

The Parent policy governs all children. A child must not create a competing global policy or silently opt out. It must report incompatibility, evidence-backed blockers or local exceptions to Brain for adjudication. The owner remains the ultimate authority. A stricter local safety constraint is retained until an owner-authorized, evidence-backed change is approved.

Shared intelligence means all compatible children receive and use the same applicable global knowledge. It does not mean copying product code, dependencies, hardware assumptions, protocols, UI or release behavior between repositories.

## 2. Mandatory two-way learning loop

Every substantive project interaction follows this loop:

1. **Load global intelligence.** Read the child's `BRAIN_MEMORY.md`, fetch live Brain `main`, inspect the adopted revision and review newer relevant changes in `brain/policy/MASTER_POLICY.md`, `brain/operations/SYNC_PROTOCOL.md`, shared standards, bug/tool registries, findings and decisions.
2. **Contribute upward.** When the child discovers a potentially reusable bug, vulnerability, root cause, technique, quality improvement, skill, tool/plugin or process lesson, record the local source evidence first, then report a distilled record to Brain.
3. **Assess centrally.** Brain checks the source revision, evidence class, confidence, severity, general applicability, related components and possible effects on every registered child.
4. **Classify centrally.** Brain assigns one or more explicit dispositions: GLOBAL_REQUIRED, REQUIRED_IF_AFFECTED, RECOMMENDED, PROJECT_LOCAL, NOT_APPLICABLE or UNVERIFIED. A child cannot unilaterally mark a shared issue globally resolved.
5. **Plan downward.** Brain records the canonical lesson and publishes one bounded parent work package covering all affected children. The package names each repository, exact allowed paths, local invariants, acceptance evidence and stop conditions.
6. **Adopt locally.** The exact parent package is the single authorization for the named cross-repository changes. Each child receives a separately committed, locally adapted implementation. A package does not authorize unlisted paths or side effects.
7. **Report back.** Each child reports its applicability, exact commit, changed paths, validation evidence, residual risks or evidence-backed NOT_APPLICABLE reason to Brain.
8. **Verify parity and close.** Brain checks every applicable child, updates the adoption matrix and canonical registries, and closes the shared task only when all required dispositions are satisfied.

This loop applies equally to defects, security, tools/plugins, skills, engineering standards, documentation methods, workflow improvements and lessons learned.

## 3. Shared bug and vulnerability protocol

When a bug, vulnerability, regression or failure mechanism is found in any child:

1. Create a local record with stable ID, exact source commit/path, affected component and version, reproducible evidence, severity, confidence, impact and remediation evidence.
2. Report it to `brain/registries/bugs/SHARED_BUG_REGISTER.md` with a link to the full local evidence. Never transfer secrets or private data.
3. Brain identifies every child that may share the component, dependency, workflow, interface or failure mechanism.
4. Each potentially affected child must inspect its own live source and report one of:
   - AFFECTED — reproduce/remediate under a bounded task.
   - NOT_APPLICABLE — provide an evidence-backed technical reason.
   - UNVERIFIED — identify missing evidence and a safe next inspection.
5. Brain coordinates a single parent work package with a distinct local path list and acceptance criteria per child.
6. Keep the global finding open until all applicable children have verified fixes or a valid evidence-backed NOT_APPLICABLE disposition. A Brain registry entry alone is not a fix.

Similar-looking technologies do not prove a shared defect. Do not copy a fix without checking the target architecture, callers, safety contracts and tests.

## 4. Shared tools, plugins and skills protocol

Every meaningful tool, plugin, agent skill, scanner, workflow action or engineering method discovered in any child must be evaluated centrally and for every compatible child.

The Brain registry record must include official source, version/immutable pin, license, provenance, security posture, permissions, data handling, cost where relevant, platform/framework compatibility, limitations, install/runtime evidence and adoption classification.

- GLOBAL_REQUIRED: every compatible child must adopt it or record a concrete, reviewed blocker.
- RECOMMENDED: every registered child must evaluate it and record ADOPT, DEFER, NOT_APPLICABLE or REJECT with a reason.
- PROJECT_LOCAL: keep it in its source child unless a generalizable method is distilled.
- Registry presence is not proof of installation, connection, permission grant or successful execution.
- Never install plugins, connect accounts, grant permissions or incur paid usage without the required owner authorization.

## 5. Parent-led cross-repository work packages

A cross-repository change is represented by exactly one parent work package in the Brain active checkpoint. That parent task must include:

- one objective, stable task ID and status;
- live baseline HEAD for Brain and each child, with a mandatory re-fetch before execution;
- exact allowed paths for each repository, including new-file declarations;
- explicit exclusions and protected paths;
- owner decisions, local requirements and safety invariants;
- child-by-child implementation and validation steps;
- dependency order and serialized write rules;
- acceptance matrix with exact expected evidence;
- stop conditions, failure handling and rollback/containment approach;
- required read-back, adoption-pointer and adoption-matrix updates;
- clear closure rule requiring every applicable child disposition.

When the parent task explicitly names a child repository and exact paths, it is the single global task authorization for those changes. Child-local records must still be loaded and respected as sources of project facts, technical constraints and safety requirements. They do not require a second owner prompt for the same exact parent-authorized paths. No additional task, source path, external action or physical operation is authorized by inference.

If live branch state differs from the recorded baseline, re-fetch and reconcile. If scope, local state or acceptance becomes ambiguous, stop and return to Diskusi rather than widening the task.

## 6. Repository write and verification discipline

For every repository independently:

1. Fetch live `main` HEAD and confirm repository identity.
2. Fetch each target file and current blob SHA immediately before writing.
3. Apply only the named paths and serialize dependent writes.
4. Preserve commit history; never force-push or rewrite commits.
5. Inspect the complete commit diff and ensure every changed path is authorized.
6. Fetch every changed file again and verify exact content/read-back.
7. Record resulting commit SHA, changed paths, tests and CI evidence separately for that repository.
8. Re-fetch final `main` HEAD and verify no concurrent update was overwritten.

A successful change in one child does not prove success in another child. Run each body's applicable validators and workflows against the exact relevant commit. Mark checks NOT RUN or BLOCKED when they did not execute; never infer success.

## 7. Brain pin and adoption parity

Each child `BRAIN_MEMORY.md` must record:

- canonical Brain repository and branch;
- exact consumed Brain policy commit SHA;
- applicable global policy and registry references;
- last reconciliation date;
- pending global adoption tasks or compatibility blockers.

A policy or shared registry update that changes reusable intelligence requires explicit child review and adoption. Metadata-only Brain closeout commits do not require repinning if the adopted policy content is unchanged.

A child must inspect newer live Brain advisories even when its pointer is pinned to an older revision. The pointer identifies the policy baseline actually adopted; it must never be advanced before the child has committed and read back the corresponding local adoption.

The Brain adoption matrix is the canonical parent view of each child's pin, commit, validation evidence, open gap and parity status.

## 8. Evidence and closeout

Every report distinguishes OWNER-DECIDED, OWNER-REPORTED, SOURCE-INSPECTED, STATIC-CHECKED, TEST-VERIFIED, CI-VERIFIED, BUILD-VERIFIED, BENCH-VERIFIED, HYPOTHESIS and NOT-VERIFIED / NOT-RUN as applicable.

A shared work package can be:

- COMPLETED — Brain and every applicable child pass acceptance.
- PARTIALLY COMPLETED — some children pass; remaining children have explicit open tasks/blockers. Do not describe the ecosystem as synchronized.
- BLOCKED — a required permission, owner decision, source state or external dependency prevents safe progress.
- FAILED — an acceptance gate failed and was not repaired in scope.

Brain records the final child-by-child disposition, exact revisions, validation evidence, remaining risks and next owner action. Do not close a shared defect or claim shared intelligence parity while a required child remains unassessed or unresolved.

## 9. Automation boundary

The protocol is mandatory and continuously applicable during active work, but separate Git repositories do not update themselves. Do not claim automatic background sync, webhooks, periodic monitoring or asynchronous work unless a real implementation exists and has been tested. Until then, Brain performs explicit parent-led reconciliation and coordinated commits whenever the owner engages the system.

## DEC-BRAIN-017 — Parent-led execution and verified propagation

A single READY Parent package may authorize exact phases and operations across all named registered repositories. Do not request duplicate Child-local approval or require a duplicate READY slot for those same named operations. Parent Diskusi is global Child-Diskusi equivalent with role-relevant cross-repository READ/WRITE and prepares the team package; Parent Eksekusi is the coordinated Parent-as-team equivalent of Child Code Full and Child Build App and may perform source validation, App build/QC and artifact verification only when explicitly listed. Child-local Diskusi, Code Full and Build App remain independent outside the Parent package; Build App may repair only exact task-declared WRITE_OBJECTIVE/WRITE_SCOPE paths/operations, with WRITE_SCOPE=NONE run-only and a task-declared 0–3 retry cap (default 3 when writes are scoped).

For each repository, fetch live main/tree and exact target blobs, serialize a direct-main commit, compare the entire changed-path set to the package allowlist, fetch every changed file back, and verify terminal exact-SHA validation. The Parent adoption matrix records each repository's independent commit and evidence. This is explicit commit-based propagation, not hidden auto-sync.

Shared bugs and discoveries flow upward with source SHA, reproducible evidence, root cause, fix and applicability. Parent deduplicates and records each affected repository's remediation or evidence-backed NOT_APPLICABLE/UNVERIFIED disposition. High-impact operations remain separately authorized.

## DEC-BRAIN-017 — Parent-led execution and verified propagation

A single READY Parent package may authorize exact operations across all named registered repositories. Do not request duplicate Child-local approval or require a duplicate READY slot for those same paths. All Child roles read the complete repository; Diskusi writes canonical decisions/checkpoints/status/memory/task packets only; Code Full implements its CODE_WORK_PACKAGE; Build App performs authorized Flutter/Android checks and may repair only paths/operations in its BUILD_APP_TASK REPAIR_ALLOWLIST, with a default cap of three cycles.

For each repository independently:


## 10. Automatic Master Prompt compilation — DEC-BRAIN-027

Every ordinary owner request is normalized by the assistant into a role-aware Master Prompt before substantive work (see [MASTER_PROMPT_STANDARD.md](MASTER_PROMPT_STANDARD.md)). The prompt is derived from the live Parent and affected Child repositories, current recursive trees, canonical policies, project profiles, task slots, checkpoints, tests, workflows and evidence. It preserves the owner's intent and defines the active role, objective, exact scope, invariants, phases, pre-authorized repair envelope, acceptance and GitHub persistence. The owner does not need a special prefix or format. The full prompt is normally applied internally and shown only when requested or needed as a handoff. This does not switch chats, create a work package by itself or grant additional permission.

For JE Cooler X / JEXFYZ and Logos FrostLink X / LOGOS under DEC-BRAIN-026, routine in-scope failures belong to the matching Code Full or Build App executor. New tasks may continue through evidence-led root-cause corrections without an arbitrary fixed repair-cycle cap, but only inside the exact package envelope. Every attempt must use an observed failure, preserve/add regression coverage, revalidate the new SHA, and use a fresh one-shot trigger when required. No blind retries or unbounded no-change loops. Record genuine external/security/safety/permission/owner/scope blockers with evidence and actionable resolution. Other Child projects keep their locally adopted retry caps.
