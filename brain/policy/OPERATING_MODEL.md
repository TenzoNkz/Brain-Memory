# Brain-Memory Operating Model

Brain-Memory is the Parent Repository and canonical Shared Brain. It uses exactly two dedicated, separate continuing Parent conversations: Diskusi! and Eksekusi!. Together they are one Parent-as-team operating model, not one-to-one copies of the Child lanes and not modes switched inside one chat. Each conversation has its own complete starter, independent prompt counter and durable state.

## Family-wide portfolio work order — DEC-BRAIN-029

When the owner asks Parent to take all tasks or clear all blockers across a named project family, Parent treats that as one portfolio-level team assignment. Parent Diskusi inventories every linked legacy/successor repository and active task/workstream, then prepares one READY Parent package. Parent Eksekusi carries out every explicitly named workstream and dependent Code, validation, Build App/QC and artifact phase in the same coordinated execution; the owner does not need to dispatch each Child chat separately.

This is a team operating model, not a repository merger or replacement. Each Child remains an independent product body with its own source authority, Git history, local policies, app/firmware identity, task history and safety constraints. The package names exact per-repository task IDs, path/operation scopes, acceptance gates and evidence. Keep commits and exact-SHA read-backs separate, parallelize safe independent checks, serialize writes per repository, and do not allow concurrent executors on the same task. Child lanes remain available for all work outside the Parent package. All never means wildcard access or bypass of owner, security, Release, Firmware, hardware or physical gates.

## Parent conversation contract

| Dedicated conversation | Function | Repository write boundary |
|---|---|---|
| Diskusi! | Global Child-Diskusi equivalent: research, requirements, design, decisions and discussion-owned repository stewardship across assigned Child repositories. | Full repository READ/WRITE for role-relevant discussion artifacts without a folder deny-list; it prepares the coordinated team plan and READY package and persists its concise note in the bounded Parent Diskusi save-state and current status. |
| Eksekusi! | Parent-as-team executor equivalent to Child Eksekusi Code Full! and Child Eksekusi Build App! for the exact package. | May implement, source-validate, build/QC and verify artifacts only for exact repository/path/operation entries in that package. Every package also includes the active execution checkpoint in brain/operations/CHAT_TRANSFER.md and matching brain/operations/00_WORK_STATUS.md for per-answer persistence. |

The owner moves between Parent conversations by pasting the complete matching starter into the other dedicated chat. A command never switches the active conversation in-place. Parent Diskusi and Parent Eksekusi have independent counters and handoff state. Children remain independent for work not named by the active Parent package.

## 1. Diskusi! — cross-repository design and planning only

Diskusi is where the owner and Brain decide what should be researched, designed, corrected, added, removed or refactored across the repository family.

It must:
- Load live Parent and affected Child repositories through their brain/maps/REPOSITORY_LOAD_MANIFEST.md.
- Inspect current source, files, structure, task state, evidence, dependencies and local constraints before proposing changes.
- Define the intended outcome, exact repositories and paths, dependencies, invariants, acceptance checks, risks and stop conditions.
- Record the discussion/save-state and a complete execution package in the bounded Parent Diskusi save-state region.
- Mark the package READY_FOR_EXECUTION only when all material decisions, scope, authorization and evidence are complete; otherwise retain DRAFT and name the concrete blocker.

It must not:
- Take over execution from Parent Eksekusi or perform work outside the exact package being prepared.
- Execute builds, deployments, releases, signing, flashing, serial/device activity or physical operations while preparing a package.
- Change product App/Firmware implementation source unless the discussion artifact is itself an explicitly authorized, exact Parent package operation.

Parent Diskusi may write discussion-owned artifacts in any role-relevant repository path, without a folder deny-list. Before every user-facing reply, it must additionally commit and read back a concise note inside the PARENT_DISKUSI_STATE_START / PARENT_DISKUSI_STATE_END markers and matching current status snapshot. Record decisions, package state, evidence pointers, blockers, counter and next action; never record private reasoning or verbatim transcripts. Preserve Parent Eksekusi state and Child task ownership.

## 2. Eksekusi! — implement the agreed cross-repository package

Eksekusi is the Parent-as-team execution conversation. It executes exactly one active READY Parent package, which may contain coordinated Code Full and Build App phases across Brain-Memory and multiple named Child repositories. Children remain independent outside that package.

