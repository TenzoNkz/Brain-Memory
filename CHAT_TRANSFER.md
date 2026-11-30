<!-- ACTIVE_CHECKPOINT_START -->

# Brain-Memory Active Checkpoint

## BRAIN-REPOSITORY-WORKFLOW-REALIGNMENT-001 — COMPLETED

| Field | Value |
|---|---|
| Task ID | BRAIN-REPOSITORY-WORKFLOW-REALIGNMENT-001 |
| Status | COMPLETED — Parent and both Child workflow policies, load manifests and transfer starters updated and read-back verified |
| Mode | EKSEKUSI |
| Owner decision | OWNER-DECIDED — 2026-11-30; see DEC-BRAIN-009 |
| Parent source baseline | 0fd34ff634d8089cc16a552a066676add1efe46a |
| JE source baseline | 282aafb08994481c3952bc50672499323a59eb8b |
| LOGOS source baseline | f07739a637f49a70e0005de749f1c625b0feec86 |
| Objective | Align Parent planning/execution boundaries, Child Diskusi/Code/App responsibilities and recursive file-loading transfer prompts across all registered repositories. |
| Scope | Governance, prompts, load manifests, navigation, checkpoint/status and adoption records only. No App/Firmware source, tests, dependencies, assets, workflows, builds or hardware operation. |

<!-- PARENT_DISKUSI_STATE_START -->

## Parent Diskusi Save-State — only Parent Diskusi writable region

### Current discussion

| Field | Current value |
|---|---|
| Discussion ID | BRAIN-CHILD-EXECUTOR-AND-FLUTTER-ALIGNMENT-001 |
| Owner request | OWNER-REQUESTED — 2026-11-30: standardize every registered Child transfer prompt to Eksekusi Code Full! and Eksekusi Build App!, remove the literal @Thinking prefix from dispatch starters, and ensure every Android/companion App in the Brain network uses Flutter by default. |
| Discussion state | DESIGN MAPPED — Parent and both registered Children inspected at live main; implementation has not started. |
| Live baselines | Brain-Memory 1e8cd875cfe29e24748d63c48216a3e60d2d5615 (27 entries); JE X FYZ 492f0a63e417a64b5472e4185a6bdac3615f47d8 (209 entries); LOGOS S10 c13b219017e85aed6f38dd8d7053ca50be61de10 (156 entries); all recursive trees complete, truncated=false. |
| Proposed Parent execution package | BRAIN-CHILD-APP-STANDARD-ALIGNMENT-001 — DRAFT; exact path plan and acceptance gates are defined below, but no active Parent execution authorization has been published. |
| Current Parent mode | DISKUSI — do not implement Child or ordinary Parent files in this mode. |
| Parent Diskusi write boundary | This bounded marker region in CHAT_TRANSFER.md plus the current interaction snapshot in 00_WORK_STATUS.md only. |

### Findings from live repositories

1. **Parent policy is stale relative to the owner's new direction.** MASTER_BRAIN.md and OPERATING_MODEL.md still define the old Child lanes as Eksekusi Code! / Eksekusi App! and use CODE_EXECUTION_TASK / APP_EXECUTION_TASK. MASTER_BRAIN.md also explicitly says LOGOS keeps Kotlin/Compose.
2. **JE X FYZ is the Flutter reference, but its dispatch contract is older.** JEXFYZ-App already owns a Flutter Android App. Its MASTER_PROMPT.md, CHAT_TRANSFER_PROMPTS.md, checkpoint and status still use Eksekusi Code! / Eksekusi App! with CODE_EXECUTION_TASK / APP_EXECUTION_TASK. Both JE slots are currently NONE; the project hardware hold remains unchanged.
3. **LOGOS has already adopted the intended App direction, but its prompts are not fully clean.** The current LOGOS master/checkpoint/manifest use Eksekusi Code Full! / Eksekusi Build App!, CODE_WORK_PACKAGE / BUILD_APP_TASK and Flutter. The active transfer starter blocks and current task-dispatch wording still contain @Thinking prefixes. BUILD_APP_TASK remains READY_FOR_BUILD_COMMAND — LOGOS-FLUTTER-001; CODE_WORK_PACKAGE remains NONE.
4. **The LOGOS Kotlin/Compose code is legacy only.** Its current owner-confirmed decision (2026-11-30) is Flutter; app/README.md specifies migration of the existing Kotlin/Compose simulator to Flutter while preserving the agreed feature/UI contract. This already-published Build App task must remain READY and must not be consumed by this governance alignment.
5. **The registry currently has two Child project bodies.** PROJECTS/INDEX.md registers JE X FYZ and LOGOS S10. JEXFYZ-Firmware is a binary-only artifact repository, not a prompt-bearing Child. Horizon-Cooler-App / Horizon-Cooler-Firmware are visible in the GitHub account but are not registered Child bodies in the current Brain index; do not silently mutate or treat them as covered by this package.

