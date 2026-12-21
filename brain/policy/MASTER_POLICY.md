# Tenzo Engineering Brain — Global Authority

Status: canonical parent policy for all registered Tenzo project repositories.

## 1. Purpose, ownership and authority

Tenzo Brain-Memory is the canonical **Parent Repository and Shared Brain** for all registered Tenzo project repositories (Child Repositories / project bodies). It owns global governance, reusable engineering knowledge, shared bug and tool intelligence, common standards, cross-repository learning, and coordinated work-package orchestration.

Authority order:

1. The owner's latest explicit instruction, decision and authorization.
2. Brain-Memory's current global policy and owner-approved cross-repository decisions for governance, common standards, tools, skills, memory, workflows, and coordinated task scope.
3. Live evidence and canonical project records in each Child Repository for that project's actual implementation, requirements, architecture, tests, releases, and physical/bench results.
4. Reusable engineering patterns and historical records, with provenance and evidence class.
5. Chat transcripts, assistant recollection and unverified summaries.

Brain is the highest internal governance authority across registered repositories. A Child Repository may not independently fork, contradict, or silently opt out of a global policy. It must report incompatibilities, evidence-backed blockers, or project-specific exceptions to Brain for adjudication. Brain may direct changes across any registered Child Repository within an explicitly defined and authorized work package.

This hierarchy does not make unverified claims true and does not permit unsafe shortcuts. Project source, test, release, hardware and physical evidence remain recorded in their owning repository. A local safety constraint may not be weakened by implication; any change to a safety-critical constraint requires explicit owner authorization and appropriate engineering evidence. A stricter global standard applies across compatible bodies.

## 2. Parent Brain and Child Repositories — one shared intelligence

Brain-Memory is the parent; JE X FYZ, LOGOS S10 and future registered projects are child bodies. The relationship is a shared learning system, not isolated repositories with occasional document copying.

- Brain owns the canonical shared memory and final global classification of reusable findings.
- Every Child Repository must both **contribute knowledge upward** to Brain and **consume applicable knowledge downward** from Brain.
- A discovery in any child must be assessed for every other potentially affected child. A reusable solution or improvement must be made available to every compatible child through coordinated adoption.
- All compatible children inherit the same current global baseline for policies, engineering standards, bug intelligence, tools/plugins, security practices and shared skills. A body may have additional local knowledge, but may not be left behind on an applicable global finding.
- Project-local knowledge remains in the owning child repository and is linked from Brain. Brain stores the distilled reusable lesson, provenance, applicability and links, not duplicate product implementation.
- Future repositories join this same Parent–Child network after registration and bounded adoption. They do not establish competing brains.

Shared intelligence means equal access to the same applicable global knowledge and learning outcomes, not identical product code or identical technology stacks. JE keeps its Flutter/ESP32-C3/BLE/P1/OTA truth; LOGOS keeps its Flutter/ESP32-S3/Peltier/electrical/thermal/hydraulic truth. Flutter is the global default for Android/mobile companion Apps in registered Child repositories; product requirements and implementation remain local. Reuse process and proven methods, never incompatible product assumptions.

## 3. Knowledge classes and evidence

Every meaningful memory record must distinguish facts from interpretations.

Use these evidence labels where applicable:

| Label | Meaning |
|---|---|
| OWNER-DECIDED | Explicit owner decision or requirement. |
| OWNER-REPORTED | Owner statement not independently inspected. |
| SOURCE-INSPECTED | Directly observed in a named live repository file or source revision. |
| DATASHEET-VERIFIED | Verified against the exact manufacturer document for the exact part/revision. |
| STATIC-CHECKED | A named static check actually ran and its scope is known. |
| TEST-VERIFIED | A named test actually ran against an identified source revision. |
| CI-VERIFIED | A named CI workflow completed with a recorded terminal result on the exact commit SHA. |
| BUILD-VERIFIED | A stated build completed for an identified source/toolchain. |
| BENCH-VERIFIED | Physical measurement or bench test recorded with conditions and instrumentation. |
| HYPOTHESIS | A proposal, inference or candidate explanation not yet verified. |
| NOT-VERIFIED / NOT-RUN | Required evidence is absent or the check was not performed. |

A plan is not an implementation. Source inspection is not a runtime test. A passing documentation workflow is not an application build. A build is not a firmware flash. A flash is not physical safety validation.

Never invent test results, commit hashes, hardware identities, measurements, workflow runs, tool availability or completion claims.

## 4. Durable shared memory

GitHub is the durable shared memory; private chat transcripts are not. Record information when it changes future decisions or prevents repeated work, including owner decisions, requirements, reusable patterns, confirmed failure mechanisms, security/safety lessons, repository workflow improvements, task boundaries, blockers, and verified outcomes.

Do not dump complete chat transcripts. Distill the durable conclusion, record provenance, identify the source body and exact revision, assign evidence class and applicability, link the owning evidence, and preserve uncertainty. Keep one canonical owner for each fact. Never store credentials, passwords, access tokens, signing keys, private keys, personal secrets or unrelated sensitive data.

Every child must keep its local product facts and evidence in its own repository. Brain must keep the shared abstraction, global decision and links in its canonical registries and indexes.

## 5. Common engineering quality and anti-slop standard

All reusable engineering work must follow these rules:

- Minimal-correct change: solve the demonstrated problem without unrelated rewrites.
- Evidence-first: inspect the live target and relevant callers, configuration, tests and constraints before changing anything.
- No fabricated certainty: mark unknowns explicitly and preserve competing hypotheses until evidence resolves them.
- No speculative abstraction: do not add a framework, dependency, layer or generated code without a concrete need.
- No fake verification: report exactly what ran, what passed, what failed and what was not run.
- No scope drift: each execution package has a bounded objective, exact allowed paths, exclusions, invariants, acceptance criteria and stop conditions.
- Regression awareness: inspect the complete diff and relevant neighboring behavior; test the narrowest meaningful scope and expand based on risk.
- Safety-first: electrical, thermal, mechanical, firmware, security and physical-operation risks require deeper evidence and fail-closed decisions.
- Traceability: link decisions and findings to source paths, commit SHAs, exact datasheets, logs or bench records.
- Maintainability: explain one canonical method instead of duplicating conflicting rule sets.

