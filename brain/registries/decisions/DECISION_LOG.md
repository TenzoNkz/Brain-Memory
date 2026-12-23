# Global Decision Log

This is the canonical log for owner decisions that govern Brain-Memory or its cross-project use. Project-specific technical decisions remain in their owning repositories.

## DEC-BRAIN-001 — Brain-Memory is the global memory repository

- Date: 2026-11-30 (Asia/Jakarta)
- Status: OWNER-DECIDED
- Decision: TenzoNkz/Brain-Memory is the central global memory and reusable intelligence repository for JE X FYZ, LOGOS S10 and future Tenzo repositories.
- Rationale: A new repository should inherit the shared engineering brain rather than independently recreating standards, prompts, knowledge and workflows.
- Consequence: Important reusable changes, decisions, discoveries and lessons are recorded here with provenance and links to project-local source records.

## DEC-BRAIN-002 — One conversation, two modes

- Date: 2026-11-30 (Asia/Jakarta)
- Status: OWNER-DECIDED
- Decision: Brain-Memory has exactly two user-facing commands, Diskusi! and Eksekusi!, used inside one continuing conversation/sub.
- Consequence: There is no separate Build App conversation or third permanent workspace mode in Brain-Memory. Specialized build and verification phases are tasks within Eksekusi! when explicitly authorized.
- Boundary: This decision applies first to the Brain-Memory workspace. JE X FYZ and LOGOS S10 local prompts currently describe three workspaces and require a separate adoption change before their behavior can be considered migrated.

## DEC-BRAIN-003 — Child Diskusi can directly update non-App/non-Firmware files

- Date: 2026-11-30 (Asia/Jakarta)
- Status: OWNER-DECIDED
- Decision: Diskusi! may directly modify repository files and code outside application source and firmware source. App source and firmware source remain protected from Diskusi edits and require Eksekusi!.
- Included examples: documentation, memory, tests that are not App/Firmware source, scripts, tooling, repository configuration, CI workflows and metadata, subject to the owner's scope and repository authority.
- Consequence: Documentation and eligible repository/tooling maintenance do not need to be diverted into a separate code-execution mode. Do not misclassify App/Firmware source as general repository files.

## DEC-BRAIN-004 — JE X FYZ is the initial process reference, not a product template

- Date: 2026-11-30 (Asia/Jakarta)
- Status: OWNER-DECIDED
- Decision: Extract reusable governance, memory, engineering, QA, evidence and workflow capabilities from JE X FYZ as the initial reference for the global Brain.
- Consequence: LOGOS S10 and future repositories may inherit the process patterns after adaptation. They must not inherit JE-specific product code, framework, hardware, protocol, electrical, OTA or release assumptions.

## DEC-BRAIN-005 — One Brain, Multiple Bodies

- Date: 2026-11-30 (Asia/Jakarta)
- Status: OWNER-DECIDED
- Decision: Each new repository should inherit the same global core intelligence while retaining an independent project profile, local requirements, implementation and evidence.
- Consequence: Reusable improvements can flow from Brain to bodies; verified general lessons from bodies can flow back to Brain. A project-local change is not automatically global.

## DEC-BRAIN-006 — Commit-based explicit synchronization until automation exists

- Date: 2026-11-30 (Asia/Jakarta)
- Status: OWNER-DECIDED / OPERATIONAL LIMIT
- Decision: Treat synchronization as explicit and commit-pinned until a synchronization mechanism is implemented and verified.
- Rationale: Updating Brain-Memory does not, by itself, modify other GitHub repositories.
- Consequence: Never claim JE X FYZ, LOGOS S10 or a future repository has adopted a Brain update until the local pointer/policy change is committed and read-back verified.


## DEC-BRAIN-007 — Parent Brain with mandatory shared intelligence across all child repositories

- Date: 2026-11-30 (Asia/Jakarta)
- Status: OWNER-DECIDED
- Decision: Brain-Memory is the Parent Repository and canonical Shared Brain. JE X FYZ, LOGOS S10 and every future registered project are Child Repositories. Brain owns global governance, reusable knowledge, shared bug/tool/skill intelligence, common standards and cross-repository task coordination.
- Decision: Every child must contribute reusable bugs, root causes, solutions, skills, tool/plugin discoveries and process improvements upward to Brain. Brain must assess applicability across all registered children and distribute every applicable global lesson downward through coordinated, verified adoption.
- Decision: Compatible children must have equal access to the same applicable global intelligence. No child may silently opt out of or remain behind on an applicable global policy or shared finding. A child must report evidence-backed incompatibilities or blockers to Brain for central review.
- Decision: One parent work package in the Brain active checkpoint may authorize exact, enumerated documentation or implementation paths across multiple named child repositories; it is the single task authority for those exact paths. Local project facts, stricter safety requirements, current evidence and unlisted task scopes remain protected and must be reconciled.
- Rationale: Shared intelligence must improve the entire repository family, not only the repository where a lesson was discovered. The target is equal access to applicable global knowledge, not identical product code or technology.
- Operational boundary: Git repositories remain separate. Propagation is mandatory but commit-based and explicitly verified until tested automation exists. The owner remains the ultimate authority; no child is considered adopted or synchronized until its own change, pointer, read-back and validation evidence are recorded.

## DEC-BRAIN-008 — Parent and Child conversation topology are separate — 2026-11-30

- **Decision owner:** Project owner.
- **Evidence class:** OWNER-DECIDED.
- **Decision:** Brain-Memory (Parent Repository) has exactly one continuing chat with only `Diskusi!` and `Eksekusi!`. Each current Child Repository (JE X FYZ and LOGOS S10) uses three distinct subchats with three separate transfer prompts: `Diskusi!`, `Eksekusi Code!` and `Eksekusi App!`.
- **Scope:** Parent chat topology is Parent-local. Child prompt topology and execution lanes are child-local. Neither model is copied into the other repository class.
- **Shared Brain boundary:** Global standards, reusable intelligence, evidence rules and parent-led coordination are shared. Project-local prompt names, subchat count, Code/App lane responsibilities and local task slots are not global policy.
- **Implementation:** Update Parent governance and transfer prompt; update each child's Master Prompt, three transfer starters, task slots, navigation and status labels. Preserve local project-specific source and safety constraints.


## DEC-BRAIN-009 — Repository workflow and transfer-loading model — 2026-11-30

- Status: OWNER-DECIDED.
- Parent decision: Brain-Memory has one continuing chat. Parent Diskusi! is cross-repository research/planning only and may write only the Parent discussion/save-state section in CHAT_TRANSFER.md and the matching interaction snapshot in 00_WORK_STATUS.md. It may not modify any other Parent or Child file. Parent Eksekusi! implements the complete approved READY package across every named repository and exact allowlisted path.
- Child decision: Each Child keeps three separate subchats. Child Diskusi! may directly change ordinary repository files and non-App/non-Firmware code, but not App or Firmware implementation source. Eksekusi Code! owns Code/Firmware through CODE_EXECUTION_TASK. Eksekusi App! owns App through APP_EXECUTION_TASK and repairs fixable in-scope failures iteratively until acceptance or a genuine blocker.
- Transfer decision: Every repository has a canonical REPOSITORY_LOAD_MANIFEST.md. Transfer prompts point to this manifest and recursively loaded live folder scopes; they must not duplicate technical specifications, mutable project facts or source excerpts.
- Dispatch decision: Child Code/App prompts are sent once as the complete single message, without a separate command, task title or appended commentary. Only the Diskusi! Child starter accepts extra owner context.
- Authorization boundary: A READY Parent package may include Child App/Firmware/code paths only when exact paths and operations are enumerated. Child technical/safety rules remain binding. Physical, production, signing, release, flashing and device actions require separate explicit owner authorization and safety gates.
- Supersedes/clarifies: DEC-BRAIN-003 is limited to Child Diskusi; the old direct-edit permission does not apply to Parent Diskusi.
- Rationale: Separate planning from cross-repository implementation, keep Child work practical, and make continuity prompts load real current files rather than carry stale copied text.

## DEC-BRAIN-010 — Standard Child executor names and task slots — 2026-11-30

- **Status:** OWNER-DECIDED.
- **Decision:** Every currently registered Child uses three separate conversations: `Diskusi!`, `Eksekusi Code Full!` and `Eksekusi Build App!`, each with its own complete starter. The first non-empty line is the exact bare command token; no `@Thinking` prefix, duplicate command or appended task title is included.
- **Dispatch:** Code Full consumes only `CODE_WORK_PACKAGE`; Build App consumes only `BUILD_APP_TASK`. The slots are independent. `CODE_EXECUTION_TASK` and `APP_EXECUTION_TASK` are retired and are not aliases.
- **Ownership:** Code Full owns Firmware and explicitly assigned repository-Code/tooling work. Build App owns the complete mobile App, App-owned tests, assets, platform runner/configuration, dependencies and explicitly authorized build/QC/artifacts. Child Diskusi may maintain ordinary files/non-App/non-Firmware code but may not modify App or Firmware implementation source.
- **Boundary:** Brain-Memory remains one Parent chat with only `Diskusi!` and `Eksekusi!`. Child conversation topology never becomes a Parent mode. Local product, technical, release and stricter safety requirements remain binding.

## DEC-BRAIN-011 — Flutter default for Android/mobile companion Apps — 2026-11-30

- **Status:** OWNER-DECIDED.
- **Decision:** Flutter is the default and required framework for Android/mobile companion Apps in every registered Child and future registered Child.
- **Exception:** A different framework requires explicit owner approval and a documented project-local exception with rationale, product need and compatibility evidence. A legacy source tree or stale repository profile is not an exception.
- **Versioning:** Flutter/Dart SDK and package versions are pinned and tested independently in each project. This decision does not prescribe one universal SDK or package version.
- **Exclusions:** Firmware, embedded display drivers, non-mobile interfaces and explicitly required platform-native interop are not converted to Flutter by this decision.
- **Product boundary:** Shared framework practice does not transfer another project's App code, UI, protocol, hardware, localization, persistence, release or safety assumptions. Local product truth remains canonical.

## DEC-BRAIN-012 — Maximum 10 user prompts per conversation — 2026-12-01

- **Status:** OWNER-DECIDED.
- **Decision:** Every Parent and Child conversation is limited operationally to a maximum of 10 separately submitted owner/user messages. A single message counts once even if it includes several instructions or references multiple repositories.
- **Counter:** Keep an independent counter for each actual conversation. Assistant replies and tool calls are not counted. Parent discussion of Child work increments only the Parent counter; each Child lane has its own counter.
- **Markers and thresholds:** Append `PROMPT n/10 — STATUS` to every assistant reply. Prompts 1–7 are NORMAL; 8 is WARNING; 9 requires a ready-to-paste Transfer Prompt; 10 closes the current bounded request and requires handoff without opening a new scope.
- **Transfer:** The starter message in a genuinely new conversation is 1/10. Include the old conversation's last count and full task/evidence state in the handoff.
- **Uncertainty:** If count cannot be recovered, report UNVERIFIED rather than inventing it.
- **Purpose and limitation:** Reduce uncontrolled context growth and prompt timely transfer. This is a workflow convention, not a platform-enforced limit or guarantee against lag, stalls or app force-close.
- **Scope:** Applies to Brain-Memory and all currently/future registered Child repositories without changing their distinct conversation topology, task slots, authorization or safety boundaries.


## DEC-BRAIN-013 — One canonical Parent–Child repository architecture — 2026-12-01

- **Status:** OWNER-DECIDED.
- **Decision:** Brain-Memory and all registered Children use one shared root-purpose contract, a common relative `brain/` governance spine, and matching role-based paths for documentation, App, Firmware, hardware, tests, scripts, evidence, archives, skills and workflows.
- **Decision:** Each file has one canonical owner and purpose. Root directories remain clean navigators; no duplicate active authorities, orphan files, empty scaffolding or loose technical notes are retained after migration.
- **Decision:** Parent-only global registries live under the Parent governance tree. Children link to those registries and retain local product requirements, implementation, safety and evidence without copying global records.
- **Decision:** Both Child Flutter packages live entirely under `app/`. Firmware source deliverables are single `.ino` sketches intended for manual owner compilation in ArduinoDroid. Builds remain CI artifacts; evidence records provenance and checksums.
- **Migration:** Apply the authoritative standard in `docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md` through bounded, reversible, exact-SHA phases. Preserve archives and active task allowlists. A repository is not adopted until its own move, reference updates, validation, read-back and Parent adoption record are complete.
- **Boundary:** Structural consistency does not authorize changes to product behavior, requirements, UI, dependencies, hardware, safety, release, signing, flashing or physical operations.

## DEC-BRAIN-014 — Mandatory Child App/Firmware implementation transfer sequence — 2026-12-01