### Proposed canonical Parent–Child model

- **Parent remains unchanged:** one continuing Brain-Memory conversation, with only Diskusi! and Eksekusi!. Parent transfer prompt stays a Parent loader; it must not become a Child executor prompt.
- **Every registered Child uses the same three separate conversations:** Diskusi!, Eksekusi Code Full!, and Eksekusi Build App!. Each has its own complete starter and its own dedicated conversation.
- **Exact starter tokens:** the first line of the corresponding Child starter must be exactly Diskusi!, Eksekusi Code Full!, or Eksekusi Build App!. No @Thinking prefix, extra command, title, or appended commentary. Child executor starters are pasted once as the complete single message; only the Diskusi starter may accept additional owner context.
- **Task slots are standardized:** CODE_WORK_PACKAGE for Code Full and BUILD_APP_TASK for Build App. They are independent; a READY slot authorizes only its matching lane. Do not keep CODE_EXECUTION_TASK / APP_EXECUTION_TASK as active aliases.
- **Diskusi lane:** research, requirements, design, ordinary files, memory/prompts/indexes/task packets, scripts/tooling/workflows and non-App/non-Firmware code; never edit App or Firmware implementation source.
- **Eksekusi Code Full lane:** complete Firmware and explicitly assigned repository-Code implementation, connected tests/contracts/scripts/tooling; repair fixable in-scope failures iteratively until acceptance or a genuine blocker. It does not own Flutter App source, tests, Android runner/configuration or App build artifacts.
- **Eksekusi Build App lane:** complete Flutter App implementation, App-owned tests/assets, Android runner/configuration, Flutter dependencies, formatter/analyzer/tests, Android debug build, artifact and QC evidence. It must repair fixable in-scope failures iteratively until acceptance or a genuine blocker. It does not own Firmware source or physical hardware.
- **Recovery remains in the selected Child conversation and cannot create authorization or switch lanes.** Physical flashing, serial/device access, GPIO actuation, load energization, signing, production release and publication remain separately gated.

### Proposed global Flutter rule

- Flutter is the default and required framework for Android/mobile companion Apps in every registered Brain Child, including future registered Child Apps, unless the owner explicitly approves a documented exception.
- JE X FYZ remains the existing Flutter reference; LOGOS S10 must continue with the owner-approved Flutter migration task LOGOS-FLUTTER-001. Do not reintroduce Kotlin/Jetpack Compose as the active LOGOS App stack.
- App identity, screen design, UI behavior, domain rules, hardware boundaries and product requirements remain local to each Child. Shared Flutter knowledge is reusable engineering practice, not permission to copy another product's code or assumptions.
- Firmware and embedded display implementation are not Flutter targets. Do not convert Firmware, embedded UI drivers or other non-mobile project components.
- Flutter/Dart versions remain explicitly pinned and compatibility-tested per repository. The global policy sets the framework, not an unverified single SDK version across projects.
- Reusable Flutter engineering, UI-quality, accessibility, testing, Android-build and regression knowledge from JE must be reviewed and made available to LOGOS through an explicit skills/standards crosswalk. Copy/adapt only framework-generic material; exclude JE BLE/P1, ESP32-C3, OTA, product UI and hardware assumptions. Reusable discoveries from either Child must flow upward to Brain and downward to every applicable Child.

### Proposed execution path plan

**Parent Brain-Memory**
- MASTER_BRAIN.md; OPERATING_MODEL.md; DECISIONS/DECISION_LOG.md; CORE/SHARED_ENGINEERING_STANDARDS.md.
- PROJECTS/JE_X_FYZ.md; PROJECTS/LOGOS_S10.md; PROJECTS/ADOPTION_MATRIX.md.
- README.md; MEMORY_INDEX.md; CHANGELOG.md.
- CHAT_TRANSFER.md and 00_WORK_STATUS.md only as needed for the new authorized Parent checkpoint and final status. The Parent CHAT_TRANSFER_PROMPT.md remains the single-chat Diskusi!/Eksekusi! loader unless inspection proves a loader-only correction is needed.