Before writing:
1. Re-fetch live main HEAD and the complete recursive tree for each named repository; require truncated=false.
2. Read each repository's current master authority, load manifest, active checkpoint, status, relevant requirements, source, tests, configuration, skills and safety records.
3. Confirm the package's exact repository/path allowlist, operations, dependencies, invariants, acceptance criteria and stop conditions.
4. Re-fetch each target blob SHA immediately before its write and serialize writes per repository.
5. Stop on an unlisted path, stale baseline, unclear requirement, conflicting checkpoint or local safety/permission issue.

Implementation rules:
- One READY Parent package can contain all approved work across multiple repositories. Do not split one approved cross-repository change into redundant owner prompts.
- Parent execution may edit a Child App/Firmware/code path, run source validation, execute a build/QC phase or verify an artifact only when that exact repository, phase, path, operation and gate are listed in the Parent package. This is a Parent-authorized cross-repository team task, not a silent takeover of unrelated Child-local work. Child technical, App/Firmware ownership, testing and safety requirements remain binding.
- Child-local work not named by the Parent package remains in the Child's own task slots and dedicated conversations. Children remain independent and may continue that work.
- Follow each repository's required validation. Repair source and build failures within the authorized scope instead of abandoning a fixable task; never weaken tests or gates to manufacture a pass.
- A package that includes Build App must name source-validation provenance, workflow/trigger, build/QC/artifact operations, repair envelope, retry/cap and stop conditions. Code completion never implicitly authorizes a build, and a build never implicitly authorizes Release.
- Before every user-facing reply, persist a concise execution checkpoint to the active checkpoint in brain/operations/CHAT_TRANSFER.md and matching brain/operations/00_WORK_STATUS.md. Both paths must be included in the READY package's metadata allowlist. If either is missing, do not start the package until it is explicitly amended. Commit, fetch and verify exact read-back before replying.
- Persist outcomes, task state, exact SHAs/commits, validation evidence, blockers, current counter and next action only. Never store private reasoning or full chat transcripts. If persistence fails, report NOT SAVED.
- Physical hardware, firmware flashing/upload, serial/device control, power/load energization, production services, signing, release publication and irreversible external actions require separate explicit owner authorization and their own safety gates. A repository task alone does not imply them.
- Review the full diff, prove every changed path is allowlisted, verify read-back and exact final SHAs, and record actual checks and NOT-RUN/BLOCKED evidence.

## 3. Child-local workflows remain distinct — DEC-BRAIN-017

Parent-as-team execution does not merge the Child repositories or remove their independent local lanes. The Parent coordinates only the exact repositories, phases and operations named in its current READY package.

Each registered Child retains three independent conversations:
- **Diskusi!** — full-repository read; decision, research and memory lane. It writes canonical discussion checkpoints, status/memory records, approved task packets and decision records only. It does not implement App/Firmware code, edit App build workflows, run builds or trigger external effects.
- **Eksekusi Code Full!** — consumes CODE_WORK_PACKAGE and may implement the complete task-scoped repository objective, including App/Firmware source, tests, documentation, configuration, scripts and workflows explicitly listed in the package.
- **Eksekusi Build App!** — remains Child-local, consumes BUILD_APP_TASK, executes Flutter/Android dependency, formatter, analyzer, tests, build, QC and artifact checks; minimum build-blocking repairs are allowed only for exact task-declared WRITE_OBJECTIVE/WRITE_SCOPE. WRITE_SCOPE=NONE is run-only; otherwise use a task-declared 1–3 MAX_REPAIR_CYCLES (default 3). It is not a feature lane or publishing lane.

All three roles read the full repository. A Parent READY work package is the single authorization for its exact named cross-repository paths; no duplicate Child approval or local READY slot is needed for that package. Other Child work continues under its own local task packet.

The package must record exact source SHA/tree, workflow/trigger, expected artifact, QC gates, WRITE_OBJECTIVE, exact WRITE_SCOPE, retry marker/cap, exclusions, evidence and stop conditions. Build App must not weaken tests, hide failures, add features, change requirements, change dependencies/lockfiles or touch Firmware. Signing, secrets, token permission changes, release/publication, production, destructive operations, hardware, serial/device/GPIO, flashing and physical work require separate explicit authorization.

### Build App request routing from Parent Diskusi

Parent Diskusi prepares the build phase in the coordinated Parent package when the owner asks the Parent team to execute it. When an owner requests "Build App" from Parent Diskusi:

- Identify the target Child repository and load its live manifest, status, active checkpoint, Build App task, workflow and source-validation evidence.
- If the Parent package will execute the build, record the exact source SHA/tree, phase dependency, workflow/trigger, expected artifact, build/QC gates, WRITE_OBJECTIVE, exact WRITE_SCOPE or REPAIR_ALLOWLIST, retry/cap semantics, exclusions and stop conditions. Parent Eksekusi then performs the named Code Full and Build App phases as one team work order.
- If the owner instead wants Child-local execution, a complete `BUILD_APP_TASK` may be routed to that Child's dedicated `Eksekusi Build App!` conversation using its current starter and exact trigger payload. A completed linked Code Full task with `CODE_WORK_PACKAGE=NONE` is valid dependent-build provenance.
- If a Child task is `IN_PROGRESS`, continue only in its original Child Build App conversation unless a new Parent package explicitly names and supersedes that work; do not create a parallel executor or repeat an external side effect.
- If the task is `NONE`, `DRAFT` or `SUPERSEDED`, prepare a new task with a new ID only when the objective, source provenance, workflow trigger, acceptance, exclusions and repair scope are fully supported. Never revive a superseded ID.
- Use `WAITING_FOR_BUILD_TASK` for a missing Child-local packet and name the exact resolver. Use `BLOCKED` only for a real technical, permission, runner or external dependency. The Parent team may not infer a build phase from a Code phase or an artifact from source validation alone.

Firmware is manually compiled by the owner in ArduinoDroid. Report that as OWNER-MANUAL / NOT VERIFIED until owner evidence is supplied. The first non-empty starter line is the exact bare command token; each Child chat and counter remains separate. CODE_EXECUTION_TASK and APP_EXECUTION_TASK are retired names, not aliases.

## 4. Flutter default for Android/mobile companion Apps

Flutter is the default and required framework for Android/mobile companion Apps in every registered Child and future registered Child. A different framework requires explicit owner approval and a documented project-local exception with rationale and compatibility evidence. Flutter/Dart SDK and package versions remain pinned and tested per project; Brain does not impose a single global version. This standard does not apply to Firmware, embedded display drivers, non-mobile interfaces or explicitly required platform-native interop. Product UI, domain behavior, hardware boundaries and safety evidence remain Child-local.

## 5. Transfer prompts and live loading

Transfer prompts are stable loaders, not project documentation. They must point to brain/maps/REPOSITORY_LOAD_MANIFEST.md and the live repository structure. Do not duplicate hardware specifications, architecture descriptions, current task details or large source excerpts in a transfer prompt. The manifest points to folders recursively so source content may evolve without rewriting the prompt.

The manifest is a path map, not a permission grant. Load current canonical files and recursive folder contents from live main; preserve exact source provenance and do not infer missing facts.

## 6. Synchronization, evidence and closeout

- GitHub is durable shared memory. Parent and Child repositories are separate; each change requires its own verified commit and read-back.
- Record owner decisions, reusable findings and adoption outcomes in their canonical owners. Keep implementation evidence local and link it from Brain.
- Distinguish source inspection, static checks, tests, CI, builds, releases and physical validation. Never claim one as another.
- Update Parent checkpoint, Child checkpoints/statuses and the adoption matrix after the work is verified.
- Close only when every package acceptance criterion is met in every named repository. Otherwise record the exact blocker and partial state.

## 7. Role-specific prompt maximum per conversation

Each Parent conversation and every Child subchat uses its own local counter with the role-specific operating maximum of DEC-BRAIN-032: 10 owner/user messages for every `Diskusi!` chat and 5 for Parent `Eksekusi!`, Child `Eksekusi Code Full!` and Child `Eksekusi Build App!`. One separately submitted user message equals one prompt, even when it contains multiple instructions or concerns multiple repositories. Assistant responses and tool calls do not count.

A message in Parent Diskusi increments only the Parent Diskusi counter; a message in Parent Eksekusi increments only the Parent Eksekusi counter. Work on JE/LOGOS inside either Parent chat does not increment a Child counter. Each Child's Diskusi!, Eksekusi Code Full! and Eksekusi Build App! conversations continue counting independently. The first user message pasting each complete starter into its new conversation is 1/10 for `Diskusi!` and 1/5 for every execution role.