- **Status:** OWNER-DECIDED.
- **Decision:** New Child App/Firmware implementation work follows `Diskusi! → Eksekusi Code Full! → Eksekusi Build App!`.
- **Diskusi!:** May directly edit in-scope ordinary repository files and non-App/non-Firmware implementation code. It must not change App or Firmware implementation source or App-owned implementation/verification code.
- **Eksekusi Code Full!:** Owns the approved App implementation and Firmware `.ino` source package, consumes only `CODE_WORK_PACKAGE`, performs source-level validation and closes the exact-SHA implementation before issuing a build task.
- **Eksekusi Build App!:** Starts only after successful Code Full closeout, consumes only `BUILD_APP_TASK`, executes the actual App build/QC, and repairs fixable App-only failures within its explicit allowlist until acceptance passes or a genuine owner-only/out-of-scope blocker is recorded.
- **Firmware:** The owner manually compiles the delivered `.ino` file in ArduinoDroid. ChatGPT cannot claim ArduinoDroid compilation, flashing or physical verification without owner-provided evidence.
- **Legacy in-flight work:** Any task already in progress before this decision remains in its original conversation and allowlist. It must not be cancelled, reset, duplicated or re-scoped by adoption of this sequence.
- **Handoff:** Every transfer includes repository/branch, task ID, exact source SHA, task-slot state, changed-path allowlist, completed/remaining work, validation/evidence, limitations and one next action.

## DEC-BRAIN-015 — Two dedicated Parent conversations with independent counters and durable response memory — 2026-12-02

- **Status:** OWNER-DECIDED — confirmed by the owner on 2026-12-02 and adopted through the Parent governance migration.
- **Decision:** Brain-Memory uses exactly two dedicated, separate continuing conversations: `Diskusi!` and `Eksekusi!`. They are not modes or commands switched inside one conversation. Each has its own complete starter, independent 10-message counter, transfer lifecycle and recovery state.
- **Parent Diskusi!:** Dedicated research/planning conversation. Its only write boundary is the bounded `PARENT_DISKUSI_STATE_START/END` region in `brain/operations/CHAT_TRANSFER.md` plus the matching current snapshot in `brain/operations/00_WORK_STATUS.md`.
- **Parent Eksekusi!:** Dedicated implementation conversation. It consumes exactly one complete READY Parent package at a time and writes only the exact repository/path/operation allowlist. Every READY Parent execution package must include the active execution checkpoint in `brain/operations/CHAT_TRANSFER.md` and matching `brain/operations/00_WORK_STATUS.md` as mandatory per-answer persistence paths.
- **Durable response memory:** Before every user-facing Parent response, save a concise durable outcome/state note to the assigned GitHub checkpoint and status, commit and verify exact read-back. Store decisions, task state, exact SHAs/commits, evidence, blockers, counter and next action only. Do not store private reasoning or verbatim transcripts. A failed write/read-back must be reported as `NOT SAVED`.
- **Counters:** Parent Diskusi and Parent Eksekusi counters are independent; messages in one never increment the other. The starter message in each genuinely new conversation is 1/10. Child counters remain entirely separate.
- **Transfer lifecycle:** Diskusi prepares and records a complete READY package. The owner starts/continues the separate Eksekusi conversation by pasting its complete starter; Eksekusi reloads live repositories and consumes the one READY package. On closeout, future planning returns to the separate Diskusi conversation.
- **Child boundary:** JE X FYZ and LOGOS S10 keep their existing three distinct conversations and local task slots. No Child starter, task slot, product source, Firmware, hardware or local policy is changed by this Parent-topology decision.
- **Supersedes:** This decision supersedes only the Parent one-continuing-chat/topology clauses in DEC-BRAIN-002, DEC-BRAIN-008, DEC-BRAIN-009 and DEC-BRAIN-010. Their historical dates, records, rationale and Child-specific decisions remain preserved and in force where not superseded.
- **Rationale:** Separate planning and implementation context to reduce prompt-budget pressure, retain strict role boundaries, and make per-answer recovery possible without conflating two workspaces.

## DEC-BRAIN-017 — Parent-led shared-team execution across registered repositories

- Date: 2026-12-03 (Asia/Jakarta)
- Status: OWNER-DECIDED — explicitly approved by the project owner and adopted by this migration.
- Scope: Brain-Memory Parent, JE X FYZ and LOGOS S10; future registered Children adopt through their own bounded compatibility assessment. Parent remains exactly two dedicated conversations, Diskusi! and Eksekusi!.
- Decision: Parent is the central execution authority for registered repositories. One READY Parent package covers all named repositories and exact path/operation entries; no duplicate Child-local approval, task slot or owner prompt is required for that same package. Each repository receives its own commit, exact-SHA validation and read-back. No hidden or automatic synchronization is claimed.
- Decision: All Child roles have full-repository read access. Diskusi! is the decision and memory lane and may write canonical discussion checkpoints, status/memory, approved task packets and decision records only; it does not implement App/Firmware code, edit App build workflows, run builds or trigger external effects. Code Full consumes CODE_WORK_PACKAGE and may implement the full task-scoped repository objective. Build App consumes BUILD_APP_TASK, runs Flutter/Android build/QC/artifact checks and may make minimum build-blocking repairs only to exact paths and operations in the task's REPAIR_ALLOWLIST.
- Decision: Every BUILD_APP_TASK records exact source SHA/tree, BUILD_MODE, workflow/trigger, expected artifact, QC gates, REPAIR_ALLOWLIST, exclusions, evidence and stop conditions. MAX_REPAIR_CYCLES defaults to 3; a higher cap requires separate explicit task authorization. Unlisted paths are never implied.
- Decision: Every Child reports reusable bugs, root causes, fixes, discoveries, tools and process improvements to the Parent shared registries with exact provenance. Parent deduplicates findings, assesses applicability to every registered Child and records remediation or evidence-backed NOT_APPLICABLE/UNVERIFIED outcomes.
- Safety: This decision does not authorize release/publication, signing/secrets, GitHub permission escalation, new dependencies/lockfile changes, destructive data/schema operations, firmware flashing, serial/device/GPIO, load energization, production services or physical work. Those remain separately gated by explicit owner authorization and safety controls.
- Rationale: Replace conflicting role/path walls and repeated approval loops with one centrally coordinated team while retaining exact task scope, per-repository evidence and project-specific technical/safety truth.
- Supersedes: conflicting earlier active Parent/Child role clauses that make Child Diskusi path-restricted or Build App universally repository-read-only. Historical decision records and completed evidence remain immutable.

## DEC-BRAIN-019 — Parent global Diskusi/team-execution roles and task-scoped Child independence — clarified 2026-12-18

- **Status:** OWNER-DECIDED — the owner clarified that Parent Brain-Memory works as one coordinated team across named repositories.
- **Parent roles:** Parent Diskusi is equivalent to Child Diskusi across all named registered repos, with full role-relevant READ/WRITE for research, specifications, requirements, decisions, governance, documentation, task packets, scripts/tooling and memory; no folder deny-list. Parent Eksekusi is equivalent to both Child Code Full and Child Build App for exact READY Parent package phases, paths and operations and may perform source validation, App builds/QC and artifact verification when explicitly listed.
- **Child independence:** Each Child retains its three local conversations and task slots for work not named by the Parent package. A Parent package replaces duplicate approval only for its exact named work; it does not erase or silently absorb unrelated Child work.
- **App-build contract:** A Parent App/build phase must name the repository, source SHA/tree, workflow/trigger, exact build/QC/artifact gates, WRITE_OBJECTIVE, exact WRITE_SCOPE or REPAIR_ALLOWLIST, retry/cap semantics, exclusions and stop conditions. No build or artifact is inferred from source validation.
- **Child Build App writes:** Child Build App remains available for Child-local work outside Parent scope. A BUILD_APP_TASK may authorize minimum evidence-led repair through exact WRITE_OBJECTIVE and WRITE_SCOPE; WRITE_SCOPE=NONE is run-only with MAX_REPAIR_CYCLES=0; otherwise exact path/operation entries and a declared 1–3 cap (default 3) are mandatory. Retries require task IN_PROGRESS, evidence, marker and workflow diff validation.
- **Safety:** No implied feature authority, dependency/lockfile changes, Firmware, secrets, token escalation, signing, release/publication, production, device, serial/GPIO, flashing, energized loads or physical operations. Stricter project/product/safety invariants remain binding.
- **Precedence:** This clarification supersedes active Parent role and starter clauses that make Parent Eksekusi Code Full-only or reserve all Parent App/build execution to Child Build App. Historical records remain immutable; product-specific facts remain Child-owned.


## DEC-BRAIN-020 — Separate Child Code Full source validation from Build App trigger and artifact execution — 2026-12-04

- **Status:** OWNER-DECIDED — explicit owner clarification on 2026-12-04.
- **Scope:** All registered Children, with local workflow/title/token adaptation. Parent Brain-Memory, JE X FYZ and LOGOS S10. Parent Eksekusi and Child task-lane boundaries under DEC-BRAIN-019 remain in force.
- **Decision — Code Full / source CI:** Code Full changes and pushes may trigger the repository's source-validation/quality-control workflow (locked dependencies, formatter, analyzer, unit/widget tests and source contracts). This CI validates source; it does not build, package, sign or publish the Android App. A successful Code Full closeout or Source Validation completion MUST NOT by itself dispatch or automatically start the Child Build App workflow.
- **Decision — initial Build App trigger:** The matching Child `Eksekusi Build App!` lane owns the initial App build for Child-local work. When a current READY Parent package names the Parent team as executor, Parent Eksekusi may initiate the owner-authorized trigger or workflow_dispatch after verifying the package's exact source/tree provenance and gates. The issue payload or dispatch contract must be written verbatim in the package/task and include the exact task ID and expected source SHA; author/title/marker/task/source checks remain mandatory.
- **Decision — Build App repair cycle:** A Child repository may additionally use push events to automatically re-run Build App QC/build only for a task-scoped repair commit created by the Build App lane while the same task is `IN_PROGRESS`, retries are explicitly enabled after a real failing-step record, the exact task-specific commit marker is present, the full diff is inside `WRITE_SCOPE`, and the repair-cycle cap is not exceeded. An ordinary Code Full push or unmarked App push MUST skip Build App. This push-retry path is optional and only exists where the local workflow implements and tests all task gates.
- **Decision — role boundary:** Child Code Full source commits and Source Validation do not automatically start Build App. Parent Eksekusi may initiate and execute a Build App phase only when a current READY Parent package explicitly names the Child repository, source/tree provenance, task or equivalent build contract, trigger/workflow, build/QC/artifact operations and repair scope. Otherwise those operations remain in the matching Child Build App lane.
- **Evidence and current applicability:**
  - JE at source review SHA `c74f96cefaba35f363d522fd1699aab02b79a6f7`: `.github/workflows/jexfyz-app-validation.yml` runs source CI on selected `main` pushes; `.github/workflows/jexfyz-app-debug-build.yml` already supports owner-only `workflow_dispatch` and owner-authored `issues.opened/reopened`. Its Build App task had omitted the exact issue title/body and incorrectly described a `workflow_run` after Code Full success. The task handoff has been corrected locally; no issue or build was triggered by Diskusi.
  - LOGOS at source review SHA `5d4e21dc7c5b8bd5b09b42c2dc434b7d435ff586`: `.github/workflows/app-code-validation.yml` runs source validation on App pushes; `.github/workflows/app-validation.yml` owns the initial issue/dispatch build and explicitly skips ordinary pushes, allowing push-triggered Build App continuation only for marked task-scoped repairs after the task is `IN_PROGRESS`. Its Build App template already records owner issue title/marker and exact TASK_ID/EXPECTED_SOURCE_SHA payload. LOGOS therefore already conforms to the intended separation; its current Child task slots remain NONE/NONE and its superseded task 002/003 must not be revived.
- **Invariants:** Keep source CI, Build App and production Release separate. Preserve owner identity checks, exact source/tree/validation provenance, task slots, WRITE_OBJECTIVE/WRITE_SCOPE, repair marker/retry/cycle guards, artifact integrity and local product/safety boundaries. No release, signing, permission escalation, Firmware, device, BLE/P1, OTA or physical work is implied.
- **Rationale:** Prevent a Code Full success from unexpectedly generating an App artifact, while keeping Build App initiation automatic at the Child-owned task trigger and enabling safely gated automatic QC/build after permitted Build App repair commits.
- **Supersedes:** No prior role ownership is removed. This decision clarifies the trigger sequencing under DEC-BRAIN-014/017/019 and explicitly prohibits treating Source Validation success as an initial Build App dispatch.


## DEC-BRAIN-021 — Unified Child App build, repair and release lifecycle — 2026-12-05