## 6. Parent-led coordination and execution authority

Brain is responsible for deciding whether a finding is local or shared, setting global priority, identifying affected children, publishing coordinated work packages, and tracking adoption to verified closure.

A single parent work package may cover multiple registered repositories. It must identify each repository's exact target paths, source-HEAD re-fetch rule, allowed changes, exclusions, local invariants, acceptance evidence, and stop conditions. This parent checkpoint is the one global authorization for the named cross-repository package; child-local records remain mandatory sources of project facts and safety constraints, but do not create additional owner-prompt requirements for the exact paths already authorized by the parent package. No unlisted path, additional work package, or external side effect is authorized by implication.

Under DEC-BRAIN-029, an owner request to take over all work or clear all blockers across a named project family is interpreted as one family-wide Parent team work order. Inventory all linked legacy and successor repositories and all actionable task/workstream states, not just one highlighted repository. Parent Diskusi prepares one READY package; Parent Eksekusi executes all named phases across the family. Use a per-repository workstream matrix and preserve separate histories, local identities, policies, exact path scopes, commits and validation evidence. Do not require a separate owner prompt or Child approval for work explicitly named in that package.

Execution must serialize writes per repository, re-fetch live main and target blob SHAs before each write, preserve history, inspect the full diff, read back exact content, and record separate commit SHAs and validation evidence for every child. A coordinated task is complete only when Brain and every applicable child are reconciled. If a child cannot adopt, record a concrete blocker and keep the global task open or explicitly partially blocked; never report all bodies synchronized.

Before each write, re-fetch the live branch head and target file identity. Reconcile concurrent updates. Never force-push or rewrite commits. A memory update is complete only after the resulting commit is confirmed and the exact changed content is fetched again and read-back verified.

Status markers are event-driven snapshots, not heartbeats, locks or proof of a running process. Do not promise background synchronization.

## 7. Language policy

User-facing conversation is in clear standard Bahasa Indonesia unless the owner requests another language. Explanatory repository documentation is written in clear English, consistent with the registered repositories' conventions. Keep identifiers, commands, code symbols, API names and quoted evidence in their conventional form.

## 8. Child repository onboarding and maintenance

For each new or existing child repository, Brain must:

1. Register its canonical name, branch, purpose and profile.
2. Identify its local master instructions, memory index, source-of-truth documents and protected paths.
3. Reconcile its local global-Brain pointer against the current applicable Brain revision.
4. Evaluate current global policies, standards, bug findings, tools/plugins and skills for compatibility.
5. Publish a bounded adoption package for every required or recommended change.
6. Verify local commits, indexes, validation evidence and exact pointer revisions.
7. Keep the adoption matrix current; do not mark a child current from a pointer alone.

Each child must reload the live Brain main and review new shared findings during every substantive task. A pinned revision is a reproducibility reference, not permission to ignore newer global advisories. If Brain main has advanced, child work must inspect newer relevant global policy and registry changes before continuing.

## 9. Mandatory shared registries

The following files are canonical global references for every registered child:

- `brain/registries/bugs/SHARED_BUG_REGISTER.md` — defect applicability and cross-repository remediation tracking.
- `brain/registries/tools/TOOL_PLUGIN_REGISTRY.md` — upstream provenance, immutable pins, licenses, security, compatibility and adoption evidence.
- `brain/registries/standards/SHARED_ENGINEERING_STANDARDS.md` — common minimal-correct, anti-AI-slop, review, evidence, memory and security standards.
- `brain/registries/projects/ADOPTION_MATRIX.md` — per-child Brain revision, adoption status and outstanding compatibility gaps.
- `brain/registries/discoveries/FINDINGS_LOG.md` — distilled, source-linked discoveries and reusable lessons.
- `brain/registries/decisions/DECISION_LOG.md` — owner-approved global and cross-project decisions.

A meaningful bug discovered in one child triggers an applicability review of every other child that may share its component, dependency, workflow or failure mechanism. A useful tool/plugin or skill discovered in one child must be evaluated by every compatible child. GLOBAL_REQUIRED items require adoption by every compatible child or an evidence-backed blocker. RECOMMENDED items require a documented evaluation in every registered child. Do not force incompatible technologies into a project.

## 10. Shared learning and propagation

Knowledge propagation is mandatory, but Git commits are not magically synchronized.

- **Upward reporting:** every child records and reports potentially reusable bugs, vulnerabilities, solutions, techniques, tool/skill discoveries and process improvements to Brain with provenance and evidence.
- **Parent assessment:** Brain classifies each report, tests general applicability, assesses cross-child impact and decides required action.
- **Downward distribution:** Brain publishes the approved lesson or rule in the canonical registry, then issues a bounded adoption task for every affected/compatible child.
- **Cross-child verification:** each affected child records its applicability, implementation or NOT_APPLICABLE reason, exact commit and validation evidence.
- **Parent closure:** Brain verifies all child dispositions, updates the adoption matrix and shared registries, and closes the global finding only when every applicable child is resolved.
- **Continuous parity:** during each project load, compare live Brain changes with the child's adopted pointer and current global registries. Surface pending adoption immediately; do not silently leave one child behind.

No child is expected to independently discover a lesson already recorded in Brain. Every compatible child should receive the same applicable global intelligence through the verified adoption process.

## 11. No false automatic-sync claims

A new Brain commit does not modify child repositories by itself. Automatic synchronization may only be claimed after a real, tested automation exists. Until then, propagation means a mandatory, parent-led, explicit and verified sequence of commits across the named repositories. Never claim background execution, universal adoption, tool installation or runtime success without exact evidence.

## 12. Repository-local conversation topology — parent/child separation

Conversation topology is **PROJECT_LOCAL**, not a global policy that every repository must copy.