Append `PROMPT n/10 — STATUS` at the end of every `Diskusi!` response and `PROMPT n/5 — STATUS` at the end of every execution response. For `Diskusi!`, use NORMAL for 1–7, WARNING at 8, TRANSFER REQUIRED at 9 and LIMIT REACHED at 10. For an execution role, use NORMAL for 1–3, WARNING with complete handoff preparation at 4 and LIMIT REACHED at 5. Warn at the WARNING threshold; create a complete ready-to-paste Transfer Prompt at TRANSFER REQUIRED; at LIMIT REACHED, close only the current bounded request, report exact state and hand off. Do not start a new scope at the limit. Transfer includes source count and task/evidence state; the new conversation counter starts at 1/10 or 1/5 for its own role.

If a counter cannot be verified, say UNVERIFIED rather than guessing. The limit is an operating convention intended to reduce context growth; it is not enforced by the ChatGPT client and cannot guarantee freedom from lag or force-close.


## Owner-mandated repository alignment and Child role model — 2026-12-02

This rule supersedes older wording where it conflicts with the common Parent/Child layout.

- Parent, JE X FYZ and LOGOS S10 use the exact shared root skeleton and canonical relative paths in `docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md`.
- Parent has README-only `app/`, `firmware/` and `hardware/` indexes; no Child source, BOM or pin map is copied into Parent.
- Child Diskusi may edit every repository path except `app/**` and `firmware/**`.
- Child Code Full has full repository read/write access for the approved task. Product, safety and evidence limits remain binding.
- Child Build App is strictly repository read-only. It executes checks/build/QC only and never changes or commits files. Any defect requiring a file change returns to Code Full.
- No Build App repair allowlist or exception applies. `CODE_WORK_PACKAGE` precedes `BUILD_APP_TASK`.
- Structural cleanliness is mechanically checked. New/modified text uses UTF-8 without BOM, LF and exactly one final newline; Markdown has consistent hierarchy/indentation and no trailing whitespace.

## DEC-BRAIN-019 current role clarification
Parent Diskusi is global Child-Diskusi equivalent with full role-relevant cross-repository READ/WRITE and prepares the coordinated team package. Parent Eksekusi is the Parent-as-team equivalent to Child Code Full and Child Build App for exact named READY package phases, paths and operations; it may implement, source-validate, build/QC and verify artifacts when those phases are explicit. Child Build App remains Child-local and task-scoped for work outside the Parent package, with WRITE_OBJECTIVE/WRITE_SCOPE, exact changed-path accountability and a declared retry cap. Older Code Full-only and Parent-no-build sentences are superseded for current Parent packages; historical records remain immutable.


## DEC-BRAIN-021 — Unified Child App build and release lifecycle

All registered Child repositories use the same three dedicated conversations—Diskusi!, Eksekusi Code Full!, Eksekusi Build App!—with separate role-specific counters: 10 for Diskusi and 5 for each execution role. Do not create a Release subchat. Release, when separately authorized, stays in the existing Child Build App conversation and its counter.

The required sequence is:

`Diskusi → CODE_WORK_PACKAGE → Code Full source implementation → exact-SHA Source Validation SUCCESS → BUILD_APP_TASK → Build App QC / repair / APK artifact verification → (later, separately owner-authorized Release)`

Code Full push events may run source-quality CI only. They must not dispatch Build App or Release. The Child Build App lane owns its initial issue/owner-only workflow_dispatch trigger. An ordinary App push is a no-op for Build App; only a task-marked repair commit may re-enter Build App, and only when the same task is IN_PROGRESS, retries are enabled after a recorded failure, its exact commit marker matches, the complete diff is inside the task WRITE_SCOPE and the cycle cap remains.

Build App may autonomously diagnose and repair only observed task-relevant build blockers covered by the exact task WRITE_OBJECTIVE and WRITE_SCOPE. Exact path/operation entries are mandatory. The normal cap is 3 repair/revalidation cycles; 1–3 is task-declared, and WRITE_SCOPE=NONE is run-only with cap 0. One repair cycle may address multiple related in-scope failures before re-running all required checks. Workflow YAML and task checker must fail closed on ambiguous slots, unmarked changes, extra paths, expired retries and exceeded caps.

A completed Build App task proves only the named App build/QC/artifact gates. It is not a production Release. A later Release requires a separate owner authorization and exact artifact/source/version/tag/signing/channel acceptance in the same Child Build App chat. Existing project-local Release workflows may be retained; LOGOS Release remains unimplemented until its own release requirements and signing/distribution authorization exist. No Release is triggered from Source Validation or automatically after an APK build.