- **Status:** OWNER-DECIDED — owner instruction received in Parent Diskusi on 2026-12-05.
- **Scope:** All registered Child repositories (currently JE X FYZ and LOGOS S10) and future registered Children after onboarding. Parent Brain-Memory retains its separate two-conversation topology.
- **Owner instruction:** Standardize the successful LOGOS-style Build App behavior across all Child repositories while preserving exactly three Child conversations and an independent maximum of 10 prompts per conversation. Preserve the ability to create a verified APK first and make a Release later.
- **Conversation decision:** Every Child has exactly `Diskusi!`, `Eksekusi Code Full!`, and `Eksekusi Build App!` as separate chats. No fourth Release chat. Each has a separate 10-message counter and its normal 8/9/10 warning-transfer-close lifecycle.
- **Code Full decision:** App implementation/source pushes invoke Source Validation/quality CI only. Code Full completion or Source Validation SUCCESS never starts a Build App workflow, creates an APK/AAB, or publishes a Release.
- **Build App decision:** The matching Child Build App chat consumes one exact READY BUILD_APP_TASK, uses the owner-authored issue payload or owner-only workflow_dispatch for initial execution, validates source/tree/Source Validation evidence, runs locked dependencies, formatter, analyzer, App tests, platform build/QC, and verifies exactly the expected artifact by identity, size, SHA-256 and byte-for-byte round trip.
- **Self-repair decision:** Build App owns minimum evidence-led repair for task-relevant App source/test/build-configuration defects when and only when exact WRITE_OBJECTIVE and exact WRITE_SCOPE authorize those paths/operations. The executor records a failing run/job/step, sets the same task IN_PROGRESS and retry YES, commits a unique marker, verifies the entire diff and re-runs source/QC/build. Normal maximum is 3 repair/revalidation cycles (task-declared 1–3); WRITE_SCOPE=NONE is run-only and has zero cycles. A single cycle may address multiple related defects. No infinite retries or broad directory wildcard.
- **Release decision:** APK build and Release are separate stages. The Debug APK artifact is non-publishing. A later Release is a separate explicit owner authorization, bound to the exact completed Build App evidence, source/artifact hash, version/tag, release notes/channel and signing identity/permissions where required. It remains in the same Child Build App chat; no fourth subchat. No Source Validation or APK completion automatically publishes anything.
- **Project applicability:** JE retains its project-specific signed production Release workflow as a separate stage; it must not be conflated with the Debug Build task. LOGOS remains an offline/local simulator and has no approved production Release workflow at this decision; Release remains NOT AUTHORIZED / NOT IMPLEMENTED until separately specified by the owner. Do not invent signing keys, credentials, distribution channel or hardware behavior.
- **Safety/security invariants:** No new dependency or lockfile changes, permission escalation, signing/secret change, Firmware, hardware, BLE/network, device/serial/GPIO, flashing or physical operation unless separately authorized. Existing product requirements and stricter local controls remain binding.
- **Adoption requirement:** Parent must issue one exact cross-repository work package to reconcile Child policies, starters, task templates/checkers/tests and Build App workflows. Keep existing task IDs/history immutable. Preserve a currently READY run-only task unchanged unless its exact packet is explicitly superseded by a new owner-authorized task; never rewrite task history.
- **Evidence class:** OWNER-DECIDED for the lifecycle/topology; SOURCE-INSPECTED for current repository differences; implementation adoption remains NOT-VERIFIED until exact commits, complete recursive trees, read-back and exact-SHA CI evidence are recorded in the adoption matrix.

## DEC-BRAIN-022 — Owner-delegated Parent end-to-end repository takeover

- Date: 2026-12-06 (Asia/Jakarta)
- Status: OWNER-DECIDED.
- Owner instruction: take over and clear all outstanding issues across Brain-Memory, JE X FYZ and LOGOS S10 from the designated Parent conversation, including source/code implementation and App build/QC work; do not route this takeover back to Child subchats or another Parent conversation.
- Designation: the currently active Parent Diskusi! conversation is the single coordinator and executor for takeover package BRAIN-PARENT-END-TO-END-TAKEOVER-001 until it is closed or the owner explicitly changes the designation. This is a narrow, owner-authorized exception to the ordinary Parent Diskusi / Parent Eksekusi / Child Code Full / Child Build App division. It does not move or merge conversation counters.
- Authority: for the active takeover package, Parent Diskusi may perform the necessary scoped repository changes across Parent and registered Children, including App/workflow/test code changes, source validation, owner-triggered Debug Build/QC/artifact verification, and an already separately owner-authorized project Release after its prerequisite gates pass. Use a documented per-repository objective, exact path/operation scope, acceptance criteria and stop conditions; preserve immutable history and serialize writes.
- Single-writer rule: Parent Diskusi is the only active executor for this takeover. Parent Eksekusi and all Child conversations must not independently edit or trigger the same named task while the takeover is active. Their stored checkpoints/counters remain preserved and are not evidence of a running process.
- Build rule: Parent Diskusi may initiate a project-local owner-gated Build App workflow directly after exact-SHA Source Validation and required documentation/workflow checks pass, using the current repository's strict task payload and GitHub owner guard. Do not create duplicate issues or repeat a failed run without a new source/task revision. A build is complete only after APK identity/QC, artifact count, size, SHA-256 and byte-for-byte round-trip evidence pass.
- Release rule: Debug APK and Release remain distinct. JE's existing owner-approved Release request applies only to JE and only after successful Debug Build/QC and the signed Release workflow's certificate/asset gates. LOGOS has no Release authorization or release workflow; do not invent one.
- Protected operations: this decision does not authorize unverified hardware energization, physical testing, serial/GPIO/device control, Firmware flashing, OTA/BLE/P1, production store upload, new signing secrets, credential disclosure, destructive changes or security/permission escalation. These remain separately gated and require suitable owner inputs/evidence.
- Evidence rule: label source inspection, unit tests, Source Validation, Documentation Validation, Build/QC, published artifacts, signed Release and physical/bench results separately. Never claim the entire repository family is clear while any required gate is failed, skipped, unverified or physically blocked.
- Exit: close the takeover only when all actionable software/governance/build issues in the named scope are either RESOLVED_VERIFIED or explicitly BLOCKED/WAITING_OWNER with the exact missing evidence and a durable owner handoff.

## DEC-BRAIN-023 — Parent Eksekusi designated owner-delegated JE/LOGOS end-to-end executor — 2026-12-07

- Status: OWNER-DECIDED — the owner's latest explicit instruction designates the existing Parent Eksekusi! conversation to execute all actionable JE X FYZ and LOGOS S10 software/App/build work from Parent, with one READY package BRAIN-JE-LOGOS-CLEAR-001.
- Designation: Parent Eksekusi is the single writer and executor for this bounded package. Parent Diskusi prepares the decision, exact handoff and durable evidence; it does not execute the Child code, build, workflow or release actions in this package. Child conversations must not concurrently modify or trigger the named tasks. Preserve independent Parent and Child conversation counters.
- Exception: For this package only, Parent Eksekusi may perform exact-scope source/workflow/test implementation, source-quality CI, owner-gated App Build/QC/artifact verification, and the previously owner-authorized JE signed GitHub Release after every Debug Build and release gate passes. This is a narrow exception to DEC-BRAIN-019/021 ordinary routing; it does not grant unlisted paths or future general build authority.
- JE evidence: the descriptive task-heading parser correction is present on main at 0697991672d0fad8aa86fc3f3bab486c5c70858f; Documentation Validation run 47677941977 / job 146171998140 and Flutter Source Validation run 47677942097 / job 146171998396 both succeeded on that exact SHA. Push-triggered Debug workflow run 47677941966 was skipped by design; no APK exists from that run. Prior task JE-DEBUG-APK-LATEST-001 and issue #52 are consumed history and must not be retried. Prepare task JE-DEBUG-APK-LATEST-002 against the exact validated source/tree; create a fresh owner-authored Debug trigger with the exact local marker/schema, and complete APK identity/QC/size/SHA-256/round-trip verification. Only after Debug success may the previously owner-authorized JE release request be exercised through the existing signed Release workflow, targeting only existing jexfyz-latest.
- JE repair authority: only for an actual failure of the new task, use the exact declared WRITE_OBJECTIVE/WRITE_SCOPE. The anticipated repair paths are .github/workflows/jexfyz-app-debug-build.yml and tests/repository/test_je_app_workflow_contract.py. No broad App feature, dependency, signing, release-workflow, permission or secrets change is implied.
- LOGOS evidence: LOGOS-APP-DEBUG-BUILD-004 is already COMPLETED. Build run 47372455755 / job 145178660420 succeeded; artifact 15860161922 remains unexpired, name logos-s10-ultra-debug-apk, one artifact ZIP of 79,119,420 bytes. Prior round-trip evidence records the APK payload as 157,838,350 bytes with SHA-256 8a4ab4a7dd243310a5be863150494e61f9e12571e6ee66d7ae2e67d57a461feb. Current main is fe108cd35003c4ce2c38977884bdbca43a57ad20; final Documentation Validation run 47577107679 / job 145852855537 succeeded. Audit exact App-source parity and preserve task 004 as COMPLETED; do not rebuild if App source is unchanged. LOGOS has no approved Release workflow or authorization.
- Exclusions: no production-store upload, new signing secrets or key disclosure, permission/security escalation, Firmware compile/flash, OTA/BLE/P1, USB/serial/GPIO/device access, power/load energization, hardware operation or physical/bench acceptance. Itemize hardware/Firmware/physical gaps as BLOCKED/WAITING_OWNER with the missing evidence; do not call them software-complete.
- Exit: all in-scope software/source CI, JE Debug Build/QC/artifact, and (if existing signing prerequisites and release gates pass) JE GitHub Release are RESOLVED_VERIFIED; LOGOS App build remains evidence-verified; every out-of-scope hardware/Firmware/physical item is explicitly BLOCKED or WAITING_OWNER with a concrete resolver. No blanket repository completion claim while a gate remains failed, skipped, unavailable or unverified.

## DEC-BRAIN-025 — Kotlin/Compose successor repositories for JE Cooler X and Logos FrostLink X — 2026-12-11

- **Status:** OWNER-DECIDED — the owner directs a full application rebuild for both product families and names the new repositories below.
- **JE Cooler X target:** TenzoNkz/JE-Cooler-X-NewRepo (main). Live inspection found a public, owner-administered repository containing only its initial README.md.
- **Logos FrostLink X target:** TenzoNkz/Logos-FrostLink-X-NewRepo (main). Live inspection found a public, owner-administered repository containing only its initial README.md.
- **Initial migration source scope:** the two legacy App/project repositories named in this decision. Any separate firmware-artifact or older predecessor repository discovered later requires its own inventory, ownership check and explicit path scope; it is not implicitly included.
- **Legacy source bodies:** TenzoNkz/JEXFYZ-App main e0483cfb78fef252fff6e49b315c76a95b7174eb (368-entry complete recursive tree) and TenzoNkz/Logos-S10-App main ea1e7b45971700d70d0c72f88f446a793134c0ef (282-entry complete recursive tree). Their current app/firmware/hardware evidence and deployed release history remain authoritative for the legacy products until a successor passes its explicit migration and cutover gates.
- **Platform decision:** Kotlin and Jetpack Compose are the owner-selected Android application technology for both successor targets. This is a narrow product-specific exception to the global Flutter default; it does not change the global default for other registered projects.
- **Platform boundary:** Jetpack Compose/Kotlin is the Android application stack. ESP32 firmware is a separate embedded deliverable and remains C/C++ using an independently selected Arduino-ESP32 or ESP-IDF toolchain. This decision does not translate ESP32 firmware into Kotlin or authorize a firmware rewrite, compile, flash, OTA, device or physical operation.
- **Migration rule:** Do not overwrite, delete, rename, archive or force-push the two legacy repositories during migration. Preserve their full Git histories and verified source revisions. Inventory every tracked path and classify it as active migration input, immutable legacy archive, shared governance pointer, superseded material, licensed asset, generated output or security-sensitive configuration. Import history into a clearly separated legacy archive area (prefer a history-preserving subtree/import) rather than merging Flutter files into the active Kotlin Android project. Do not copy credentials, signing material, private keys, tokens or machine-local data.
- **Canonical-authority transition:** The new repositories are registered successor targets only. The old repositories remain the current authorities for deployed app/firmware behavior, releases and hardware evidence until the successor's migration inventory, requirements, tests, build, compatibility, security and owner acceptance gates are complete. Avoid concurrent edits or split-brain task execution.
- **JE preservation gates:** Preserve and independently test the existing BLE/GATT/P1 wire contract, command/ACK semantics, telemetry parsing, session/reconnect ordering, persisted user data, Android background/foreground services, notification/monitor behavior, OTA interaction and existing firmware safety behavior. The legacy record docs/interfaces/BLE_APP_AUTH.md states that official-App identity authorization is BLOCKED / NOT IMPLEMENTED; the successor must not claim secure App-only authorization until the compatible firmware and trusted enrollment backend are designed and verified. Keep the existing jexfyz-latest release and signing identity unchanged; successor applicationId, upgrade-versus-parallel-install strategy and signing compatibility require explicit acceptance before any release.
- **Logos preservation gates:** Preserve the existing owner-selected ESP32-S3/Peltier, dual-TFT, touch, power, thermal, hydraulic, condensation and physical-safety records with their evidence classes and unresolved identity/rating gates. The current old Flutter specification describes an offline local simulator, not a hardware controller. Start FrostLink X with an explicitly labeled simulation mode and a transport boundary; do not enable BLE/Wi-Fi/device control until a versioned firmware protocol, authorization model, data/telemetry semantics, safe-state behavior and owner approval exist. Preserve the old Child task LOGOS-FW-TFT28-TOUCH-001 as separate legacy task history; do not duplicate, revive, or silently reassign it.
- **Build and release gates:** Each successor must have its own exact Android application identity, Gradle/Kotlin/Compose version catalog, reproducible build, unit/instrumentation/UI tests, static analysis, debug APK/QC and artifact provenance. Debug validation is not production release authorization. No new signing secret, production Firebase deployment, store upload, OTA or release is authorized by this decision.
- **Initial architecture direction:** Keep the repository root contract and place the standalone native Android Gradle project under app/ (Gradle wrapper and project settings inside that directory), with Kotlin source/tests/assets under the same project. Use a small, explicit domain/data/presentation boundary, Compose UI, lifecycle-aware state (ViewModel/StateFlow where justified), typed device/protocol interfaces and deterministic test fakes. Avoid speculative microservices, excess Gradle modules, unbounded dependencies or copying the old Flutter architecture literally.
- **Execution status:** This decision records direction and safeguards only. No legacy file has been moved; no new-repository scaffold, Kotlin source, firmware source, build workflow, issue, artifact or release has been created by this decision. A later execution package must name exact repositories/paths/operations, acceptance, evidence, dependencies, exclusions and recovery rules.
- **Evidence:** OWNER-DECIDED for the target repository names and Kotlin/Compose direction; SOURCE-INSPECTED for repository names, visibility, one-README target state, legacy tree counts and the current legacy App/firmware/hardware contracts. Migration completeness and target implementation remain NOT STARTED.


