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

- **Parent Repository — Brain-Memory:** exactly two dedicated, separate continuing conversations: `Diskusi!` and `Eksekusi!`. Each has its own complete starter, independent 10-message counter, transfer lifecycle and persisted interaction state. They are not modes or commands switched inside one conversation. Parent does not have Child-style `Eksekusi Code Full!` or `Eksekusi Build App!` chats.
- **Child Repositories — project bodies:** each child uses the owner-approved, project-local conversation topology recorded in that child's own `MASTER_PROMPT.md` and `CHAT_TRANSFER_PROMPTS.md`. The current registered JE X FYZ and LOGOS S10 topology is three distinct subchats with three distinct starters: `Diskusi!`, `Eksekusi Code Full!` and `Eksekusi Build App!`.
- The Parent's two-conversation model must never be imposed on a Child Repository. Likewise, the children's Code/App split must never be imported into Brain-Memory.
- Shared Brain policies govern reusable engineering standards, global memory, bug/tool/skill intelligence, evidence, safety and parent-led coordination. They do **not** make product-local chat names, subchat count, task lanes or App/Firmware execution workflow global.
- Child-local Code and App tasks are dispatched only through their matching child task slots and matching subchats: CODE_WORK_PACKAGE for Code Full and BUILD_APP_TASK for Build App. The legacy CODE_EXECUTION_TASK and APP_EXECUTION_TASK names are retired and are not aliases. A parent work package can authorize exact cross-repository paths only when it explicitly names those repositories, paths, operations and evidence; it does not silently convert a child-local task into a Parent task.
- Future children may use a different owner-approved topology. Brain records and respects it rather than assuming that every child must mirror JE, LOGOS or Brain.

Shared intelligence means shared applicable knowledge and verified adoption—not identical chat architecture or identical product execution workflow.


## 13. Parent/Child repository workflow and transfer loading — owner decision 2026-11-30

This section records the current owner-approved operating model and supersedes any older generic wording that would allow Parent Diskusi to directly edit project files.

### Parent Brain — two separate dedicated conversations

- The Parent `Diskusi!` conversation is a dedicated planning and research workspace across Brain-Memory and affected Child repositories. It may save concise durable decisions, package state and handoff notes only inside the bounded `PARENT_DISKUSI_STATE_START/END` region in `brain/operations/CHAT_TRANSFER.md` and the matching current interaction snapshot in `brain/operations/00_WORK_STATUS.md`. It must not modify any other Parent or Child path.
- The Parent `Eksekusi!` conversation is a separate implementation workspace. It consumes exactly one complete `READY` Parent package at a time and modifies only the exact repositories, paths and operations in that package. Child App, Firmware or other code paths are permitted only when explicitly allowlisted and compatible with each Child's local policies and safety controls.
- The owner transfers work between the two Parent conversations by pasting the complete matching starter into the other dedicated conversation; a command never switches the active conversation in-place. Each conversation maintains its own counter and recovery state.

### Parent persistence — every assistant response

- Before every user-facing response in either Parent conversation, save a concise durable interaction note to GitHub and verify exact read-back.
- Parent Diskusi writes only inside the bounded Parent Diskusi save-state markers in `brain/operations/CHAT_TRANSFER.md` plus the matching current snapshot in `brain/operations/00_WORK_STATUS.md`.
- Parent Eksekusi writes only inside the active execution checkpoint in `brain/operations/CHAT_TRANSFER.md` and the matching status snapshot, and only when both paths are included in the active READY package's metadata allowlist. Every Parent execution package must include these two persistence paths. If either is absent, stop and request an explicit package-scope amendment before changing files or replying with an unpersisted execution claim.
- Notes contain durable outcomes, decisions, exact SHAs/commits, task state, evidence, blockers, counter and next action. Never save private reasoning or verbatim chat transcripts. If write or read-back fails, say `NOT SAVED` and do not imply persistence.

### Child repositories — three separate conversations

Every current registered Child keeps its existing three distinct conversations and separate prompts:
1. Diskusi! may directly maintain in-scope ordinary files and non-App/non-Firmware implementation code. It must not modify App/Firmware implementation source or App-owned implementation/verification tests.
2. Eksekusi Code Full! owns approved Flutter App implementation and Firmware `.ino` implementation and consumes only CODE_WORK_PACKAGE.
3. After successful exact-SHA Code Full closeout, Code Full issues the dependent BUILD_APP_TASK. Eksekusi Build App! is strictly repository read-only: it runs dependency, formatter-check, analyzer, test, build/QC and artifact verification only. It never repairs or writes files; all defects return to Code Full.