Project-local constraints remain binding. In particular, LOGOS remains a local simulator and no hardware, Firmware, BLE/network, device, serial, GPIO or physical action is implied.

## DEC-BRAIN-022 — Active owner-delegated Parent takeover

The latest explicit owner instruction may designate one Parent conversation as the single end-to-end executor for a bounded repository-family incident/takeover. When DEC-BRAIN-022 is active, the designated Parent conversation may coordinate and execute scoped work across Parent and registered Child repositories, including source/code implementation, source-quality CI, owner-gated App build/QC/artifact verification, and a separately owner-authorized Release. This supersedes ordinary role routing only for the named takeover and does not authorize unlisted paths or unrelated operations.

DEC-BRAIN-023 / BRAIN-JE-LOGOS-CLEAR-001 is historical consumed work and is not current authorization. Parent Eksekusi consumes exactly the current live READY Parent package identified by the status and active checkpoint; never revive a historical or exhausted package. Record exact repository/path/operation scopes, evidence, task states, and handoffs in canonical checkpoints. A failed run is diagnosed from its actual log; do not repeat it unchanged. Create a new scoped task and exact-SHA validation after a source correction. Preserve separate Debug/Release, signing, firmware, device, hardware and physical safety gates. Hardware and physical work may remain blocked where no device, datasheet, measurement or bench evidence is available.

## DEC-BRAIN-023 — Parent Eksekusi designated owner-delegated JE/LOGOS end-to-end executor

- Date: 2026-12-07 (Asia/Jakarta).
- Status: OWNER-DECIDED — the owner's latest explicit instruction designates the existing Parent Eksekusi! conversation to execute all actionable JE X FYZ and LOGOS S10 software/App/build work from Parent, with one READY package BRAIN-JE-LOGOS-CLEAR-001.
- Designation: Parent Eksekusi is the single writer and executor for this bounded package. Parent Diskusi prepares the decision, exact handoff and durable evidence; it does not execute the Child code, build, workflow or release actions in this package. Child conversations must not concurrently modify or trigger the named tasks. Preserve independent Parent and Child conversation counters.
- Exception: For this package only, Parent Eksekusi may perform exact-scope source/workflow/test implementation, source-quality CI, owner-gated App Build/QC/artifact verification, and the previously owner-authorized JE signed GitHub Release after every Debug Build and release gate passes. This is a narrow exception to DEC-BRAIN-019/021 ordinary routing; it does not grant unlisted paths or future general build authority.
- JE: the descriptive task-heading parser correction is already present on main at 0697991672d0fad8aa86fc3f3bab486c5c70858f; Documentation Validation run 47677941977 / job 146171998140 and Flutter Source Validation run 47677942097 / job 146171998396 both succeeded on that exact SHA. The push-triggered Debug workflow run 47677941966 was skipped by design and produced no APK. The prior task JE-DEBUG-APK-LATEST-001 and issue #52 are consumed history and must not be retried. Prepare a new task JE-DEBUG-APK-LATEST-002 against the exact validated source/tree; use a fresh owner-authored Debug trigger issue with the exact local workflow marker/schema; complete APK identity/QC, size, SHA-256 and round-trip verification. Only after Debug success may the existing separately owner-authorized JE release request be exercised through its existing signed Release workflow, targeting only the existing jexfyz-latest GitHub Release.
- JE repair authority: only for an actual failure of the new task, use the exact declared WRITE_OBJECTIVE/WRITE_SCOPE; currently anticipated repair paths are .github/workflows/jexfyz-app-debug-build.yml and tests/repository/test_je_app_workflow_contract.py. No broad app feature, dependency, signing, release-workflow, permission or secrets changes are implied.
- LOGOS: LOGOS-APP-DEBUG-BUILD-004 is already COMPLETED. Its Android Debug APK artifact was built and round-trip verified by run 47372455755 / job 145178660420; artifact 15860161922, one file, 157838350 bytes, SHA-256 8a4ab4a7dd243310a5be863150494e61f9e12571e6ee66d7ae2e67d57a461feb. Current main is fe108cd35003c4ce2c38977884bdbca43a57ad20; final Documentation Validation run 47577107679 / job 145852855537 succeeded. Audit exact app-source parity and preserve task 004 as COMPLETED; do not rebuild when app source is unchanged. LOGOS Release has no approved workflow or authorization and must not be created or published.
- Exclusions: no production-store upload, new signing secrets or key disclosure, permission/security escalation, firmware compile/flash, OTA/BLE/P1, USB/serial/GPIO/device access, power/load energization, hardware operation or physical/bench acceptance. LOGOS/JE hardware, Firmware and physical gaps must be itemized as BLOCKED/WAITING_OWNER with exact missing evidence; they must not be reported as software-complete.
- Exit: all in-scope software/source CI, JE Debug Build/QC/artifact, and (if all gates and existing signing prerequisites pass) JE GitHub Release are RESOLVED_VERIFIED; LOGOS App build remains evidence-verified; every out-of-scope hardware/Firmware/physical item is explicitly BLOCKED or WAITING_OWNER with a concrete resolver. Do not claim blanket repository completion while a gate remains failed, skipped, unavailable or unverified.