## DEC-BRAIN-026 — Three-lane product conversations, GitHub-first memory and autonomous bounded recovery — 2026-12-11

**Status:** OWNER-DIRECTED operating model for the JE Cooler X / JEXFYZ and Logos FrostLink X / LOGOS product families. This decision refines their project-local workflows; it does not change the global workflow for unrelated projects or the two-chat Parent Brain topology.

### Three independent product conversations

Each active product repository in these product families uses three distinct, continuing conversations with separate complete starters, counters, checkpoints and transfer prompts:

1. **Diskusi! — planning and durable plans only.** Owns requirements, research, decisions, architecture, change plans, exact work packages, acceptance criteria and discussion closeout records. It does not implement App/Firmware source, implementation tests, CI/workflow code, builds, release actions or physical operations. It must not become an approval relay for routine repairs already authorized by an execution package.
2. **Eksekusi Code Full! — implementation.** Consumes one current, complete CODE_WORK_PACKAGE. It autonomously inspects, implements, tests, diagnoses and repairs in-scope source/test/workflow defects, and commits the verified result. It does not dispatch the Android Build App pipeline unless a package explicitly names that as its job.
3. **Eksekusi Build App! — Android build and artifact delivery.** Consumes a linked BUILD_APP_TASK whose source SHA has completed the required Code Full/source validation. It runs the guarded Android pipeline, inspects failing jobs/steps, repairs App/build defects inside its pre-authorized repair envelope, revalidates every repair SHA, and repeats with a fresh task trigger where required. It verifies the APK and artifact provenance before closeout.

The three conversations are not modes inside one chat. Their counters and state are independent. Parent Brain remains exactly two coordinated team conversations, Parent Diskusi! and Parent Eksekusi!, under the global Master Policy. Parent Eksekusi may stand in for both Child execution lanes only inside an exact READY Parent package; this product-local decision must not be copied into unrelated projects.

### One-prompt autonomous execution

The owner directs execution lanes to treat one complete task prompt as an autonomous end-to-end run: do not pause for routine discussion, ask Diskusi to approve ordinary code fixes, or return intermediate questions when the repair is already authorized. For every failure, the executor should collect the exact run/job/step and failing evidence, identify the root cause, make the smallest safe correction within the task's authorized paths and repair envelope, add or update regression coverage, rerun the relevant validation on the new exact SHA, and continue until a verified terminal result is reached.

A task package must be written to support this autonomy. It must include objective, exact target repositories, allowed paths, operations, protected invariants, exclusions, acceptance tests, validation commands/workflows, artifact requirements, and a **pre-authorized repair envelope** that covers predictable adjacent failure paths. A failure within that envelope is an execution responsibility, not a reason to return to Diskusi. Each repair must be evidence-led; no blind retries, fabricated success or unbounded no-change loops. Use fresh task/issue triggers when the workflow consumes one-shot issue events; never reuse terminal or consumed issues.

The executor must finish with one of two honest terminal dispositions:
- **SUCCESS / VERIFIED:** all in-scope acceptance and exact-SHA evidence pass, with commit/run/artifact identifiers recorded; or
- **BLOCKED / EXTERNAL DEPENDENCY:** a concrete item prevents safe progress, with the exact evidence, dependency owner/type and actionable resolver recorded.

A genuine blocker is not a routine source or build error. Examples include missing GitHub/token permission, unavailable or revoked credentials, unavailable runner or exhausted quota, upstream outage, missing required owner product choice, protected scope expansion not covered by the package, a security/cryptographic design gap, or hardware/physical evidence that cannot be established in software. Do not ask Diskusi to solve these blockers; record them in the execution checkpoint and report them directly to the owner. Never invent access or claim that a user-level grant changes the effective permissions of the connected GitHub App/API.

### GitHub as canonical durable memory

GitHub is the canonical shared project memory, not the chat transcript. Record durable decisions, task state, source and tree SHAs, commits, validation runs, job/step outcomes, artifact IDs and SHA-256, defects and reusable fixes, blockers, exclusions, and next actions in the owning repository and the appropriate Brain registry.

Memory persistence is event-driven and must happen **before each assistant response**, not only when a conversation is closed. At closeout, each lane must also leave a complete concise handoff/checkpoint so the next chat can resume from GitHub alone: current task and terminal state, latest exact SHA/tree, all relevant validation evidence, artifacts/releases if any, changes made, remaining blockers, and next action. Fetch and read back every written record. On a failed write or failed read-back, mark the record NOT SAVED and never imply persistence. Do not store verbatim transcripts, private reasoning, access tokens, passwords, signing keys, private keys or unrelated sensitive information.

Child repositories keep product-local facts and implementation evidence; Brain keeps cross-project decisions and reusable findings with provenance and applicability. Cross-repository propagation is not magical: it is complete only after each named repository has received and verified its own commit. A GitHub Action or other synchronization automation may be called automatic only after it has been implemented, tested and its permissions/failure behavior verified.

### GitHub automation and least-privilege controls

Use GitHub capabilities where they improve repeatability: protected branches, topic branches/PRs, Actions, required exact-SHA checks, concurrency controls, fresh task issues/dispatch inputs, workflow artifacts, release assets and checksums, dependency/update automation, and machine-readable status where appropriate. Automate routine diagnosis, in-scope repair, validation, build, artifact QC and checkpoint commits where the configured connection and workflows support them. Pin third-party Actions, grant least privilege, avoid exposing secrets in logs, serialize writes to a repository, and preserve a complete audit trail. Do not add a self-modifying workflow, broad write token, automatic release or cross-repository synchronizer without an exact reviewed design and tests.

### Authorization and non-negotiable boundaries

The owner's full-access statement is recorded as authorization for high autonomy over ordinary GitHub repository work within explicit task scopes and the connected account's effective permissions. It does not create permissions the integration lacks, expose protected secrets, or make external/irreversible operations technically available. It does not waive source-of-truth, exact-SHA, security, hardware or physical-safety evidence.

For successor App tasks, the default Build App outcome is a verified Debug APK/artifact unless a task explicitly names an already approved release target and its signing/publication gates. Production publication, signing identity/key changes, secret creation/rotation, firmware flashing/OTA, BLE/device/serial/GPIO operations, electrical/load energization and physical testing remain separate explicit task/safety gates. The user instruction does not permit reporting an unverified software result as physical or production acceptance.

### Adoption and state

This decision sets the target operating model for JE Cooler X and Logos FrostLink X. Their two successor profiles must link this decision. Existing legacy repositories and their current local policies remain source authorities until inspected and updated through a bounded adoption package; no old repository, prompt, workflow or task is silently overwritten or migrated by this record alone. No code, app scaffold, workflow, task issue, build, artifact, release or physical operation is created by this decision.

**Evidence:** OWNER-DECIDED for the three-lane topology, Diskusi-only planning, and requested autonomy/GitHub-first persistence; existing Brain Master Policy SOURCE-INSPECTED for Parent/Child topology, exact-scope packages, per-response GitHub persistence, read-back and safety/permission constraints. Implementation of automation and adoption in all four product repositories remains NOT STARTED / NOT VERIFIED.


## DEC-BRAIN-027 — Automatic Master Prompt compilation from ordinary owner requests — 2026-12-11

**Status:** OWNER-DECIDED — the owner wants every ordinary, informal or shorthand request in the Brain-Memory, JE Cooler X / JEXFYZ and Logos FrostLink X / LOGOS conversation system to be automatically converted by the assistant into a complete, role-aware Master Prompt before substantive action.

### Owner-facing behavior

- The owner does not need to type `MASTER PROMPT:`, use a special command, complete a form or rewrite a rough request. Natural-language messages, brief phrases and shorthand are valid inputs.
- The assistant preserves the owner's intent and converts the request into a clear, precise, self-contained task instruction using relevant live repository context and prior owner decisions.
- The Master Prompt should normally be compiled and applied internally. Display it in full only when requested, when it is the intended deliverable, or when a complete paste-ready inter-chat handoff is required.
- For a simple conversational question, use a proportionate compact instruction; do not turn every casual message into an unnecessarily large work package.

### Required compilation fields for substantive work

Role/active lane; objective and measurable outcome; target project/repository/branch and live source context; exact scope and operations; invariants and exclusions; ordered work phases/dependencies; autonomous diagnostic and repair envelope; validation/acceptance and evidence; GitHub persistence and closeout; final response contract.

Use live canonical files, current branch HEAD/tree, project profile, load manifest, master policy, active checkpoint, task slots, requirements, source/tests/workflows and shared Brain standards to enrich the prompt. Preserve evidence classes and mark assumptions. Never invent repository state, source behavior, permissions, test results, artifacts or capabilities.

### Role-aware execution

- Parent Diskusi compiles requests into research, architecture/governance decisions, discussion artifacts and coordinated exact READY/DRAFT packages; it prepares the Parent team work and does not execute it.
- Parent Eksekusi compiles and executes one current READY Parent package as the Parent-as-team equivalent to Child Code Full and Child Build App. It may implement, source-validate, build/QC and verify artifacts only for exact named repositories, phases, paths, operations and gates.
- Child Diskusi compiles requests into plans, decisions, CODE_WORK_PACKAGE / BUILD_APP_TASK definitions and handoffs; it does not implement App/Firmware code, implementation tests or builds unless its local policy explicitly authorizes otherwise.
- Child Eksekusi Code Full and Child Eksekusi Build App remain independent local lanes for work not named by the Parent package.
- A Master Prompt never changes the active conversation or silently moves work to another execution lane. Parent Eksekusi may combine the two Child execution capabilities only inside the current exact READY Parent package; it never absorbs unrelated Child work.

### Ambiguity, recovery and limits

Proceed with safe, reversible, evidence-based defaults when intent is clear. Ask only for an essential owner choice when different interpretations materially alter product behavior, migration/data handling, app identity, signing, security, production release, hardware or irreversible scope. Routine in-scope source/build failures are not blockers and must be repaired autonomously by the relevant execution lane. Every execution instruction must have a concrete repair envelope, exact validation gates and terminal SUCCESS / VERIFIED or BLOCKED / EXTERNAL DEPENDENCY criteria. No blind retries, infinite no-change loops, unauthorized scope expansion or weakened gates.

### GitHub memory

The canonical standard is `brain/operations/MASTER_PROMPT_STANDARD.md`. Persist the durable compiled task definition in the appropriate work package/checkpoint, not as a verbatim transcript or private reasoning. Continue the GitHub-first rule: save concise durable state before each assistant response and at closeout; fetch/read back writes; preserve commit/run/artifact evidence; never store credentials or signing/private keys. Cross-repository adoption is complete only after each repository's own changes are committed and verified.

### Scope and implementation state

This decision applies to Brain-Memory Parent conversations and the JE Cooler X / JEXFYZ and Logos FrostLink X / LOGOS project families. Other projects require explicit adoption and are not silently changed. The decision itself does not create starters, workflows, Actions automation or implementation code. The standard document and successor project profiles are being updated; legacy child repositories still require separate inspection and bounded adoption. Parent remains two coordinated team conversations; each Child retains its independent local three-chat topology.

**Evidence:** OWNER-DECIDED for ordinary-prompt auto-compilation and role-aware Master Prompt behavior; SOURCE-INSPECTED for existing Parent/Child role separation, current task package contracts and GitHub memory requirements. Fully automated prompt starter deployment and per-child adoption remain NOT VERIFIED until the relevant repository commits and live starter read-backs are complete.