Code and App are sequentially dependent for new implementation work, not interchangeable authorization slots. Child executor prompts are sent once as the complete single message, without a separate command, task title or appended instruction. Only the Child Diskusi starter accepts additional context.

### Stable transfer and loading contract

- Every repository owns brain/maps/REPOSITORY_LOAD_MANIFEST.md, which maps canonical files and recursive folder scopes for each role.
- Transfer prompts point to that manifest and current live repository structure. They must not repeat project specifications, architecture facts, mutable task state, hardware details or source excerpts that belong in canonical files.
- A prompt remains stable while file contents evolve inside the mapped folders. If a folder is added, moved or retired, update the manifest—not copied technical prose in every starter.
- Always load from live main, verify the recursive tree is not truncated, read complete canonical files and recursively load all relevant files within the role's folder scope. Historical archives are opt-in forensic sources.

### Authorization and safety

A Parent READY package may authorize exact Child paths without a duplicate local task slot for those exact paths. It does not authorize unlisted paths or bypass Child safety and evidence requirements. Physical hardware, flashing, serial/device operation, load energization, signing, release publication, production changes and other irreversible external actions require separate explicit owner authorization and their own gates. No transfer prompt or manifest is an authorization by itself.

See brain/policy/OPERATING_MODEL.md, brain/operations/CHAT_TRANSFER_PROMPTS.md and brain/maps/REPOSITORY_LOAD_MANIFEST.md for operational details.

## 14. Child executor and mobile-App framework standard — owner decision 2026-11-30

All currently registered Child repositories use three separate conversations and complete starters: Diskusi!, Eksekusi Code Full!, and Eksekusi Build App!. Each Child Code Full lane consumes only CODE_WORK_PACKAGE; each Build App lane consumes only BUILD_APP_TASK. The first non-empty line of each starter is the exact bare command token, with no @Thinking prefix, duplicate command, task title or appended text. These Child-local conversations never become Parent modes.

Flutter is the default and required framework for Android/mobile companion Apps in every registered Child and future registered Child unless the owner explicitly approves an exception recorded in a project-local decision with rationale and compatibility evidence. SDK, Dart and package versions are pinned and verified locally; this policy does not impose one unverified global version. It does not apply to Firmware, embedded display drivers, non-mobile applications or required platform-native interop. Code Full owns approved Flutter App implementation and Firmware `.ino` source. After successful exact-SHA Code Full closeout, Build App owns only repository-read-only checks, Android build/QC and artifact verification through BUILD_APP_TASK. Build App cannot create, edit, delete, move, format-in-place or commit any file; every file defect returns to Code Full. The owner manually compiles the single `.ino` sketch in ArduinoDroid; do not claim manual compilation, flashing or physical validation without owner evidence. Existing tasks already IN_PROGRESS before adoption remain in their original conversations and allowlists.

The legacy CODE_EXECUTION_TASK and APP_EXECUTION_TASK names are retired, not compatibility aliases. A READY task in one lane never authorizes the other. Local product, technical, stricter safety, release and physical-operation constraints remain binding. A framework exception or changed lane boundary requires explicit owner approval and an updated local record.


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

## Owner-mandated repository alignment and Child role model — 2026-12-02

This rule supersedes older wording where it conflicts with the common Parent/Child layout.

- Parent, JE X FYZ and LOGOS S10 use the exact shared root skeleton and canonical relative paths in `docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md`.
- Parent has README-only `app/`, `firmware/` and `hardware/` indexes; no Child source, BOM or pin map is copied into Parent.
- Child Diskusi may edit every repository path except `app/**` and `firmware/**`.
- Child Code Full has full repository read/write access for the approved task. Product, safety and evidence limits remain binding.
- Child Build App is strictly repository read-only. It executes checks/build/QC only and never changes or commits files. Any defect requiring a file change returns to Code Full.
- No Build App repair allowlist or exception applies. `CODE_WORK_PACKAGE` precedes `BUILD_APP_TASK`.
- Structural cleanliness is mechanically checked. New/modified text uses UTF-8 without BOM, LF and exactly one final newline; Markdown has consistent hierarchy/indentation and no trailing whitespace.