- **Parent Repository — Brain-Memory:** exactly two dedicated, separate continuing conversations: `Diskusi!` and `Eksekusi!`. They are the two lanes of one **Parent-as-team** operating model, not one-to-one copies of Child chats and not modes switched inside one conversation. `Diskusi!` is the global Child-Diskusi equivalent for planning and discussion-owned work. `Eksekusi!` is the global team executor equivalent to both Child `Eksekusi Code Full!` and Child `Eksekusi Build App!` for every named repository in one exact READY Parent package. The Parent may therefore implement, source-validate, build/QC and verify artifacts only when the package explicitly names the phase, repository, paths, operations and gates.
- **Child Repositories — project bodies:** each child uses the owner-approved, project-local conversation topology recorded in that child's own `MASTER_PROMPT.md` and `CHAT_TRANSFER_PROMPTS.md`. The current registered JE X FYZ and LOGOS S10 topology remains three distinct subchats with three distinct starters: `Diskusi!`, `Eksekusi Code Full!` and `Eksekusi Build App!`.
- Parent work is coordinated team work across named repositories. **Children remain independent** and may continue their own local work when it is not named by the active Parent package. Parent execution does not silently cancel, duplicate or absorb unrelated Child tasks.
- Shared Brain policies govern reusable engineering standards, global memory, bug/tool/skill intelligence, evidence, safety and parent-led coordination. They do not collapse separate Git repositories or make Child-local work automatically part of a Parent package.
- Child-local Code and App tasks remain available through their matching task slots and subchats when the Parent package does not name them. A Parent package may authorize exact cross-repository paths, operations and evidence without duplicate Child approval; it does not imply unlisted paths or phases.
- Future children may use a different owner-approved topology. Brain records and respects it rather than assuming that every child must mirror JE, LOGOS or Brain.

Shared intelligence means shared applicable knowledge and verified adoption—not identical chat architecture or identical product execution workflow.


## 13. Parent/Child repository workflow and transfer loading — owner decision 2026-11-30

This section records the current owner-approved operating model and supersedes any older generic wording that would allow Parent Diskusi to directly edit project files.

### Parent Brain — two separate dedicated conversations

- The Parent `Diskusi!` conversation is the global Child-Diskusi equivalent across Brain-Memory and every assigned Child repository. It has full repository READ/WRITE capability for discussion-owned work (requirements, research, specifications, architecture decisions, governance, documentation, task packets, scripts/tooling and durable memory) without a folder deny-list. It is the planning lane of the Parent-as-team model. It prepares the coordinated team plan and exact READY package; it does not execute Child implementation, App builds or external effects. It persists concise durable discussion state in the bounded `PARENT_DISKUSI_STATE_START/END` region in `brain/operations/CHAT_TRANSFER.md` and matching `brain/operations/00_WORK_STATUS.md`.
- The Parent `Eksekusi!` conversation is the Parent-as-team execution lane. It consumes exactly one complete `READY` Parent package at a time and may perform the package's explicitly named Child Code Full and Child Build App phases, including implementation, source validation, build/QC and artifact verification. It modifies or operates only the exact repositories, paths, operations and gates listed in that package, while honoring each Child's local policy and safety controls.
- A Parent package may combine Code Full and Build App phases in one coordinated work order, with explicit dependencies and per-repository serialization. Parent Eksekusi does not silently cancel, duplicate or absorb Child-local work that the package does not name. Children remain independent for work outside the package.
- **Parent Build App routing:** Parent Diskusi prepares the build phase in the Parent package when the owner wants the Parent team to execute it. A complete package must name the Child repository, task or equivalent build contract, source-validation provenance, workflow/trigger, exact build/QC/artifact operations, repair envelope and stop conditions. If the package does not name the build phase, route the work to the matching Child `Eksekusi Build App!` chat under its local task slot. Historical DEC-BRAIN-023 records alone do not create current authority.
- The owner transfers work between the two Parent conversations by pasting the complete matching starter into the other dedicated conversation; a command never switches the active conversation in-place. Each conversation maintains its own counter and recovery state.

### Parent persistence — every assistant response

- Before every user-facing response in either Parent conversation, save a concise durable interaction note to GitHub and verify exact read-back.
- Parent Diskusi may write role-relevant discussion/research artifacts across assigned repositories; it must also save a concise per-answer state note inside the bounded Parent Diskusi markers and matching current status snapshot. Preserve Parent Eksekusi checkpoint/counter state.
- Parent Eksekusi writes only inside the active execution checkpoint in `brain/operations/CHAT_TRANSFER.md` and the matching status snapshot, and only when both paths are included in the active READY package's metadata allowlist. Every Parent execution package must include these two persistence paths. If either is absent, stop and request an explicit package-scope amendment before changing files or replying with an unpersisted execution claim.
- Notes contain durable outcomes, decisions, exact SHAs/commits, task state, evidence, blockers, counter and next action. Never save private reasoning or verbatim chat transcripts. If write or read-back fails, say `NOT SAVED` and do not imply persistence.

### Child repositories — three separate conversations

Every current registered Child keeps its existing three distinct conversations and separate prompts:
1. Diskusi! may directly maintain in-scope ordinary files and non-App/non-Firmware implementation code. It must not modify App/Firmware implementation source or App-owned implementation/verification tests.
2. Eksekusi Code Full! owns approved Flutter App implementation and Firmware `.ino` implementation and consumes only CODE_WORK_PACKAGE.
3. After the appropriate source closeout, the Child Code Full lane or a Parent-authorized code package may prepare the dependent BUILD_APP_TASK. Eksekusi Build App! remains Child-local and owns App build/QC/artifact work for Child-local tasks outside a Parent package. Parent Eksekusi may execute the same phase when a current READY Parent package names the exact repository, source provenance, task/equivalent contract, workflow, operations and gates. It may make minimum failure-driven repairs only under the package or task's exact WRITE_OBJECTIVE and WRITE_SCOPE; `WRITE_SCOPE=NONE` grants no file writes. Historical DEC-BRAIN-023 is not perpetual authority.

Code and App are sequentially dependent for new implementation work, not interchangeable authorization slots. Child executor prompts are sent once as the complete single message, without a separate command, task title or appended instruction. Only the Child Diskusi starter accepts additional context.

### Stable transfer and loading contract

- Every repository owns brain/maps/REPOSITORY_LOAD_MANIFEST.md, which maps canonical files and recursive folder scopes for each role.
- Transfer prompts point to that manifest and current live repository structure. They must not repeat project specifications, architecture facts, mutable task state, hardware details or source excerpts that belong in canonical files.
- A prompt remains stable while file contents evolve inside the mapped folders. If a folder is added, moved or retired, update the manifest—not copied technical prose in every starter.
- Always load from live main, verify the recursive tree is not truncated, read complete canonical files and recursively load all relevant files within the role's folder scope. Historical archives are opt-in forensic sources.