## DEC-BRAIN-028 — Autonomous blocked recovery, bounded self-amendment and one-prompt terminal completion — 2026-12-21

**Status:** OWNER-DECIDED — the owner directs the Brain system to resolve routine blockers autonomously in the active lane, without asking the owner to return to Diskusi, repeat a prompt or manually diagnose ordinary failures.

### Decision

1. A `BLOCKED`, `FAILED`, `ERROR`, `SKIPPED`, timeout, missing configuration or failed preflight label is a diagnostic signal, not a stop instruction, approval relay or terminal result.
2. The active execution lane must inspect exact evidence, isolate the root cause, apply the smallest safe correction, preserve/add regression coverage, revalidate the new exact SHA and continue every downstream phase whose prerequisites pass. Independent in-scope work must continue while one item is being resolved.
3. A necessary adjacent repository-local repair path may be authorized through a **recovery-scope amendment** before any write. The amendment must list exact repository, path and operation; evidence/root cause; why the path is indispensable to the same approved objective; risk/non-functional impact; regression/acceptance gates; and exclusions. Commit and read back that amendment before modifying the newly listed path. This is a bounded, explicit owner delegation; it is never a wildcard or silent expansion.
4. This delegation cannot change the objective or make material product/data/security/trust decisions, escalate permissions/secrets, alter app identity/signing/Release, authorize Firmware/device/hardware/physical operations, weaken safety controls, perform destructive changes or invoke irreversible external effects. Such operations retain their separate authorization gates.
5. Hard task retry caps, `retry=NO`, terminal tasks and consumed one-shot issues/workflow triggers remain immutable. A fresh successor task/trigger may be created only when the active owner-approved package already authorizes its creation and use. Never blindly repeat an unchanged SHA or consumed trigger.
6. Do not route ordinary technical failures back to Diskusi. Parent Diskusi continues to plan and own discussion artifacts; Parent Eksekusi handles the exact Parent package as the coordinated execution lane; Child execution lanes own their local packages. No lane switch is implied.
7. If a true external, permission, owner-decision, security or safety dependency remains, first exhaust safe alternatives and complete all other authorized work. Then close the task as PARTIAL / BLOCKED — EXTERNAL DEPENDENCY with exact evidence, attempted remedies, why no authorized workaround remains, the responsible dependency and one actionable resolver. Never leave a vague BLOCKED or unexplained IN_PROGRESS state.

### Meaning of one-prompt completion

A single owner prompt must be carried through all available diagnosis, authorized repair, validation, dependent phases, persistence and closeout in the same active conversation. SUCCESS / VERIFIED is the goal. Where an actual external/owner/security/safety gate makes full success impossible, the prompt still closes all recoverable work and leaves only a precise, evidence-backed external dependency; it must not stop early or ask Diskusi to rediscover the problem.

**Scope:** Global Parent Brain policy and all registered Child execution lanes, subject to stricter local safety and authorization controls. This decision does not merge chat roles, bypass the connected account's effective permissions or automatically authorize unrelated product operations.

**Canonical implementation:** `brain/operations/MASTER_PROMPT_STANDARD.md` §6; reflected in Parent policy, operating model, chat rules, entrypoints, load manifest and starters. Regression coverage: `tests/repository/test_master_prompt_contract.py`.

## DEC-BRAIN-029 — Family-wide Parent team work order across independent repositories — 2026-12-21

**Status:** OWNER-DECIDED — Brain-Memory Parent operates as one coordinated team capable of taking all actionable work across every repository in a named project family in one work order. JE and Logos remain independent product/repository bodies; they are not replaced, merged or reduced to a single repository.

### Owner intent and default interpretation

When the owner asks Brain/Parent to take over all tasks, all repositories, fix everything or clear all blockers for a named project family, interpret the request as a family-wide Parent team work order, not as a single-repository task and not as a request to send separate prompts to each Child chat. Inventory the complete named family: Parent records, each legacy product repository, each registered successor repository, every active task slot, current work-in-progress, open software/governance defects, dependencies, and owner/security/safety gates. Include every actionable item in the one coordinated plan; do not inspect only the most recently mentioned repository or next highlighted issue.

### One Parent team, two Parent lanes

- Parent Diskusi remains the planning, research, governance and package-preparation lane. It inventories the whole family, reconciles task ownership and dependencies, and prepares one complete family-wide READY Parent package (one coordinated READY Parent package for all named repositories). It does not silently switch into Child implementation, build or external-effect authority.
- Parent Eksekusi is the single coordinated execution lane for that package. It performs every explicitly named Code Full, source-validation, documentation-validation, App build/QC, artifact-verification and repository-governance phase across the named repositories in that same work order. Do not require a separate owner prompt, Child chat handoff or duplicate Child READY slot for exact work already authorized by the Parent package.
- One family-wide package may contain multiple independent workstreams and sequential gates. The package is not split into one package per repository merely because the Git repositories differ. Use the existing Parent execution conversation; do not open a parallel executor.

### Repository independence and execution discipline

- JE and Logos remain independent product bodies. Preserve each repository's own Git history/object format, application and firmware identity, local requirements, source of truth, project profile, task history, policy and safety constraints. The Parent work order does not merge, rename, replace, overwrite or permanently absorb any repository or its local team.
- A Parent package is the single global authorization only for its exact named repositories, task IDs, phases, paths, operations and gates. Maintain a per-repository workstream matrix with the live main HEAD/tree, local task state, exact allowlist, dependencies, acceptance tests, workflow/trigger provenance, artifact expectations and exclusions.
- Keep one verified commit/read-back and exact-SHA validation record per repository. Parallelize independent research, read-only inspections and cross-repository CI where safe; serialize writes within each Git repository and prevent Parent/Child executors from writing the same task concurrently.
- Child Diskusi, Code Full and Build App conversations remain available and independent for every task not named by the active Parent package. They are not retired or superseded by Parent teamwork. A Parent package needs no duplicate Child approval for its explicitly listed work.

### Autonomous completion and genuine blockers

Apply DEC-BRAIN-028 to every failure signal. A BLOCKED, FAILED, ERROR, SKIPPED, timeout or missing READY-state transition starts diagnosis in the active execution lane; it is not a routine handback. Repair every authorized issue, perform exact-SHA revalidation and continue independent/dependent phases. Preserve terminal tasks, hard retry caps, retry=NO, consumed triggers and all local safety gates.

All tasks means all currently actionable, authorized work in the named family, not wildcard write access or permission to bypass a real dependency. Keep material owner decisions, application identity/trust, credentials/secrets, signing/Release/publication, firmware flashing/OTA, hardware/device access, electrical/thermal/hydraulic safeguards and physical acceptance under their existing explicit gates. Complete all other work before reporting a genuine external/owner/security/safety dependency. Terminal outcomes are SUCCESS / VERIFIED for every included acceptance gate, or PARTIAL / BLOCKED — EXTERNAL DEPENDENCY with exact evidence and one actionable resolver; never claim full success while any included gate remains failed, skipped or unverified.

### Supersession and scope

This decision supersedes the single-executor-in-Parent-Diskusi lane exception recorded in DEC-BRAIN-022 for future work. It preserves DEC-BRAIN-022's owner-authorized cross-repository takeover intent, but returns execution to the standing two-lane Parent-as-team contract: Diskusi plans; Eksekusi coordinates and executes. It also clarifies DEC-BRAIN-017 / DEC-BRAIN-019 / DEC-BRAIN-028. No Child repository is merged, replaced or silently made dependent on another.

**Scope:** Brain-Memory and the currently registered JE X FYZ / JE Cooler X and LOGOS S10 / Logos FrostLink X repository families. The same family-wide interpretation applies to another registered family when the owner explicitly names it.

**Canonical implementation:** brain/operations/MASTER_PROMPT_STANDARD.md; Parent MASTER_POLICY.md, OPERATING_MODEL.md, CHAT_RULES.md, AGENTS.md, load manifest and transfer starters; regression test tests/repository/test_master_prompt_contract.py.

## DEC-BRAIN-030 — One-chat AI Agent with unified virtual roles and ChatGPT interoperability — 2026-12-21

**Status:** OWNER-DECIDED — the owner requests one AI Agent chat for all discussion and execution roles, while preserving ChatGPT's separate conversations to manage its 10-message context convention.

### Decision

1. Provide one canonical unified AI Agent prompt for the Brain-Memory project family. One persistent Agent conversation may internally emulate Parent Diskusi, Parent Eksekusi, Child Diskusi, Child Eksekusi Code Full and Child Eksekusi Build App. Role changes occur as virtual mode transitions within that same Agent chat; the Agent must not create one conversation per role or request duplicate owner prompts solely to change roles.
2. The one-chat interface does not change the underlying workflow or authority. The Agent must continue to use the same Parent/Child policies, registered repositories, task slots, Parent READY packages, exact path/operation allowlists, Code → Source Validation → Documentation Validation → Build App/QC → artifact acceptance sequence, evidence requirements and DEC-BRAIN-028 recovery contract. It may advance through dependent phases in one chat only when the owner request, active package/task state and all required gates authorize each phase.
3. Brain-Memory remains the Parent team coordinator across named repositories. JE and Logos remain separate product bodies and Git repositories with independent histories, source authorities, local requirements, policies, task slots, commits, validation evidence and product/security/safety constraints. One Agent chat is not a repository merger, ownership transfer, wildcard write grant, concurrent-writer grant or permission bypass.
4. The Agent maintains one monotonic prompt counter per Agent conversation across all virtual roles and repositories. Every separately submitted owner message counts exactly once; multiple instructions in one message still count once. Assistant responses, tool/connector activity and internal role changes do not count. The Agent counter has no fixed 10-message cap and is persisted in `brain/operations/AI_AGENT_SESSION_STATE.md`. Actual platform context, usage, tool, runtime and permission limits remain in force.
5. ChatGPT retains its current split-chat topology: Parent Diskusi and Parent Eksekusi remain separate; each registered JE/LOGOS Child retains Diskusi, Eksekusi Code Full and Eksekusi Build App as separate chats. Each actual ChatGPT conversation keeps its own maximum of 10 owner messages, independent counter and 8/9/10 lifecycle. Agent prompts do not increment ChatGPT counters, and ChatGPT prompts do not increment the Agent counter.
6. Agent ↔ ChatGPT switching uses the canonical GitHub task/checkpoint state. Handoffs preserve objective, repository/task/package IDs, source heads/trees, exact path allowlists, completed phases, validation/build/artifact run/job evidence, consumed retries/triggers, blockers and one next action. The destination always re-fetches live GitHub state and uses its own conversation counter; no phase is replayed and no task ID is reset.
7. The canonical Agent prompt and state file are part of the Parent governance spine. Registered Child local policies remain authoritative for product-specific work; this decision does not silently modify Child prompt topology or authorize any Child repository write.

### Canonical implementation

- `brain/operations/AI_AGENT_UNIFIED_MASTER_PROMPT.md` — one copy-ready Agent instruction covering Parent/Child virtual roles, end-to-end task flow, one-chat counting and cross-surface handoff.
- `brain/operations/AI_AGENT_SESSION_STATE.md` — monotonic Agent prompt count and durable current virtual-role/task state, independent from ChatGPT checkpoints/counters.
- Parent policy, operating model, chat rules, AGENTS entrypoint, Master Prompt standard, load manifest, ChatGPT transfer starter index and inventory are aligned.
- Regression coverage: `tests/repository/test_master_prompt_contract.py`; structural enforcement: `scripts/check_repository_layout.py`.

### Scope and non-goals

Applies to Brain-Memory and the currently registered JE X FYZ / JE Cooler X and LOGOS S10 / Logos FrostLink X family. This establishes an Agent interface adapter, not automated repository access, connector installation, Action/workflow creation, background execution, automatic cross-repository writes, release authorization or hardware/physical operation. The owner or platform must provide the Agent's actual repository/tool permissions.


## DEC-BRAIN-031 — one repository-scoped AI Agent per Git repository — 2026-12-21

**Status:** OWNER-DIRECTED — the owner requires one independent AI Agent conversation for each actual repository in the Brain-Memory/JE/LOGOS family, with one repository-specific prompt, state and counter per conversation.

### Decision