**JE X FYZ — TenzoNkz/JEXFYZ-App**
- MASTER_PROMPT.md; CHAT_TRANSFER_PROMPTS.md; REPOSITORY_LOAD_MANIFEST.md; CHAT_RULES.md; AGENTS.md.
- CHAT_TRANSFER.md; 00_WORK_STATUS.md; BRAIN_MEMORY.md.
- README.md; MEMORY_INDEX.md; HANDOVER.md; PROJECT_STATE.md; CHANGELOG.md; REPOSITORY_UPGRADE_PLAN.md; SKILLS_INDEX.md.
- Any additional canonical file or test is included only if the live cross-reference/validator audit proves it contains an active command, task-slot or navigation contract that must be reconciled. Do not touch Flutter App/Firmware implementation source in this governance package.

**LOGOS S10 — TenzoNkz/Logos-S10-App**
- MASTER_PROMPT.md; CHAT_TRANSFER_PROMPTS.md; REPOSITORY_LOAD_MANIFEST.md; CHAT_RULES.md; AGENTS.md.
- CHAT_TRANSFER.md; 00_WORK_STATUS.md; BRAIN_MEMORY.md.
- README.md; REPOSITORY_GUIDE.md; PROJECT_STATE.md; HANDOVER.md; MEMORY_INDEX.md; CHANGELOG.md; REPOSITORY_UPGRADE_PLAN.md; SKILLS_INDEX.md.
- app/README.md; docs/templates/BUILD_APP_TASK_TEMPLATE.md; scripts/check_task_slots.py; scripts/test_check_task_slots.py.
- Add/update only those local Flutter skill definitions and their mirrors that the reviewed crosswalk demonstrates are needed. Do not alter app/** implementation, firmware/** implementation, tests for product behavior, dependencies, assets or workflows in this governance package.

### Current task state — preserve exactly

- JE X FYZ: both current legacy slots are NONE. When the new slot contract is adopted, migrate them to CODE_WORK_PACKAGE = NONE and BUILD_APP_TASK = NONE; do not invent or start an implementation task. Hardware hold remains unchanged.
- LOGOS S10: CODE_WORK_PACKAGE = NONE; BUILD_APP_TASK = READY_FOR_BUILD_COMMAND — LOGOS-FLUTTER-001. Preserve the exact READY task and all acceptance/safety constraints. Do not consume it from Parent or Code Full.
- Parent: no READY cross-repository package exists yet. This discussion does not execute child starters and does not build the LOGOS App.

### Acceptance gates for the future Parent Eksekusi package

1. Parent MASTER_BRAIN, OPERATING_MODEL and DECISION_LOG agree on the Child command names, separate subchats, exact no-prefix starter rule, standardized task slots and Flutter default for mobile Apps.
2. JE and LOGOS master policies, manifests, prompts, checkpoints, task slots, statuses and navigation all agree with that single contract.
3. Every active Child transfer starter begins with its exact command token and contains no @Thinking prefix. Active dispatch strings in canonical task records and indexes use the same exact command. Historical archives remain intact but are clearly historical.
4. Both registered Children use CODE_WORK_PACKAGE and BUILD_APP_TASK only. JE's two NONE states remain NONE; LOGOS's existing LOGOS-FLUTTER-001 READY state remains READY.
5. Flutter is the active mobile-App framework in both projects. LOGOS's legacy Kotlin/Compose references are marked superseded/history only; the LOGOS Flutter app specification and existing task remain authoritative.
6. Cross-Child Flutter skills/standards are reviewed for generic applicability, provenance is preserved, and no JE-specific BLE/P1/ESP32-C3/OTA/product assumptions are copied into LOGOS.
7. The Parent adoption matrix records exact Child adoption commits and any residual gaps. Every registered Child reads the new Parent policy revision and updates its Brain pin after actual adoption.
8. All changed files are read back; exact diff/path allowlists are reviewed; each repository's relevant documentation/slot tests and CI are run or explicitly marked NOT RUN/BLOCKED; final recursive trees are complete (truncated=false).
9. No application build, Firmware build, signing, release, flashing, serial/device access, GPIO actuation, load energization or physical validation is performed as part of this governance alignment.

### Scope boundaries

- Current target set: Parent Brain-Memory plus the two registered Child bodies, JE X FYZ and LOGOS S10.
- Binary-only artifact repositories are not prompt-bearing project bodies and remain untouched.
- Horizon-Cooler-App / Horizon-Cooler-Firmware are not registered in PROJECTS/INDEX.md; include them only after a separate owner decision registers/identifies them as active Child projects.
- No source implementation, tests of product behavior, dependency changes, asset changes, App/Firmware builds or physical operations are authorized by this discussion state.

### Next action

Publish this exact cross-repository allowlist and acceptance matrix as a READY Parent checkpoint only in Parent Eksekusi! after the owner switches modes. Until then, remain in Parent Diskusi! and make no implementation writes.

<!-- PARENT_DISKUSI_STATE_END -->


### Final workflow contract

- Parent: one chat, two commands. Diskusi plans for every named repository and saves only Parent discussion state/checkpoint plus current status. Eksekusi implements one complete READY Parent package across exact named repository/path allowlists.
- Child: three independent subchats. Diskusi can directly edit ordinary files and non-App/non-Firmware code, but not App/Firmware implementation source. Eksekusi Code owns CODE_EXECUTION_TASK. Eksekusi App owns APP_EXECUTION_TASK and must iteratively repair in-scope failures until acceptance or a genuine blocker.
- Child executor prompts are sent as the complete single prompt only, with no separate command, task title or appended words. Diskusi may include additional context.
- Every repository has a REPOSITORY_LOAD_MANIFEST.md; transfer prompts use recursive folder scopes instead of embedded project facts/source excerpts.
- Parent-authorized Child paths do not require duplicate local task slots for those exact paths, but Child technical and stricter safety constraints remain binding.
- Existing Child task readiness is preserved: JE Code/App slots remain NONE; LOGOS App remains READY only in APP_EXECUTION_TASK and is not consumed by this governance task.

### Changed-path allowlists

- Parent Brain-Memory: MASTER_BRAIN.md, OPERATING_MODEL.md, CHAT_TRANSFER_PROMPT.md, REPOSITORY_LOAD_MANIFEST.md, DECISIONS/DECISION_LOG.md, CHAT_TRANSFER.md, 00_WORK_STATUS.md, README.md, MEMORY_INDEX.md, CHANGELOG.md.
- JE X FYZ: MASTER_PROMPT.md, CHAT_TRANSFER_PROMPTS.md, REPOSITORY_LOAD_MANIFEST.md, CHAT_RULES.md, AGENTS.md, README.md, MEMORY_INDEX.md, CHAT_TRANSFER.md, 00_WORK_STATUS.md, BRAIN_MEMORY.md, CHANGELOG.md.
- LOGOS S10: MASTER_PROMPT.md, CHAT_TRANSFER_PROMPTS.md, REPOSITORY_LOAD_MANIFEST.md, CHAT_RULES.md, AGENTS.md, README.md, MEMORY_INDEX.md, CHAT_TRANSFER.md, 00_WORK_STATUS.md, BRAIN_MEMORY.md, CHANGELOG.md.

### Execution evidence

Final adoption and validation evidence is recorded in PROJECTS/ADOPTION_MATRIX.md. Parent policy commit: 66cf62baf7631a145cdad7d25ca9458f061e6678 (27-entry complete tree, truncated=false). JE current main: 492f0a63e417a64b5472e4185a6bdac3615f47d8 (status-only closeout); Documentation Validation SUCCESS on exact content commit ed865380e78161feae328e86b2c5e88665c3118f (19/19 tests, 66 Markdown files). LOGOS current main: 95e3dcd3c666108e4d88151997f640964cef7bbe (status-only closeout); Documentation Validation SUCCESS on exact content commit a882eeea4dd39ce6db6961d712b86acba0b97300 (12/12 tests, 71 Markdown files, 77 tracked files). JE/LOGOS tree inventories are complete: 209/111 entries, truncated=false. Parent Documentation Validation NOT RUN because no applicable workflow exists. No App/Firmware source, tests, dependencies, workflows, builds or physical operations were changed or performed.

### Stop condition

Satisfied: all three live main branches and complete trees were re-fetched; every changed governance/transfer file was read back; baseline-to-final compares matched the approved path sets; child validation outcomes are exact-SHA linked; JE Code/App remain NONE; LOGOS Code remains NONE and LOGOS-APP-001 remains READY in its matching App slot; the adoption matrix records the final Child heads.

<!-- ACTIVE_CHECKPOINT_END -->