## Automatic Master Prompt compilation — DEC-BRAIN-027

Every ordinary owner request is automatically normalized into a role-aware Master Prompt before substantive work. The owner does not need a special prefix or template. The compiled instruction preserves the original intent and enriches it from live repository state, canonical policies, manifests, project profiles, checkpoints and task slots. For substantive work it resolves role, objective, exact repository/path scope, invariants/exclusions, ordered plan, repair envelope, acceptance evidence, GitHub persistence and response contract. For simple conversation it remains proportionate. The full generated prompt is shown only when requested, when it is the deliverable, or when a paste-ready cross-chat handoff is needed.

The Master Prompt adapts to the current Parent/Child lane and never switches lanes or expands authority. Parent and Child role boundaries, exact READY packages, task scopes, safety gates and effective GitHub permissions remain mandatory. Routine errors inside an execution task's pre-authorized repair envelope are handled by the matching execution lane; essential owner choices and genuine external/security/safety dependencies are reported as concrete blockers. Canonical specification: [MASTER_PROMPT_STANDARD.md](../operations/MASTER_PROMPT_STANDARD.md). Decision: [DEC-BRAIN-027](../registries/decisions/DECISION_LOG.md).


## DEC-BRAIN-026 — autonomous product execution for JE Cooler X and Logos FrostLink X

For these two product families, the three conversations remain separate: Diskusi plans and persists; Code Full implements and repairs within its CODE_WORK_PACKAGE; Build App builds/QCs and repairs within its linked BUILD_APP_TASK. Their execution prompts must be self-contained with exact repositories, path/operation scope, invariants, tests, workflow evidence, repair envelope and stop conditions. Routine in-scope failures are repaired by the matching execution lane without a return to Diskusi. New tasks have no arbitrary fixed repair-cycle cap, but every attempt must be based on an observed run/job/step failure, make a meaningful correction, and pass exact-SHA validation before the next stage. Stop for genuine external/permission/owner/security/safety/scope blockers, not routine errors. Preserve existing terminal/consumed task history.

## DEC-BRAIN-027 — automatic Master Prompt compilation

Before substantive work, convert each ordinary owner message into an internal Master Prompt using the current live repository and the active role. Preserve owner intent; include the objective, project context, exact scope, constraints, phase plan, repair envelope, acceptance/evidence, GitHub memory and response contract. Use a proportional compact prompt for ordinary discussion; do not display the full prompt unless requested or needed as a handoff. The compiler never changes the active lane or expands the authorization. See [MASTER_PROMPT_STANDARD.md](../operations/MASTER_PROMPT_STANDARD.md).


## 4. DEC-BRAIN-028 — one-prompt autonomous recovery and closeout

A failure label is not a handoff. Every `BLOCKED`, `FAILED`, `ERROR`, `SKIPPED`, timeout or preflight failure starts evidence collection, root-cause isolation and recovery in the active lane. The owner must not be asked to return to Diskusi or resend a prompt for routine technical defects.

Parent Eksekusi diagnoses and repairs all routine in-scope Child implementation, CI, source-validation and Build App failures covered by its live Parent package. It continues through all dependent phases whose prerequisites pass. Child Code Full / Build App does the same within its current local task. Parent Diskusi fixes its own discussion-owned repository/governance defects but remains planning-only for Child implementation and builds; this policy never changes lanes or grants execution authority to Diskusi.