1. Create five independent Agent configurations: Brain-Memory Parent, legacy JEXFYZ-App, JE-Cooler-X-NewRepo, legacy Logos-S10-App and Logos-FrostLink-X-NewRepo. Each Agent is bound to its own repository. There is no single family-wide/global Agent chat and no role-specific Agent subchats.
2. The Brain-Memory Agent is Parent-only and internally selects Parent Diskusi or Parent Eksekusi. It coordinates Child work only through one exact current READY Parent package; it may act in a named Child repository only for the exact package task, phase, paths, operations and gates. Child work outside the package remains with that repository's independent local Agent/ChatGPT lane.
3. Each Child repository owns one local Agent chat. Its applicable Diskusi, Code Full, Build App and local Firmware modes (where applicable) are internal modes within that same repository chat. The Child Agent may not write another repository or assume cross-repository orchestration authority.
4. Every repository has its own `AI_AGENT_MASTER_PROMPT.md` and `AI_AGENT_SESSION_STATE.md`. Initial state is `CHAT_CREATED=false`, `SESSION_STATUS=NOT STARTED`, `PROMPT_COUNTER=0`, `ACTIVE_MODE=NONE`. The first separately submitted owner message after the owner actually creates that repository's Agent chat is prompt 1. Each counter is monotonic, counts every owner message once across internal modes and has no fixed 10-message cap; actual platform context, usage, tools, runtime and permission limits remain binding. This decision does not create any Agent chat.
5. Preserve DEC-BRAIN-030's counter semantics, actual platform limits and cross-surface GitHub task/checkpoint continuity. Its one-family-wide-Agent topology is superseded. ChatGPT topology is unchanged: two Parent conversations and three Child conversations per registered JE/LOGOS repository, each with a separate starter and independent maximum-10 owner-message lifecycle.
6. Keep repositories independent: separate histories, identities, local policies, task slots, validation evidence, commits and safety boundaries. Do not assume Agent-to-Agent communication, shared permissions, wildcard access or concurrent writes. Prompts compile ordinary requests through the canonical Master Prompt Standard and do not create authority.

**Canonical implementation:** Brain-Memory `AI_AGENT_MASTER_PROMPT.md`, `AI_AGENT_SESSION_STATE.md`, `AI_AGENT_REPOSITORY_MATRIX.md`, updated Parent policies/load map/ChatGPT starters and regression tests; each Child repository's corresponding local prompt/state and governance/test registration.

## DEC-BRAIN-032 — differentiated ChatGPT prompt limits by role — 2026-12-21

**Status:** OWNER-DIRECTED — the owner requires different ChatGPT owner-message maxima by role: every `Diskusi!` chat stays at 10, while Parent `Eksekusi!`, Child `Eksekusi Code Full!` and Child `Eksekusi Build App!` become 5.

### Decision