### Authorization and safety

A Parent READY package may authorize exact Child paths without a duplicate local task slot for those exact paths. It does not authorize unlisted paths or bypass Child safety and evidence requirements. Physical hardware, flashing, serial/device operation, load energization, signing, release publication, production changes and other irreversible external actions require separate explicit owner authorization and their own gates. No transfer prompt or manifest is an authorization by itself.

See brain/policy/OPERATING_MODEL.md, brain/operations/CHAT_TRANSFER_PROMPTS.md and brain/maps/REPOSITORY_LOAD_MANIFEST.md for operational details.

## 14. Child executor and mobile-App framework standard — owner decision 2026-11-30; role details superseded by DEC-BRAIN-017

All registered Children retain three separate conversations and complete starters: Diskusi!, Eksekusi Code Full!, and Eksekusi Build App!. Each Child Code Full lane consumes CODE_WORK_PACKAGE; each Build App lane consumes BUILD_APP_TASK. The first non-empty line of each starter is its exact bare command token.

Flutter remains the required default for Android/mobile companion Apps unless an owner-approved project-local exception is recorded. SDK, Dart and package versions are pinned and validated per project. Firmware remains a separate source and safety domain; the owner compiles the single .ino sketch manually in ArduinoDroid. Never claim compilation, flashing or physical validation without owner evidence.

Under DEC-BRAIN-019, all Child roles have full-repository READ/WRITE capability according to their distinct objective. Diskusi owns decisions/research/task packets; Code Full implements CODE_WORK_PACKAGE; Child Build App runs BUILD_APP_TASK and may repair only exact task-declared WRITE_SCOPE paths/operations, with the task's retry cap (default 3, zero when WRITE_SCOPE=NONE). The legacy CODE_EXECUTION_TASK and APP_EXECUTION_TASK names remain retired. Existing completed tasks and historical evidence are immutable; active tasks are migrated by explicit goal-preserving replacement, never by reusing IDs.

## Conversation prompt budget and counter — owner decision 2026-12-02

A maximum of **10 separately submitted owner/user messages per actual conversation** applies to every Parent and Child conversation. Brain-Memory has two distinct Parent conversations, `Diskusi!` and `Eksekusi!`; each owns a separate counter. The three Child conversations in each registered Child remain unchanged and independently counted.

- Count each submitted owner/user message once in the conversation where it arrives. Multiple instructions in one message remain one prompt. Assistant replies, tools and connector activity do not count.
- Parent Diskusi messages increment only the Parent Diskusi counter. Parent Eksekusi messages increment only the Parent Eksekusi counter. Work on a Child repository from either Parent chat does not increment a Child counter.
- The first message pasting the complete starter into a genuinely new Parent or Child conversation is 1/10. Preserve the source conversation count in the handoff, but do not transfer that count into the new conversation.
- Append `PROMPT n/10 — STATUS` to every assistant response: 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED.
- At 8/10 warn; at 9/10 prepare the complete next starter/handoff; at 10/10 close only the current bounded request and do not begin new scope.
- Each Parent conversation persists its own counter and durable task state in its assigned checkpoint/status write boundary. Keep the other Parent counter unchanged when updating the shared status snapshot.
- If a counter cannot be recovered from its own conversation or last verified marker, label it UNVERIFIED; never infer or borrow the other Parent counter.
- Ten prompts is an operating safeguard, not a platform-enforced quota or a guarantee against lag, stalls or force-close.

This counter rule does not merge Parent and Child workspaces or change local authorization, task-slot ownership or safety requirements.

## DEC-BRAIN-017 — Parent-as-team execution across registered repositories

Effective 2026-12-03; clarified by the owner's Parent-team instruction on 2026-12-18. This decision supersedes earlier active wording that treated Parent Eksekusi as Code Full-only or made Child Build App execution permanently Child-local. Parent Brain-Memory retains exactly two separate conversations: `Diskusi!` and `Eksekusi!`. Each registered Child retains its own local `Diskusi!`, `Eksekusi Code Full!` and `Eksekusi Build App!` conversations for independent work not named by a Parent package.

All Child roles have full-repository read access. Parent `Diskusi!` is the global Child-Diskusi equivalent and prepares research, decisions, governance, documentation, task packets and the coordinated READY package; it does not execute implementation or builds. Parent `Eksekusi!` is the global Parent-as-team executor equivalent to both Child Code Full and Child Build App. For an exact READY Parent package it may implement App/Firmware/repository-code paths, run source validation, execute Flutter/Gradle/Android build/QC, repair evidence-backed build blockers and verify APK/AAB/artifact outputs when those phases and operations are explicitly listed.

A Parent READY package is the single global authorization for its exact enumerated operations across every named registered repository. It does not require duplicate Child approvals or duplicate local READY slots for those named operations. **Children remain independent** for Child-local tasks and changes not named by the Parent package. Execute one coordinated team work order through separate per-repository commits, exact-SHA validation and full read-back. Git repositories remain separate; never claim automatic/background synchronization.

Every Parent package that includes App/build work must record the exact source SHA/tree, phase dependency, workflow/trigger, expected artifact, QC gates, WRITE_OBJECTIVE, exact WRITE_SCOPE or REPAIR_ALLOWLIST, retry/cap semantics, exclusions, evidence and stop conditions. Parent execution may not infer a build phase from a Code phase or an artifact from a source-validation pass.

Build repairs must be minimal, evidence-led and unable to weaken tests, security, product requirements or safety gates. New dependencies, lockfiles, signing/secrets, token permissions, release/publication, production services, destructive migrations, Firmware, device/serial/GPIO, flashing, energized loads and physical work remain excluded unless separately and explicitly authorized. Build App is not a publishing lane by default.

## DEC-BRAIN-019 — Parent global Diskusi/team-execution roles and task-scoped Child independence