When a routine root cause requires an additional exact repository-local path to fulfil the same approved objective, the active execution lane records and commits a recovery-scope amendment listing exact paths and operations, root-cause evidence, necessity, risk, exclusions and regression checks **before** writing there. This bounded owner-delegated amendment does not permit wildcard paths or changes to product requirements/behavior, security/trust, permissions/secrets, app identity/signing/Release, firmware, hardware, physical safety or irreversible external effects. Existing task caps, terminal states and consumed triggers are not reopened.

A task can be closed only after all authorized and independent work is completed and revalidated on exact SHAs, or after a proven external/owner/security/safety dependency makes the remaining gate impossible to resolve safely. The latter is recorded as PARTIAL / BLOCKED with one concrete resolver; it is not sent back to Diskusi as an approval relay. See DEC-BRAIN-028 in the global decision log and section 6 of the canonical Master Prompt Standard.

## Historical DEC-BRAIN-030 — former family-wide Agent topology (superseded by DEC-BRAIN-031)

DEC-BRAIN-030's one-chat-for-the-whole-family routing is historical and superseded by DEC-BRAIN-031. Retain the valid interoperability rules: a repository Agent has one monotonic owner-message counter across only that repository's internal modes, with no fixed 10-message cap and finite platform limits; Agent counters remain independent from all ChatGPT counters; GitHub is the shared durable task/checkpoint layer.

The current Agent topology is one independent Agent conversation per actual Git repository. Brain-Memory's Agent is Parent-only; each JE/LOGOS repository has its own local Child Agent. The Parent Agent can coordinate Child work only through one exact live READY Parent package. Each Child Agent is confined to its own repository. No global family Agent, cross-repository identity, implicit permission, inter-Agent messaging or role-based Agent subchat exists.

The ChatGPT topology remains unchanged: two Parent conversations and three Child conversations per registered JE/LOGOS repository, each with an independent role-specific owner-message lifecycle under DEC-BRAIN-032 and its existing role-matched starter. Both surfaces use canonical GitHub task slots, task packages, exact repository/path/operation scope, validation gates, evidence and safety boundaries. The Agent interface does not merge repositories or grant authorization.


 
## Repository-scoped AI Agent interface — DEC-BRAIN-031

One independent AI Agent conversation is bound to each actual Git repository. Brain-Memory's Agent is Parent-only with internal Parent Diskusi and Parent Eksekusi modes. Each registered Child repository has its own Agent prompt/state/counter and applicable local modes (Diskusi, Code Full, Build App and local Firmware when relevant). No global family Agent or role-based Agent subchats exist.

The Parent Agent coordinates Child work only through one exact live READY Parent package. It can operate on a Child repository only for exact task, phase, path, operation and gate entries in that package. Child work outside the package remains local to that Child's Agent/ChatGPT lane. Each Child Agent is repository-bound. Preserve local task slots, product identity, local policies, security, Firmware, hardware and physical-safety boundaries.

Each repository's Agent counter is monotonic and has no fixed 10-message cap; all owner messages count once across the repository's internal modes and platform limits remain binding. State starts with CHAT_CREATED=false, SESSION_STATUS=NOT STARTED, PROMPT_COUNTER=0 and ACTIVE_MODE=NONE. This adoption creates no Agent chat. ChatGPT remains two Parent chats and three Child chats per registered repository, each independently capped by DEC-BRAIN-032 — ten owner messages for `Diskusi!` and five for every execution role — with the existing starters.

The old DEC-BRAIN-030 global single-Agent routing above is superseded only for Agent topology. Its no-fixed-10 counter semantics, finite platform limits and ChatGPT split-chat interoperability remain in force.

## DEC-BRAIN-032 — role-specific ChatGPT prompt budgets

| ChatGPT conversation role | Maximum | Lifecycle |
|---|---:|---|
| Parent `Diskusi!` | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| Child `Diskusi!` (each registered Child) | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| Parent `Eksekusi!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |
| Child `Eksekusi Code Full!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |
| Child `Eksekusi Build App!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |

Every counter stays independent per conversation and is never reset, truncated or borrowed on adoption. An execution conversation verified below 5 keeps its count under the `n/5` denominator; one at or above 5 closes at the next safe response with a complete handoff; an unverified count is labelled UNVERIFIED. The per-repository AI Agent counter remains monotonic and uncapped. Task authorization, package scope, repository independence and all product, security, Release, Firmware, hardware and physical-safety gates are unchanged.