| ChatGPT conversation role | Maximum | Lifecycle |
|---|---:|---|
| Parent `Diskusi!` | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| Child `Diskusi!` (each registered Child) | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| Parent `Eksekusi!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |
| Child `Eksekusi Code Full!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |
| Child `Eksekusi Build App!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |

1. Count each separately submitted owner message once in its actual conversation. Assistant replies, tool calls and connector activity do not count. Each role keeps its own counter; Parent activity never increments a Child counter and one Child repository never increments another.
2. A complete starter message is prompt 1 in a genuinely new conversation. A handoff records the source count and the full task/evidence state; the destination starts at 1 under its own role maximum.
3. Adoption never resets, truncates or transfers an existing conversation's count. An execution conversation whose verified count is below 5 preserves that count under the new `n/5` denominator. One already at or above 5 closes at the next safe response with a complete handoff and begins no new scope. An unverified count is labelled UNVERIFIED and does not assume remaining capacity.
4. Every Parent and Child `Diskusi!` maximum remains 10.
5. The per-repository AI Agent chat introduced by DEC-BRAIN-031 is not a ChatGPT role chat. Its monotonic per-repository counter remains without a fixed 10- or 5-message cap across its internal virtual roles; the differentiated limits apply only to actual ChatGPT conversations and handoff destinations.
6. Preserve DEC-BRAIN-012's owner-message counting, independent counters, fresh-chat restart and non-platform-enforced safeguard rationale. DEC-BRAIN-032 supersedes only its universal 10-message maximum and 8/9/10 thresholds for the three execution roles.
7. Task ownership, READY packages, local task slots, repair envelopes, retry caps, workflows, source/docs validation, App build gates, Release/signing, Firmware, hardware, device, physical-safety and repository-independence boundaries are unchanged.

### Canonical implementation

- `brain/policy/MASTER_POLICY.md`, `brain/policy/OPERATING_MODEL.md`, `brain/policy/CHAT_RULES.md` and `AGENTS.md` carry the authoritative role matrix and lifecycle.
- `brain/operations/MASTER_PROMPT_STANDARD.md` §5.3 and `brain/operations/CHAT_TRANSFER_PROMPTS.md` carry the starter and prompt-count adapter; the Parent `Eksekusi!` starter is now `COUNTER: 1/5`.
- `brain/operations/AI_AGENT_MASTER_PROMPT.md` records the ChatGPT handoff budget while keeping the Agent counter uncapped; `brain/operations/AI_AGENT_UNIFIED_MASTER_PROMPT.md` remains deprecated history.
- `brain/registries/projects/ADOPTION_MATRIX.md` records the five-repository adoption; regression coverage is `tests/repository/test_master_prompt_contract.py`.

### Scope and non-goals

Applies to Brain-Memory and the four registered JE/LOGOS legacy and successor repositories. It changes only the ChatGPT prompt budget and lifecycle. It does not change task authorization, repository topology, task slots, workflows, App source, builds, artifacts, Release/signing, Firmware, hardware or physical operations.

## DEC-BRAIN-033 — Flutter is the first-party App framework for both JE/LOGOS successors — 2026-12-22

**Status:** OWNER-DIRECTED — the owner requires both successor Apps to return to Flutter/Dart because the native Kotlin/Jetpack Compose UI is too rigid. Reserved by `BRAIN-JE-LOGOS-FLUTTER-REVERSION-001` and appended at package consumption, after DEC-BRAIN-031 and DEC-BRAIN-032 were adopted.

### Decision

1. **Framework.** Flutter/Dart is the required first-party application framework for `TenzoNkz/JE-Cooler-X-NewRepo` and `TenzoNkz/Logos-FrostLink-X-NewRepo`. All first-party screens, navigation, presentation, application state, reducers, business/domain logic, protocol logic, persistence coordination and App-owned tests are Dart/Flutter. No Jetpack Compose screens, Kotlin ViewModels, Kotlin reducers, Kotlin UI state or first-party Kotlin application/domain logic remain.
2. **Android host boundary.** The Flutter Android embedding and generated Gradle configuration are permitted. The first-party Android entry point stays a minimum Flutter host, preferring a Java `FlutterActivity` bootstrap. Kotlin DSL used only as Gradle build configuration is not Kotlin application UI. Third-party Flutter plugins may contain their own native code. A custom first-party Android adapter is permitted only where a documented Flutter plugin cannot safely satisfy a required platform capability; it stays minimal, isolated behind a typed MethodChannel/EventChannel contract, and carries no product UI or domain decisions.
3. **Visual intent.** No mechanical language-only port. JE restores the established read-only legacy Flutter visual identity as its primary UI reference and does not invent a new visual language. FrostLink receives a deliberate dark Liquid Glass design system with real backdrop blur, not a conventional solid-card Material theme. Product identities stay separate.
4. **Legacy separation.** `TenzoNkz/JEXFYZ-App` and `TenzoNkz/Logos-S10-App` are read-only source/design references. No file move, branch change, history rewrite, repository merge or task-state change, and no wholesale copy. Asset provenance and licensing are recorded before any asset is copied.
5. **JE invariants.** Preserve application ID `com.horizontalzzz.jexfyz` with non-publishing Debug suffix `.debug`; official-App identity remains NOT IMPLEMENTED and fail-closed. Preserve BLE/GATT/P1 framing, synchronization, command/ACK mapping, telemetry semantics, reconnect ordering, voltage/Adaptive/Peltier/Fan interlocks, persisted settings, known-device state, 30-day local usage history, notifications, foreground connected-device work and opt-in floating monitor. Firmware-origin telemetry alone is authoritative; a simulated reading is never presented as device telemetry.
6. **FrostLink invariants.** Preserve application identity `com.horizon.logoss10ultra` with Debug suffix `.debug`; stay an offline/local-only simulator with exactly Control and Lighting destinations. No Bluetooth/BLE, network, USB, serial, GPIO, sensor, actuator, backend, account, analytics, permission, Firmware or device integration, and every generated value stays visibly labelled `SIM`, `SIM °C` or `SIM W`.
7. **Embedded boundary.** ESP32-C3 / ESP32-S3 firmware remains a separately governed embedded C/C++ deliverable. This decision authorizes no firmware edit, compile, flash, OTA, device session, electrical/load operation, hardware access, physical test or safety acceptance.
8. **Delivery boundary.** Each successor receives Flutter Source Validation and Documentation Validation on the same exact source SHA/tree, then a fresh task-gated non-publishing `.debug` APK build with artifact round-trip verification. Production signing, Release, AAB, store publishing, device install and cutover remain separate owner-authorized phases and are not implied by Debug acceptance.

### Supersession and preservation

- Supersedes the Kotlin + Jetpack Compose platform selection of DEC-BRAIN-025 for these two named successor Apps only. Every other provision of DEC-BRAIN-025, and all legacy repository authority, cutover gates, security, Firmware, hardware and physical-safety boundaries, remain in force.

### Canonical implementation

- Parent package `BRAIN-JE-LOGOS-FLUTTER-REVERSION-001` in `brain/operations/PARENT_EXECUTION_PACKAGE.md` carries the exact per-repository allowlists, stages and acceptance gates.
- JE successor records: `AGENTS.md`, `brain/policy/MASTER_POLICY.md`, `brain/memory/PROJECT_STATE.md`, `docs/architecture/APP_ARCHITECTURE.md` and `tests/repository/test_flutter_app_contract.py`.
- FrostLink successor records adopt the same decision when its migration stage runs.

## DEC-BRAIN-034 — JE private-sale distribution with a rotated signing identity — 2026-12-22

**Status:** OWNER-DIRECTED — at prompt 7 the owner selected option D, kept `TenzoNkz/Brain-Memory` and `TenzoNkz/JE-Cooler-X-NewRepo` intentionally public, and required the distributed APK to be hard to reverse engineer.

### Decision

1. **Distribution model.** JE Cooler X is distributed for the owner's own use and for sale to named buyers. No Play Store submission, no store listing, no store account and no store credential is required or authorized. Google Play publication remains out of scope.
2. **Repository visibility stays public.** The owner deliberately keeps both repositories public. Publication of a GitHub Release is therefore not a private channel, and this decision does not treat it as one. Distribution to buyers happens by sending the artefact file itself.
3. **Signing identity rotation.** The release signing identity recorded at `brain/registries/release-keys/je-cooler-x/release-signing.json` is treated as **compromised**: the keystore and both passwords were committed in clear text in a public repository. A new PKCS12 identity is generated, stored only in GitHub Actions repository secrets, and never committed. The leaked record is removed from the working tree and the repository stops using any keystore fallback in `release.yml`. Because no buyer holds an installed copy yet, rotation costs no upgrade continuity; this is recorded as the reason rotation must happen before the first sale.
4. **Artefact hardening.** The release lane must produce a build that is materially harder to reverse engineer than the current one, and must produce a **universal APK** so a buyer needs one file rather than an ABI guess. Concretely: R8 code and resource shrinking with an explicit keep-rule file, Dart AOT obfuscation with split debug info, and no secret, token, key or signing material inside the shipped artefact.
5. **Honest security boundary.** An APK delivered to a device can always be decompiled and patched by a determined attacker. This decision therefore promises a raised cost, not impossibility. It authorizes no anti-debug, root-detection, tamper-check or licensing scheme that could break a legitimate buyer's device, and it does not authorize a backend.
6. **Symbol handling.** De-obfuscation symbols are a private debugging aid. They must never be attached to a published release, because they would undo the obfuscation for anyone who downloads them.
7. **Preserved invariants.** applicationId `com.horizontalzzz.jexfyz`, Debug suffix `.debug`, BLE/GATT/P1 framing and command semantics, telemetry authority, interlocks, persisted settings and the fail-closed official-App identity boundary are unchanged. No Firmware, hardware, device, OTA, USB/serial/GPIO, physical-safety or cutover authority is created.
8. **Destructive actions reserved to the owner.** Rewriting public Git history, changing repository visibility, deleting a published release and rotating a secret a second time each require a separate explicit owner instruction.

### Canonical implementation

- Parent package `BRAIN-JE-LOGOS-FLUTTER-REVERSION-001`, section 15.9, carries the exact path authority, build flags, secret procedure and gates for this decision.
- JE records: `app/android/app/build.gradle.kts`, `app/android/app/proguard-rules.pro`, `.github/workflows/release.yml`, `app/pubspec.yaml`, `docs/validation/APP_VALIDATION_PLAN.md`.

## DEC-BRAIN-035 — the legacy JE X FYZ app is the product app again — 2026-12-22

**Status:** OWNER-DIRECTED — at Agent prompt 33 the owner chose Option A: "Saya mau A. kembalikan tampilan App ... persis 100%".

### Decision

1. **Shipping target.** The product application is the legacy Flutter JE X FYZ application in `TenzoNkz/JEXFYZ-App`, not a reproduction of it inside the successor. Appearance parity is 100 % by construction because the shipped code is that application's own code.
2. **Successor.** `TenzoNkz/JE-Cooler-X-NewRepo` and its public `v1.3.0` are frozen as history. They are not deleted, rewritten, force-reverted or unpublished by this decision. Whether the successor is later archived, resumed or decommissioned is a separate owner decision.
3. **Uninstall is expected.** The two applications carry different signing identities, so a device holding the successor app cannot install the legacy build over it. The owner is told this before the build, not after.
4. **Preserved consequences.** Firebase application check, the RTDB firmware-update check and `usage_statistics.dart` return with the legacy app. The successor's offline guarantees, its test suite and its release hardening do not carry over. Nothing in the legacy app's UI, assets, strings, icons, dependencies or protocol behaviour is redesigned; only the version identity changes.
5. **Version identity.** The rebuild moves `app/pubspec.yaml` and `app/lib/main.dart`'s `appVersion` constant from `1.0.0+3` to `1.4.0+7`, so the artefact supersedes the published successor line and can be updated in future.
6. **Signing identity is an owner decision and is still open.** Either the existing legacy identity `DD6CA6BE…C2E2E0E0` is reused, which keeps upgrade continuity for a device that still holds the legacy app and depends on the `ANDROID_KEYSTORE_BASE64` secret still existing, or a fresh identity is generated for the legacy lane under DEC-BRAIN-034's procedure. No keystore, secret or credential moves between repositories.
7. **Preserved invariants.** applicationId `com.horizontalzzz.jexfyz`, BLE/GATT/P1 framing and command semantics, telemetry authority, interlocks, firmware and hardware boundaries, the fail-closed official-App identity state, Release publication authority and every owner-operated device boundary remain unchanged. No Firmware, hardware, OTA, USB/serial/GPIO, physical-safety or store-publication authority is created.

### Canonical implementation

- Parent package `BRAIN-JE-LEGACY-SHIP-002`, sections 5 to 8, carries the exact paths, gates, exclusions and the open signing decision.
- Superseded: `BRAIN-JE-LEGACY-UI-RESTORE-001`. It must not be consumed or revived.
- Research input that stays valid: `docs/design/LEGACY_RESTORE_PLAN.md` in the JE repository, including the measured legacy geometry, type, motion and localization table.

## DEC-BRAIN-036 — legacy release identity rotated and the legacy App republished — 2026-12-22

**Status:** EXECUTED — Parent Agent PROMPT 34, under DEC-BRAIN-035 and DEC-BRAIN-024, package `BRAIN-JE-LEGACY-SHIP-002`.

### Decision

1. **Owner answer to DEC-BRAIN-035 §6.** The owner chose Option B: generate a fresh legacy-lane signing identity instead of reusing the retired `DD6CA6BE…C2E0E0` certificate. The new identity is `cd628ff604bb86e228b0b5be67ae8686e3c1109865d60445a50417d59ef24022`, RSA 4096, `SHA256withRSA`, subject unchanged at `CN=JE X FYZ, OU=JE X FYZ, O=JE X FYZ, L=Indonesia, ST=Central Java, C=ID`.
2. **Storage boundary.** The PKCS12 lives only in the four `TenzoNkz/JEXFYZ-App` Actions secrets. No keystore, password, key or credential is committed, copied between repositories or exported; the retired identity is not reused anywhere.
3. **Pin discipline.** The guarded workflow, its two contract assertions and `docs/validation/APP_BUILD_NOTES.md` pin the new certificate. The retired fingerprint is documented as retired, not deleted from history. The certificate must keep canonical RDN order (`CN` first when rendered) so the workflow's DN comparison matches `apksigner` output.
4. **Published result.** Legacy App `1.4.0+7` (versionCode 7, `com.horizontalzzz.jexfyz`, Android versionName literal unchanged) is published on `jexfyz-latest` from source `af19cd6a…`, tree `5699d63f…`; release run `51102473473` finished preflight/build/publish SUCCESS. APK SHA-256 `a48a2631de8089751676e65f6c38a61230be7b338b0f3f058107bb952ed04238`, source ZIP SHA-256 `0a086abfcecb9266ca81fc6c596b36b23bdaa42a5c5304cd93e2ac970d62d6b8`, one signer with the rotated certificate, V1/V2/V3 true.
5. **Owner-visible consequence.** Any device holding a build signed by the retired identity, or by the successor identity, must uninstall once. Later builds of this App update in place.
6. **Preserved invariants.** Successor `JE-Cooler-X-NewRepo` `v1.3.0` stays frozen and untouched; no Firmware, hardware, OTA, BLE/P1, Firebase-metadata, store-publication, credential-export or device-operation authority is created. Device installation and visual acceptance remain owner-verified.

### Canonical records

- Parent: `brain/operations/PARENT_EXECUTION_PACKAGE.md` `BRAIN-JE-LEGACY-SHIP-002` §10.
- Legacy: `brain/operations/00_WORK_STATUS.md`, `brain/operations/CHAT_TRANSFER.md` and `evidence/app/APP_BUILD_REPORT.md` at `39a646ce…`.

## DEC-BRAIN-037 — the legacy App source moves into the successor repository — 2026-12-22

**Status:** OWNER-DIRECTED — at Agent PROMPT 35 the owner corrected the destination: "Loh harusnya pindah ke repo baru!". This amends DEC-BRAIN-035 item 1 and supersedes the delivery target of `BRAIN-JE-LEGACY-SHIP-002`.

### Decision

1. **Product code stays the legacy JE X FYZ application.** The parity requirement of DEC-BRAIN-035 is unchanged: the shipped App is the predecessor's own Flutter source, not a reproduction.
2. **Delivery repository changes.** That source must live in and be released from `TenzoNkz/JE-Cooler-X-NewRepo`, the active product repository. `TenzoNkz/JEXFYZ-App` returns to its former role as a read-only historical reference and is not the distribution channel.
3. **Successor history is preserved.** The successor repository keeps its own `main` history, its CI (validation, debug, tag-driven release with AAB, universal and per-ABI APKs plus `SHA256SUMS`) and its public `v1.3.0` tag. The port is a new commit series on top, not a history rewrite.
4. **Upgrade continuity.** The successor repository's existing signing identity (`30E86519…7F4A0A`, held only in its Actions secrets) keeps devices on `v1.x` upgradable in place. Its release workflow derives the expected fingerprint from the keystore itself, so no certificate literal needs pinning there.
5. **The already-published legacy artefact is not the product channel.** `jexfyz-latest` on `JEXFYZ-App` carries the verified `1.4.0+7` build from `BRAIN-JE-LEGACY-SHIP-002`; that build and its evidence stay valid and immutable, but distribution moves to the successor repository. Whether those assets are left, re-labelled or removed is an owner decision recorded in the new package.
6. **Preserved consequences.** Firebase core/App Check, the RTDB firmware-update check, `usage_statistics.dart`, sqflite storage and the English/Indonesian localization return with the legacy source, exactly as DEC-BRAIN-035 item 4 already accepted. No Firmware, hardware, OTA, BLE/P1, store-publication, credential-export or device-operation authority is created.

### Canonical records

- New package `BRAIN-JE-LEGACY-INTO-SUCCESSOR-003` in `brain/operations/PARENT_EXECUTION_PACKAGE.md` carries the exact move list, reconciliation surface, gates and the two open owner answers.
- `BRAIN-JE-LEGACY-SHIP-002` becomes COMPLETED for build evidence and SUPERSEDED for its distribution target; it must not be re-run.

## DEC-BRAIN-038 — the ported application is published from the successor repository — 2026-12-22

**Status:** COMPLETED — VERIFIED at Agent PROMPT 36. Executes DEC-BRAIN-037 through package `BRAIN-JE-LEGACY-INTO-SUCCESSOR-003` (§9).

### Decision

1. **`TenzoNkz/JE-Cooler-X-NewRepo` now carries and ships the product application.** The Dart, asset and Android sources are the predecessor JE X FYZ application's own, imported from `TenzoNkz/JEXFYZ-App` at `39a646ce0dd34846b581f2f40450169001b6838c`. Appearance parity is by construction, not reproduction.
2. **The successor repository's own identity, CI and history are preserved.** Its Kotlin-DSL Gradle configuration, environment-only signing, R8 shrinking and tag-driven release lane stay; the port is a new commit series on top of `v1.3.0`.
3. **Release `v1.4.0` is public from this repository.** Tag on commit `81ccf30029d9baa819db740b2b37131840d6cde9013f04d978d3f9f59c50da33` (tree `8070a8a1…`), release run `51121725378` SUCCESS, published 2026-12-22T17:31:41Z: AAB `b602c6f6…`, universal APK 55,507,058 B `0a09621e…`, arm64-v8a 22,108,241 B `93528e76…`, armeabi-v7a 19,662,745 B `b18bdf5b…`, x86_64 23,475,055 B `94028a81…`, `SHA256SUMS` `298c992c…`. Every APK reports `com.horizontalzzz.jexfyz` and matched the keystore SHA-256 fingerprint.
4. **The Firebase client configuration is a secret, not source.** `GOOGLE_SERVICES_JSON_BASE64` is materialised by the building workflows; the inventory check rejects a committed copy. Debug builds skip Google Services processing because the `.debug` package has no registered Firebase client, and the app treats Firebase/App Check initialisation as best effort.
5. **The native official-install gate keeps working.** The release variant embeds the pinned certificate into `BuildConfig.OFFICIAL_SIGNING_CERT_B64` from the CI keystore; `app/lib/app_security.dart` remains fail-closed. Trusted owner enrollment and firmware-side authorization are still not deployed and are not claimed.
6. **The legacy release is not the product channel.** `jexfyz-latest` on `JEXFYZ-App` retains its verified `1.4.0+7` evidence and is untouched; whether those assets stay, are re-labelled or are removed remains an owner decision.
7. **Preserved boundaries.** No Firmware, hardware, OTA, BLE/P1, store-publication, credential-export or device-operation authority is created. Google Play upload and device installation remain owner actions.

### Canonical records

- `brain/operations/PARENT_EXECUTION_PACKAGE.md` — `BRAIN-JE-LEGACY-INTO-SUCCESSOR-003` §9.
- Successor `TenzoNkz/JE-Cooler-X-NewRepo`: `docs/records/PORT_LEGACY_APP_2026-12-22.md`, `docs/records/RELEASE_v1.4.0.md`, `docs/validation/RELEASE_READINESS.md`.

## DEC-BRAIN-039 — the Home Voltage indicator is corrected for legibility — 2026-12-22

**Status:** COMPLETED — VERIFIED at Agent PROMPT 37. Owner work order: review the App UI and improve it, with the Voltage indicator as the priority, then "perbaiki semuanya".

### Decision

1. **A normal rail must never look like an alarm.** `5V` moves off the warning red to amber `#FFB020`; `9V` `#52E6A2` and `12V` `#4D8CFF` stay. The ramp reads warm-to-cold with cooling strength, and red stays reserved for fire and over-temperature warnings in the same Dashboard.
2. **"No reading" is its own state.** An unavailable or disconnected Voltage uses the neutral `jexVoltageUnknownColor` `#8A93A5` and renders hollow, so it can no longer be mistaken for a live 5V rail — the shipped 1.4.0 build rendered both identically.
3. **Level is visible without colour.** The accent climbs the bolt with the selected rail through a feathered bottom-up fill at 0.25 / 0.50 / 1.0 of glyph height, mirroring the battery tube and thermometer in the same Home column.
4. **The silhouette is a bolt, not a paper plane.** Width 0.46, height 0.86, centred in the glyph box, replacing the previous 0.76 x 0.74 proportions.
5. **One energy system.** The never-rendered internal-filament API, its metric and a duplicated relief path are deleted; the surviving contour pulse is clipped to the bolt and tapered so the spark reads on the inner rim instead of painting the outline white.
6. **Configuration changes nothing outside presentation.** No voltage command, interlock, P1 frame, Adaptive/Lock semantic, telemetry interpretation, Firmware, hardware or Release authority is created. Light-mode submenu rail labels now pass through `lightThemeAccentText` to meet contrast.
7. **Preserved contracts.** 30 dp glyph / 42 dp frame / 45 dp rows, connected-and-known motion gate, 1000 ms loop, reduced-motion stop, disconnect reset, cached geometry, and all six other Home indicators.

### Evidence

- Successor `TenzoNkz/JE-Cooler-X-NewRepo` commit `cac623b789a35f589d453696cd429a6b0decad19e9842758646acd6a13a297ef`, tree `56bb7f38d54e8febcff1e17d7cb00415536a2cf9b2bc3b58650c72cf4c925703`.
- Source Validation run `51130422183` SUCCESS on that SHA; Documentation Validation run `51130422116` SUCCESS; non-publishing Debug APK run `51130998558` SUCCESS with artifact identity, size, hash and byte round-trip verified.
- `flutter analyze --no-fatal-infos` 0 errors / 0 warnings, `flutter test` 368 tests, repository 53 tests, layout/inventory/Markdown PASS; four goldens regenerated from the real widget.

### Canonical records