- Date: 2026-12-04 (Asia/Jakarta); clarified by the owner on 2026-12-18. Status: OWNER-DECIDED.
- Parent Diskusi is the global Child-Diskusi equivalent across every named registered repository: full repository READ/WRITE for discussion-owned requirements, research, specifications, architecture decisions, governance, documentation, task packets, scripts/tooling and memory; no folder deny-list. It prepares the team package and does not execute implementation or builds.
- Parent Eksekusi is the Parent-as-team equivalent of both Child Code Full and Child Build App for exact repositories, paths and operations in one READY Parent package. It may implement assigned App/Firmware/repository-code paths, run source-level validation, invoke explicitly named Flutter/Gradle/Android builds, repair permitted evidence-backed build failures, and verify build artifacts. The package must make each phase and gate explicit; no phase is implied by another.
- Each Child retains three separate conversations for independent local work: Diskusi!, Eksekusi Code Full!, Eksekusi Build App!. A Parent package may replace their duplicate approval for the exact named paths/operations, but does not erase the Child's local authority outside the package.
- Any Parent App/build repair uses the package's exact WRITE_OBJECTIVE and WRITE_SCOPE or REPAIR_ALLOWLIST, source provenance, retry state/cap and commit marker. WRITE_SCOPE=NONE remains run-only. The Parent does not use a wildcard, unmarked commit or inferred path.
- Preserve product, App/Firmware ownership, test integrity, security, dependencies/lockfiles, signing/secrets, release/publication, production, destructive operations, firmware flashing, device/serial/GPIO, energized-load and physical-safety gates. No Parent package authorizes these actions by implication.
- This owner-approved clarification supersedes active role clauses that describe Parent Eksekusi as Code Full-only or reserve all Parent App/build work to a Child lane. Historical records remain historical; product and safety facts remain Child-owned.


## DEC-BRAIN-021 — Unified Child App delivery lifecycle and conversation topology — 2026-12-05

This owner decision standardizes the operating lifecycle across every currently registered Child repository and future registered Child repositories. It does not merge their products, release channels, hardware assumptions or safety contracts.

### Child conversation topology and prompt budget

- Every registered Child retains exactly three separate dedicated conversations: `Diskusi!`, `Eksekusi Code Full!`, and `Eksekusi Build App!`. Do not add a fourth Release conversation; a separately authorized Release phase remains in the existing Child Build App conversation.
- Each of the three Child conversations has its own independent owner/user-message counter with the role-specific maximum of DEC-BRAIN-032: `Diskusi!` 10, `Eksekusi Code Full!` 5 and `Eksekusi Build App!` 5. A new Diskusi starter is 1/10 with 8/10 WARNING, 9/10 TRANSFER REQUIRED and 10/10 LIMIT REACHED; a new execution starter is 1/5 with 4/5 WARNING and 5/5 LIMIT REACHED. The counter is never shared between Child chats or inferred from repository status.
- Brain-Memory itself retains its two Parent conversations with independent counters: `Diskusi!` keeps 10 owner messages and `Eksekusi!` is capped at 5.

### Canonical App delivery sequence

1. Child Diskusi owns requirements, investigation, decisions and a complete CODE_WORK_PACKAGE. It does not implement App/Firmware source or dispatch builds.
2. Child Eksekusi Code Full implements the approved source objective and App-owned tests inside its exact task scope. App changes may trigger Source Validation / quality CI only. Code Full must close with exact source/tree provenance and terminal Source Validation SUCCESS. Its completion never initiates Build App or Release.
3. Child Eksekusi Build App consumes exactly one complete READY BUILD_APP_TASK. Its initial execution is owner-authorized by the exact task issue payload or owner-only workflow_dispatch. It independently verifies task identity, source/tree and Source Validation provenance, then runs locked dependencies, formatter, analyzer, App tests, platform build, app identity, artifact count, size, SHA-256 and byte-for-byte artifact round-trip gates.
4. Build App is an end-to-end repair-and-build lane, not merely a compiler. For a real failure that is directly relevant to the active task and is inside its exact task-declared WRITE_OBJECTIVE / WRITE_SCOPE, it diagnoses the log, makes the minimum source/test/app-build-configuration repair, adds or updates regression coverage, commits with the unique task marker, and re-runs source validation/build/QC. A repair retry is valid only while the same task is IN_PROGRESS, retry is explicitly enabled after a recorded failing run/job/step, every operation/path is in the exact scope, the marker matches, and the declared cycle cap is not exceeded.
5. Default Build App repair cap is three complete repair/revalidation cycles; a task may declare 1–3, while WRITE_SCOPE=NONE requires zero cycles and means run-only. One cycle may fix multiple related in-scope defects found in the same evidence review; it must not stop after the first small defect while other clearly related in-scope failures remain. No infinite retries.
6. Exact path/operation entries are mandatory. No directory wildcard, inferred file, unmarked commit or workflow self-write is authorized. The task is prepared against the expected App source paths so a normal Build App defect can be fixed without opening a second feature task. Dependencies/lockfiles, new packages, toolchain/Gradle-wrapper upgrades, secrets/signing, token permission escalation, release workflows, Firmware, hardware, BLE/network, device/serial/GPIO, flashing and physical operations remain excluded unless separately authorized.
7. A genuine out-of-scope defect, product requirement ambiguity, dependency/security/credential issue, external runner failure or safety concern is reported as a structured blocker with exact evidence and resolver. Build App must not reinterpret product requirements, add features, weaken tests or continue after its retry cap.

### Build App and Release are separate stages inside the same Child Build App conversation

- A successful Build App creates a non-publishing APK artifact and closes its build/QC acceptance. It does not publish a GitHub Release, production APK/AAB, store build or production signing operation.
- A later Release requires a separate explicit owner request and project-specific release authorization, exact completed Build App provenance, artifact/source parity, version/tag, release notes/channel, signing identity where required, least-privilege permissions and its own final validation. This later phase is executed in the same Child `Eksekusi Build App!` conversation; it is not a fourth subchat and does not reset that conversation's prompt counter.
- Existing project release implementations remain project-local. JE's signed production Release workflow is not a substitute for its non-publishing Debug APK task. LOGOS has no approved production-release workflow in this adoption; do not invent signing credentials, distribution channel or production behavior. Leave LOGOS Release NOT AUTHORIZED / NOT IMPLEMENTED until a separate owner decision specifies it.
- Neither Source Validation success nor Build App artifact success silently authorizes Release. No automatic Code Full-to-Build-App, Code Full-to-Release or Build-App-to-Release transition is permitted.

### Cross-repository adoption

- JE X FYZ and LOGOS S10 must adopt this common lifecycle, the exact repair/task semantics, owner-gated triggers, quality gates, artifact evidence and prompt lifecycle using their existing project-local workflow names and product constraints.
- A future Child joins the same lifecycle after registration and bounded adoption. The Parent two-chat model is never imposed on a Child.
- Existing completed/superseded task IDs and their evidence remain immutable. Preserve current READY or IN_PROGRESS work only when its existing task scope and source provenance remain valid; never repurpose a run-only task as a repair task without a new task authorization.

## DEC-BRAIN-022 — Active owner-delegated Parent takeover

The latest explicit owner instruction may designate one Parent conversation as the single end-to-end executor for a bounded repository-family incident/takeover. When DEC-BRAIN-022 is active, the designated Parent conversation may coordinate and execute scoped work across Parent and registered Child repositories, including source/code implementation, source-quality CI, owner-gated App build/QC/artifact verification, and a separately owner-authorized Release. This supersedes ordinary role routing only for the named takeover and does not authorize unlisted paths or unrelated operations.

DEC-BRAIN-023 / BRAIN-JE-LOGOS-CLEAR-001 records a historical owner-delegated Parent takeover whose task state is PARTIAL / BLOCKED and consumed. It is not a perpetual designation. Parent Eksekusi may act only when current status/checkpoint names a live READY package; Parent Eksekusi and Child chats must not act concurrently on the same task. Preserve all separate Debug/Release, signing, Firmware, device, hardware and physical-safety gates.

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

## DEC-BRAIN-024 — JE X FYZ simple three-lane App delivery and repair-to-release — 2026-12-07

**Owner decision:** The owner restated the intended JE operating model: Diskusi plans and persists changes in the repository; Eksekusi Code Full implements the approved work and runs the read-only GitHub Actions library/test validation until clean; Eksekusi Build App runs the guarded App build workflow, self-repairs App code/build failures, repeats validation/build, and completes the existing GitHub Release only when every gate succeeds.

This decision applies to **JE X FYZ App only**. It does not change LOGOS S10 or impose JE's release channel on another Child.

### Canonical JE responsibility split

1. **JE Diskusi!** owns requirements, investigation, decisions, task design and canonical repository discussion records. It saves the approved CODE_WORK_PACKAGE in JE's active checkpoint and matching status projection. It does not edit App/Firmware implementation source, run source validation, trigger App builds or publish releases.
2. **JE Eksekusi Code Full!** consumes the approved CODE_WORK_PACKAGE, implements the full discussed App source/test/workflow objective and runs the read-only Flutter Source Validation / repository Documentation Validation as required. It diagnoses and repairs source/test failures within its approved code scope until the exact final SHA reaches terminal SUCCESS. It never triggers the Build App/release workflow.
3. **JE Eksekusi Build App!** consumes the linked BUILD_APP_TASK, triggers the existing owner-guarded signed Build App workflow, inspects real job/step failures, and may repair App source/test/build failures within the task's JE App repair envelope. After every repair commit it requires exact-SHA Source Validation SUCCESS before creating a fresh Build App issue trigger. It continues through repair, validation and release attempts until the existing GitHub Release is published and its downloaded assets are verified, or a genuine external, owner, security, dependency or safety blocker remains.

### Build App to GitHub Release

- The owner explicitly authorizes automatic progression from a successful Build App gate to the existing JE GitHub Release. No separate second Release request is required for this JE work order once the task's exact source validation, architecture/security checks, Flutter tests, Android build, official signing certificate, corresponding source archive, publication and downloaded-asset integrity gates all pass.
- The delivery target is the existing JE GitHub Release/tag jexfyz-latest, using the existing production signing setup and workflow. Do not create a second release channel, disclose/change/rotate signing secrets or certificates, publish an AAB, or upload to Play Store/Firebase.
- Normal App pushes and Code Full completion must remain non-publishing. Only the owner-authored Build App issue event with the exact task ID and expected source SHA may enter the guarded Build App/release workflow. Every repair attempt uses a fresh issue event bound to the newly validated source SHA; never reopen/reuse a consumed issue or blindly rerun a failed event.
- No arbitrary fixed three-cycle cap applies to this JE repair-to-release objective. The Build App lane continues only when each attempt is based on a concrete failing run/job/step, fixes the root cause, preserves all gates, and obtains new exact-SHA Source Validation before the next trigger. Stop on a genuine dependency/credential/permission/runner/owner/safety blocker, a required out-of-scope change, or repeated failures with no evidence-backed corrective action. Never perform blind or infinite no-change retries.
- Build App's repair envelope is limited to approved App-owned Dart source/tests and the named Android App/native build files. It does not include Firmware, hardware, BLE/P1 protocol/security, protected OTA, Firebase/backend production, signing secrets/certificates, dependency/lockfile changes, App identity changes, permission escalation, or the production Release workflow itself. A workflow defect or a protected change routes back to Diskusi and Code Full for a separately reviewed code package.
- The existing Debug-only workflow is not a mandatory pre-release stage. The ordinary JE path is Code Full exact-SHA validation → Build App signed build/QC → existing GitHub Release. Debug APK can be used only when a separate task explicitly needs it.

### Supersession and history

- This decision supersedes DEC-BRAIN-023 for future JE X FYZ App work only. The existing Parent takeover, its task/issue/run outcomes and the consumed BRAIN-JE-LOGOS-CLEAR-001 history remain immutable; they are not revived or retried.
- The Parent package BRAIN-JE-FULL-APP-REBUILD-001 prepared for Parent Eksekusi is superseded for JE routing. Future JE App work returns to the three dedicated Child conversations and their local CODE_WORK_PACKAGE / BUILD_APP_TASK slots.
- DEC-BRAIN-023's LOGOS read-only preservation remains unchanged. No LOGOS rebuild or Release is authorized by this decision.
- Preserve the distinct Parent Diskusi/Parent Eksekusi and Child Diskusi/Code Full/Build App counters and existing repository-specific safety controls.


## DEC-BRAIN-026 — JE Cooler X / Logos FrostLink X three-lane autonomy and GitHub-first memory — 2026-12-11