- `TenzoNkz/JE-Cooler-X-NewRepo`: `docs/records/UI_VOLTAGE_INDICATOR_2026-12-22.md`, `docs/design/DESIGN_NOTES.md` (2026-12-22 entry).

## DEC-BRAIN-040 — one icon system for the JE Cooler X status glyphs — 2026-12-23

**Status:** OWNER-DIRECTED, **IMPLEMENTED AND GATED** (see "Implementation outcome" below). At Agent PROMPT 47 the owner opened the Parent `Diskusi!` lane with "Tampilan icon animasi belum sempurna! dapatkah kamu membenarkan semuanya? rework total semuanya". A full rework was therefore directed, and the Parent Diskusi lane measured the current glyphs before proposing one.

### Decision

1. **The ten status glyphs become one family under one authority.** `docs/design/ICON_SYSTEM.md` in the successor repository fixes a 24-unit grid inside the 30 dp viewport, a single 2.0-unit round-capped stroke, stroke-only bodies except declared level fills, glow confined to the tile frame, and per-glyph ink bands.
2. **The audit is evidence, not opinion.** `docs/records/UI_ICON_AUDIT_2026-12-23.md` measured the four committed 1x goldens with Python and Pillow: core ink 8.3 % to 35.4 %, solid stroke 4 px to 8 px, glow inside the glyph box up to 56.9 %, `battery` 34.2 % dark against 28.9 % light, mirror IoU .78 / .66 / .59 on `fan` / `peltier` / `adaptive`, `bluetooth` 1.5 px off centre, and `generic` at 0.0 % because its painter branch is an empty `break`.
3. **The previous guard was the root cause of the drift.** `app/test/jex_home_glyph_guard_test.dart` asserted only ink above 5 %, centre within 1.5 dp, no clipping and a contrast floor, so every measured defect passed. The replacement asserts per-glyph ink bands, a minimum stroke weight, theme parity within 15 % relative, exact 3/6/4-fold symmetry, and pairwise state distinction across the whole state space, which is what makes "5V renders like not connected" impossible to reintroduce.
4. **Presentation only.** No BLE command, telemetry meaning, interlock, Adaptive/Lock semantic, Firmware, hardware, store or Release authority is created. The 30 dp glyph, 42 dp frame, 45 dp row, animation gate, 1000 ms loop and reduced-motion stop are preserved.
5. **Phased delivery.** Four phases in section 8 of the spec, each ending green, ending at most 600 lines of geometry plus painter replacing roughly 1300 lines of per-kind painting.
6. **Three owner taste choices stay open.** Stroke-only versus two-tone fills, the Adaptive metaphor, and whether `generic` keeps a neutral ring or is removed. The spec's recommended defaults stand until the owner answers.

### Evidence

- Successor `TenzoNkz/JE-Cooler-X-NewRepo` `main` `a28fa66137bff56eb48ac869f86f96351a9cc0e02cbe57982c232735516dfe7f`; measurements taken from `app/test/goldens/jex_signal_icon_atlas_{dark,light}.png` at device pixel ratio 1.
- No App source, test, golden or workflow file was modified in this lane. Nothing was built, flashed or released.

### Canonical records

- `TenzoNkz/JE-Cooler-X-NewRepo`: `docs/design/ICON_SYSTEM.md`, `docs/records/UI_ICON_AUDIT_2026-12-23.md`, `docs/design/DESIGN_NOTES.md` (2026-12-23 entry).

### Implementation outcome — Agent PROMPT 48, 2026-12-23

The owner closed the Diskusi lane with `Eksekusi! Lakukan semuanya yang terbaik!`, which both authorized the build and settled the three open taste choices in favour of the spec defaults: stroke-only family, two opposing arcs with a centre knob for Adaptive, keep `generic` with the neutral ring.

Successor `TenzoNkz/JE-Cooler-X-NewRepo` `main` `21136d14d5bb7206861bb0ac0e546b84295ae58b54a7efc6653e3deb9e03d837`, five commits:

| Commit | Content |
|---|---|
| `51fa16e` | `app/lib/jex_icon_geometry.dart` (365 lines) plus `app/lib/jex_icon_spec.dart` (140 lines): all ten kinds on the 24-unit grid, 2.0-unit primary stroke, 1.75-unit detail stroke, per-kind motion, symmetry, ink band and optical centre |
| `6e17bf6` | `_JexIconPainter` draws from the geometry module; every per-kind branch, `MaskFilter` blur, glow helper, gauge tick fan and the empty `generic` branch deleted |
| `e23a9f6` | New `app/test/jex_glyph_ink_guard_test.dart` (24 tests) plus legacy source-scan expectations moved to the geometry module |
| `ff31e15` | Four goldens regenerated from the new paint |
| `21136d1` | `ICON_SYSTEM.md` as-built table, gates and evidence; `DESIGN_NOTES.md` moved from SPECIFIED to IMPLEMENTED |

Measured result, dark / light core ink: battery 29.6/29.4, hotside 23.0/23.0, voltage 20.8/20.7, adaptive 17.5/17.0, peltier 26.3/26.2, fan 31.3/31.5, speed 19.0/19.0, led 16.8/16.7, bluetooth 21.0/20.9, generic 22.1/21.8. Family spread 2.0x against the audited 4.3x, worst theme drift 2.9 % relative, symmetry recall 1.000 for the folded motifs, rendered contrast 5.39..12.28:1 dark and 3.31..4.13:1 light, voltage state ink mass 5V .256 / 9V .266 / 12V .275 / unknown .182, 30 dp against 90 dp keyline delta at most 0.015.

Two spec rules were corrected by measurement rather than silently broken: the detail stroke moved from 1.5 to 1.75 units because 1.5 units rendered 1.87 dp and failed the "nothing below 2 dp" rule, and the ink-box rule became long side 18..22 units with a short side of at least 8 units because a portrait thermometer cannot be 18 units wide without faking width. The planned 20-image 1x/3x golden matrix became an analytic 1x/3x raster test, because the golden matcher captures at pixel ratio 1 regardless of the view and a "3x golden" would have stayed 1x.

Gates on that exact SHA: `flutter analyze --no-fatal-infos` 0 errors / 0 warnings / 192 info; `flutter test` 399 passed; Documentation Validation run `51264695930` SUCCESS; Android Source Validation run `51264695906` SUCCESS; Non-publishing Debug APK run `51265139781` SUCCESS. Artifact read back rather than trusted: `app-debug.apk` 166,789,249 bytes, SHA-256 `eacd70e1d98fd102455a616c02ff3fc2fe3b54405a76a6bb7cfad919806da46c`, package `com.horizontalzzz.jexfyz.debug`, versionName `Telegram @horizontalzzz`, ABIs arm64-v8a / armeabi-v7a / x86_64, served for owner review on the sandbox work host.

Not done: Release `v1.4.1` (not requested; draft `494028586` untouched and unpublished), any Play upload, Firmware, hardware, device or physical-safety work, and the owner's own visual verdict, which stays gate G9.

## DEC-BRAIN-041 — every App build publishes a release, never a draft — 2026-12-23

**Status:** OWNER-ORDERED, IMPLEMENTED AND ENFORCED. At Agent PROMPT 49 the owner ordered "Hapus draft! tidak ada draft!" and "setiap bikin app jadikan app release".

### Decision

1. **No draft releases exist.** The unpublished `v1.4.1` draft release (`494028586`) and its tag `v1.4.1` were deleted from `TenzoNkz/JE-Cooler-X-NewRepo`. Nothing from that build was ever public, and its artifact evidence stays in `docs/records/RELEASE_v1.4.1.md` marked DELETED, NEVER SHIPPED.
2. **An App build ends in a published release.** `release.yml` creates the release with `draft: false` and then runs a step named "Verify the release is published, not a draft" that reads the release back with `gh release view --json isDraft` and fails unless `isDraft` is false and at least six assets are attached. A draft is now a failed release run, not a pending one.
3. **The rule is enforced, not documented.** `tests/repository/test_release_contract.py` fails if any file under `.github/workflows/` ever declares `draft: true` again, and asserts the publication verification step stays present.
4. **Unchanged boundaries.** Signing identity, version name `Telegram @horizontalzzz`, version code from the pubspec, tag-driven triggering, the Android source gate before a tag, Play upload and every Firmware, hardware and physical-safety gate stay exactly as they were. Publishing a GitHub release still uploads nothing to Play.

### Evidence

- Successor `main` `0ae713dcaf08799c28cdf48c6f817cbe3ffc8146f5ed3bd38b9bff8ac49c27a4` carries the workflow change and the `1.4.2+9` version identity; Android Source Validation `51267397762` SUCCESS, Documentation Validation `51267397712` SUCCESS, Non-publishing Debug APK `51267815309` SUCCESS.
- Tag `v1.4.2` on that commit; release run `51267833150` SUCCESS on all 16 steps, including the new publication step printing `isDraft=false assets=6`.
- Release `v1.4.2` is published and `Latest` at 2026-12-23T06:45:45Z with six assets. Every asset was re-downloaded and verified with `sha256sum -c`. Arm64 APK 22,108,245 bytes, SHA-256 `85193b287111b05ece2ebf7d84ee826af15a51b867c9ab5bd6143b76b3735c90`; universal 55,392,377 / `70b91650…`; AAB 54,893,161 / `8bdc92ae…`; armeabi-v7a 19,613,597 / `b889f693…`; x86_64 23,409,522 / `607d90b4…`.
- Identity read back from the downloaded files: application id `com.horizontalzzz.jexfyz`, version code 9, and `META-INF/CERT.RSA` hashing to `30:E8:65:19:…:4A:0A`, the same keystore certificate as `v1.4.0`, so this release installs as an update.

### Canonical records

- `TenzoNkz/JE-Cooler-X-NewRepo`: `docs/records/RELEASE_v1.4.2.md` (new), `docs/records/RELEASE_v1.4.1.md` (deleted status), `docs/validation/RELEASE_READINESS.md`, `docs/validation/RELEASE_CHECKLIST.md`, `brain/memory/CHANGELOG.md`, `brain/memory/PROJECT_STATE.md`.

## DEC-BRAIN-042 — premium icon and motion upgrade planned, not yet built — 2026-12-23

**Status:** OWNER-REQUESTED, PLANNED. READY package `BRAIN-JE-ICON-PREMIUM-004` registered for Parent `Eksekusi!`. Nothing was implemented in the Diskusi lane.

### Owner input

At PROMPT 50 the owner wrote "Sekarang sudah lumayan! bisakah kamu improve lagi seperti animasi dan icon alat profesional designer! yang benar-benar premium!" That is a request for craft, not a defect report, so Diskusi answered with measurement and a plan rather than an immediate edit, which is the Diskusi boundary under DEC-BRAIN-026.

### What Diskusi measured

- The icon module has **zero springs**, one linear loop driver, five cubic tweens and 25 hardcoded durations; the six-effect vocabulary acts on whole glyphs, so layers never stagger.
- Breath touches filled interiors only, moving alpha `.85 → 1.0`, so the outline the eye reads stays static.
- The adaptive spin turns once per 3600 ms, which is **16.7 °/s**, below any rate that reads as intent.
- The tile is a circular-arc rounded rectangle at 28 % radius, with a one-shadow depth and a gradient whose accent alpha is `.018` / `.032`, i.e. a material cue under 1 % luminance.
- Verification has **four single-frame goldens** and no timing, overshoot, stagger or paint-cost assertions, so motion cannot regress visibly.
- Twelve gaps recorded with severity in `docs/records/UI_ICON_PREMIUM_AUDIT_2026-12-23.md`.

### What was planned

- `docs/design/ICON_MOTION_PREMIUM_SPEC.md` defines premium as thresholds: spring settle and overshoot bounds, 32–56 ms stagger, breath ≥ 3 % ink change, 120–240 °/s peak for scanning effects, G2 squircle tile, 2.5–4.5 % material gradient, p95 paint ≤ 1.2 ms, and eight-phase contact sheets per theme.
- Six phases P1–P6 with exact write scope and a full gate per phase: analyze 0 error/0 warning, complete test suite, goldens regenerated and reviewed, contract/inventory/layout/link checks, Android Source Validation and Non-publishing Debug APK on the same SHA.
- Frozen invariants: ink band, rendered contrast ≥ 3:1, symmetry recall, four-way voltage distinction, no blur inside a glyph, Reduce Motion, 320 dp layout, 48 dp touch targets, no new dependency, no BLE/P1 or telemetry change.
- Owner taste defaults recorded so execution is not blocked: adaptive dwell 420 ms/90°, breath 3 %, tile gradient 3.5 %, warning two beats then hold.

### Boundaries

- Diskusi wrote documents only: the audit, the spec, `DEC-JE-002` and a `DESIGN_NOTES` pointer. No App source, test or golden was touched, and no workflow was triggered by this planning commit.
- Execution needs the owner's `Eksekusi!` through the READY package; a registration is not a start.
- Release stays owner-triggered, and any release publishes rather than drafts (DEC-BRAIN-041).