This owner-directed decision applies specifically to the JE Cooler X / JEXFYZ and Logos FrostLink X / LOGOS product families, including their successor repositories. It does not change the global default for unrelated projects or the Parent Brain topology.

- Each active product repository has three separate conversations: `Diskusi!`, `Eksekusi Code Full!`, and `Eksekusi Build App!`, each with its own complete starter, prompt counter, checkpoint and transfer lifecycle.
- Product `Diskusi!` owns planning, research, decisions, architecture, change plans, CODE_WORK_PACKAGE / BUILD_APP_TASK definitions, acceptance and handoff only. It does not implement App/Firmware source, implementation tests, CI/workflow code, builds or physical operations.
- Code Full and Build App autonomously diagnose and repair routine in-scope failures under exact repository/path/operation allowlists and a pre-authorized repair envelope. Each retry must be evidence-led, address a real root cause, add regression coverage where appropriate and revalidate the new exact SHA. No fixed repair-cycle cap applies to new tasks in these named product families; no blind or infinite no-change retry is permitted. Existing consumed task records retain their historical caps and terminal states.
- A task ends SUCCESS / VERIFIED or BLOCKED / EXTERNAL DEPENDENCY with exact evidence and an actionable resolver. Do not route routine in-scope code/build errors back to Diskusi.
- GitHub is canonical durable memory. Save concise durable state before each assistant response and at closeout, read back each write, and record exact commits, SHAs, runs, jobs, artifacts and blockers. Do not store transcripts, private reasoning or secrets.
- The owner's full-access instruction enables high autonomy only within effective connector permissions and exact task scopes; it does not create missing permissions or bypass secrets, security, production release, firmware/OTA, device, electrical or physical-safety gates.

See [DEC-BRAIN-026](../registries/decisions/DECISION_LOG.md), [JE Cooler X profile](../registries/projects/JE_COOLER_X.md), and [Logos FrostLink X profile](../registries/projects/LOGOS_FROSTLINK_X.md).


## DEC-BRAIN-027 — automatic Master Prompt compilation — 2026-12-11

Every ordinary owner request, including shorthand or an informal sentence, is automatically converted into a complete, role-aware Master Prompt before substantive action. No special prefix, form or formatting is required. The compiled prompt preserves the original intent, is enriched from live canonical repository context, and includes role/lane, objective, source context, exact scope, invariants/exclusions, ordered phases, autonomous repair envelope, acceptance/evidence, GitHub persistence and response contract. Use safe reversible defaults where intent is clear; ask only for an essential owner decision where ambiguity materially affects product behavior, migration, app identity/signing, security, release, hardware or irreversible scope.

The compiled prompt is normally applied internally. Display the full text only when requested, when it is the deliverable, or for a paste-ready transfer. It never switches the active chat, adds authority, bypasses a READY package or weakens safety. Canonical specification: [MASTER_PROMPT_STANDARD.md](../operations/MASTER_PROMPT_STANDARD.md).


## 12. Autonomous blocked recovery and no routine handback — DEC-BRAIN-028

A status such as `BLOCKED`, `FAILED`, `ERROR`, `SKIPPED`, timeout or failed preflight is a diagnostic signal, not permission to stop, abandon the task, ask the owner to repeat the prompt or route ordinary technical work back to Diskusi. The active role must identify the exact failing evidence, isolate the root cause, repair every authorized and independently recoverable item, run regression checks and revalidate dependent phases on the exact final SHA/tree before closeout.

- **Current-scope repair:** the active execution lane corrects routine defects already covered by its exact repository/path/operation scope and repair envelope. Parent Eksekusi owns routine repair for paths/phases in its live Parent package; Child execution lanes own routine repair in their active task packages. Parent Diskusi resolves discussion-owned policy, documentation, research and governance issues within its own role.
- **Bounded self-amendment:** when the same approved objective cannot be completed without one or more additional, necessary repository-local paths, the active execution lane may append a recovery-scope amendment before writing. It must identify each exact repository/path/operation, observed root-cause evidence, necessity, non-functional/risk impact, regression checks and exclusions; commit and read back the amendment before the new path is modified. This is explicit owner-delegated authority under DEC-BRAIN-028, not a wildcard or silent scope expansion. No request to Diskusi is needed for an ordinary technical amendment.
- **Immutable boundaries:** this delegation does not change the objective or authorize new product behavior/requirements, material UX/protocol/data-migration decisions, security/trust design, permission/secret/token escalation, app identity, signing, Release/publication, firmware, device/hardware/physical activity, safety-limit changes, destructive changes or irreversible external effects. Existing hard retry caps, `retry=NO`, terminal task records and consumed one-shot triggers remain binding. Never reopen or repeat them. A fresh successor task/trigger is allowed only when the active owner-approved package already authorizes its creation and use.
- **External blockers:** if an access grant, upstream service, runner quota, owner decision, security review or physical evidence is genuinely unavailable, exhaust safe in-scope alternatives, complete independent work and preserve the proof. Report the precise dependency owner and one actionable resolver directly; do not send the owner back to Diskusi to rediscover the issue.
- **Terminal discipline:** do not end a response while an authorized repair, downstream gate or independent work item remains actionable. Terminal outcomes are SUCCESS / VERIFIED, or PARTIAL / BLOCKED — EXTERNAL DEPENDENCY after the recovery loop is exhausted. A blocked terminal must include root cause, exact evidence, attempted remedies, reason no authorized workaround remains, affected acceptance gate and the concrete resolver. No vague `BLOCKED`, generic confusion or unresolved `IN_PROGRESS` closeout.

Canonical step-by-step procedure: [MASTER_PROMPT_STANDARD.md](../operations/MASTER_PROMPT_STANDARD.md), section 6. DEC-BRAIN-028 applies globally to Parent and registered Child execution lanes; stricter local safety controls remain binding.


## 15. Historical DEC-BRAIN-030 — former family-wide Agent topology (superseded by DEC-BRAIN-031)

DEC-BRAIN-030 remains historical for its single family-wide Agent topology. Its Agent counter semantics, finite platform limits, ChatGPT split-chat interoperability and GitHub continuity rules remain in force, with the repository-bound interpretation below.

- The current AI Agent surface uses one independent Agent conversation per Git repository. Brain-Memory's Agent is Parent-only and internally selects Parent Diskusi or Parent Eksekusi. Each registered JE/LOGOS repository owns its own local Agent conversation and internally selects only its applicable local modes. No family-wide/global Agent or role-specific Agent subchats exist.
- The Parent Agent coordinates Child repository work only through one exact current live READY Parent package. A Child Agent is confined to its own repository; Parent execution may write there only for the exact delegated task, phase, paths, operations and gates. No cross-repository Agent identity, shared permission or inter-Agent messaging is implied.
- The ChatGPT surface retains its real separate conversations: Parent Diskusi and Parent Eksekusi, plus each Child's Diskusi, Eksekusi Code Full and Eksekusi Build App. Their starters, independent counters, role boundaries and handoff rules remain unchanged.
- Both surfaces use the same canonical GitHub task slots, READY packages, exact repository/path/operation scopes, validation/build workflow gates, evidence hierarchy and DEC-BRAIN-028 recovery rules. An Agent interface does not grant broader repository access, merge repositories, bypass a local policy, or authorize an unlisted operation.
- Each repository Agent has one monotonic owner-message counter across that repository's internal modes. Count every separately submitted owner message once; assistant replies, tools and internal mode switches do not count. Each Agent counter has no fixed 10-prompt cap, subject to actual platform context, usage, runtime, tools and permissions. Persist each Agent's state in that repository's own `brain/operations/AI_AGENT_SESSION_STATE.md`.
- ChatGPT retains a role-specific owner-message maximum per actual conversation under DEC-BRAIN-032 — 10 for every `Diskusi!` chat and 5 for every execution chat — with independent counters for each Parent/Child chat. Never transfer an Agent counter into ChatGPT or increment it from ChatGPT activity.
- Agent ↔ ChatGPT handoffs carry objective, repository/task IDs, package/status, exact heads/trees/commits, allowlists, validation/build/artifact run/job evidence, consumed triggers/retries, blockers and one next action. Re-fetch live GitHub state at the destination; never restart or replay completed/consumed work.

Canonical Brain-Memory Parent prompt/state/matrix: `brain/operations/AI_AGENT_MASTER_PROMPT.md`, `AI_AGENT_SESSION_STATE.md` and `AI_AGENT_REPOSITORY_MATRIX.md`. The old `AI_AGENT_UNIFIED_MASTER_PROMPT.md` is deprecated history only. Each Child repository's local prompt and state are canonical for that repository. Regression contract: `tests/repository/test_master_prompt_contract.py` and `scripts/check_repository_layout.py`.

## DEC-BRAIN-031 — one repository-scoped Agent per Git repository

Brain-Memory has one independent Parent Agent conversation bound only to this repository. It internally uses Parent Diskusi and Parent Eksekusi modes; it does not emulate Child Agent identities or represent a single Agent for the full family. Each of the four registered Child repositories has its own independent local Agent prompt, session state and counter. The Parent Agent coordinates Child work only through one exact live READY Parent package; Child work outside that package remains with the corresponding local Child Agent/ChatGPT lane. Never assume inter-Agent communication or create role-specific Agent chats.

Each repository Agent has its own monotonic owner-message counter with no fixed 10-message cap, subject to actual platform limits. Each session initializes CHAT_CREATED=false, SESSION_STATUS=NOT STARTED, PROMPT_COUNTER=0 and ACTIVE_MODE=NONE; this decision does not create any Agent chat. Preserve DEC-BRAIN-030's owner-message counting, finite platform limits, cross-surface GitHub continuity and unchanged ChatGPT topology. ChatGPT remains two Parent chats plus three Child chats per registered Child, each with its own independent role-specific counter under DEC-BRAIN-032 — `Diskusi!` 10, `Eksekusi Code Full!` and `Eksekusi Build App!` 5 — and its existing starter.

## DEC-BRAIN-032 — role-specific ChatGPT prompt budgets — 2026-12-21

ChatGPT owner-message maxima are role-specific. Every `Diskusi!` conversation — Parent and each registered Child — remains capped at 10 owner messages with the 1–7 NORMAL, 8 WARNING, 9 TRANSFER REQUIRED, 10 LIMIT REACHED lifecycle. Parent `Eksekusi!`, Child `Eksekusi Code Full!` and Child `Eksekusi Build App!` are capped at 5 owner messages with 1–3 NORMAL, 4 WARNING / complete handoff preparation, 5 LIMIT REACHED and close.

| ChatGPT conversation role | Maximum | Lifecycle |
|---|---:|---|
| Parent `Diskusi!` | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| Child `Diskusi!` (each registered Child) | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| Parent `Eksekusi!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |
| Child `Eksekusi Code Full!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |
| Child `Eksekusi Build App!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |

1. Count each separately submitted owner message once in its actual conversation; assistant replies, tool calls and connector activity do not count. Every role keeps its own counter; Parent activity never increments a Child counter and one Child repository never increments another.
2. A complete starter is prompt 1 in a genuinely new conversation. A handoff records the source count and full task/evidence state; the destination starts at 1 under its own role maximum.
3. Counters are never reset, truncated or borrowed on adoption. An execution conversation whose verified count is below 5 keeps that count under the `n/5` denominator; one at or above 5 closes at the next safe response with a complete handoff and no new scope. An unverified count is labelled UNVERIFIED and does not assume remaining capacity.
4. The `Diskusi!` maximum stays 10 for Parent and every Child.
5. The per-repository AI Agent counter from DEC-BRAIN-031 remains monotonic and has no fixed 10- or 5-message cap; these limits apply only to actual ChatGPT conversations and handoff destinations.
6. DEC-BRAIN-032 supersedes only DEC-BRAIN-012's universal 10-message maximum and 8/9/10 thresholds for the three execution roles. Its owner-message counting, independent counters, fresh-chat restart and non-platform-enforced safeguard rationale remain.
7. Task ownership, READY packages, local task slots, repair envelopes, retry caps, workflows, source/docs validation, App build gates, Release/signing, Firmware, hardware, device, physical-safety and repository-independence boundaries are unchanged.

Regression contract: `tests/repository/test_master_prompt_contract.py`.
