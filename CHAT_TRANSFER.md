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


## BRAIN-CHAT-PROMPT-BUDGET-001 — COMPLETED

| Field | Value |
|---|---|
| Task ID | BRAIN-CHAT-PROMPT-BUDGET-001 |
| Status | COMPLETED — the 10-prompt lifecycle is recorded in Parent policy and adopted by both registered Child repositories |
| Parent policy commit | `506b79c6103b28f1f14631dcb5d94bce321fd02d` — MASTER_BRAIN.md, OPERATING_MODEL.md, CORE/SHARED_ENGINEERING_STANDARDS.md and DEC-BRAIN-012 |
| JE X FYZ adoption commit | `41840f67e53bdf1166c5c45f6ccaed0c418f71c0` — eight governance/navigation/status files |
| JE Documentation Validation | SUCCESS — run `46479051220`, job `142061043090`, exact commit `41840f67e53bdf1166c5c45f6ccaed0c418f71c0`; all workflow steps succeeded |
| LOGOS S10 adoption commit | `9d2e5b9afea3d4526ebfa7fcaad99a0a35ec14d7` — eight governance/navigation/status files |
| LOGOS Documentation Validation | SUCCESS — run `46479249958`, job `142061764891`, exact commit `9d2e5b9afea3d4526ebfa7fcaad99a0a35ec14d7`; all workflow steps succeeded |
| Counter model | 10 separately submitted owner/user messages per individual conversation; assistant/tool activity excluded |
| Thresholds | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED and mandatory closeout |
| Parent conversation state | `PROMPT 2/10 — NORMAL` at this checkpoint snapshot |
| Child conversation state | Independent per live Child subchat; no active Child counter is inferred or stored here |
| Scope / exclusions | Documentation, policy, starters, handoff and status only. No App/Firmware source, product tests, dependencies, assets, workflow definitions, builds, releases or physical operations changed. |
| Registered bodies | Brain-Memory, JE X FYZ and LOGOS S10. Separate JE firmware artifact repository is not registered in the Parent adoption matrix and was not changed. |

Transfer rule: prompt 9 prepares the complete ready-to-paste handoff; prompt 10 closes the current bounded request and emits the final handoff. A fresh conversation starts at 1/10. The counter is a workflow convention, not a client-enforced performance guarantee.


<!-- PARENT_DISKUSI_STATE_START -->

## Parent Diskusi Save-State — only Parent Diskusi writable region

### Current discussion

| Field | Current value |
|---|---|
| Discussion ID | BRAIN-REPOSITORY-ARCHITECTURE-UNIFICATION-001 |
| Owner direction | OWNER-REQUESTED — 2026-12-01: reorganize folders, file placement and the complete operating method across Parent Brain-Memory and both registered Child repositories so they follow one shared architecture and route rather than divergent layouts |
| Discussion result | Repository architecture audit completed; one common target architecture and phased migration plan proposed. No source files or Child repository files were moved or edited by this Diskusi. |
| Package | BRAIN-REPOSITORY-ARCHITECTURE-UNIFICATION-001 |
| Package status | DRAFT — target architecture and phased plan recorded; exact per-file mapping, path-reference audit and executable allowlist must be finalized before Eksekusi |
| Parent reviewed HEAD | 3a79562c3e9690c7b18c1594f7453316fbb9f76e; recursive tree 27 entries; truncated=false |
| JE X FYZ reviewed HEAD | abdb5930b975b75c427f0503d10e670c02f6da3c; recursive tree 209 entries; truncated=false |
| LOGOS S10 latest reviewed HEAD | 2f916c4048021a84142e72348d459dc7d1e4b7ef; recursive tree 173 entries; truncated=false |
| Parent conversation counter | PROMPT 3/10 — NORMAL |
| Child active work boundary | LOGOS-FLUTTER-001 is IN_PROGRESS in the original Eksekusi Build App! conversation. Do not alter app/**, its workflow, task packet or related build paths until that task completes and its exact-SHA acceptance evidence is recorded. |
| JE active work boundary | CODE_WORK_PACKAGE = NONE; BUILD_APP_TASK = NONE; hardware/product hold remains PAUSED — WAITING_FOR_HARDWARE. |
| Parent Diskusi write boundary | This PARENT_DISKUSI_STATE_START / END region and the corresponding current interaction snapshot in 00_WORK_STATUS.md only. |

### Live repository audit

| Area | Parent Brain-Memory | JE X FYZ | LOGOS S10 |
|---|---|---|---|
| Current recursive tree | 27 entries | 209 entries | 173 entries |
| Root organization | Compact root plus global registry folders BUGS, CORE, DECISIONS, DISCOVERIES, PROJECTS, TEMPLATES, TOOLS | Large flat root with many project/engineering Markdown files; Flutter project currently at repository root | Smaller root; organized docs/, hardware/, firmware/, app/, tests/, scripts/ |
| Flutter project | Not applicable | Root-level lib/, android/, assets/, test/, pubspec.yaml, pubspec.lock, analysis_options.yaml | Complete Flutter project under app/ including lib/, test/, android/, pubspec.yaml and pubspec.lock |
| Technical documentation | Global canonical policy and registries | Subject notes dispersed across root; no common docs/ taxonomy | docs/ already exists with decisions/, research/, records/, templates/; hardware/ separate |
| Tests | No common repo-check scripts or Parent CI workflow | Flutter tests in root test/; scripts include Markdown link checker only | Flutter tests in app/test/; repository-level tests/ and scripts include Markdown, inventory and task-slot checkers |
| Workflows | No applicable validation workflow in current complete tree | Documentation Validation, Flutter validation and separate owner-gated release/build-trigger workflow | Documentation Validation and Flutter Android build/QC workflow |
| Skills | Global shared registries, no Child skill tree | .agents/skills canonical plus .github/skills mirrors; larger product-specific Flutter/JE skill set | .agents/skills canonical plus .github/skills mirrors; LOGOS-specific hardware/firmware skill set |

Key finding: the two Children currently use different physical application roots and documentation taxonomies. JE's Flutter package is at repository root; LOGOS's is under app/. JE has no docs/ taxonomy and stores many technical records at root; LOGOS separates docs/, hardware/, firmware/, app/, tests/ and scripts/. Their workflow filenames and build/release models also differ. This creates path-specific loading, CI, inventory, navigation and maintenance behavior even though their task roles are already standardized.

### Proposed canonical repository architecture — ASSISTANT-PROPOSED

The target is one shared folder contract and one shared lifecycle. Project-specific engineering content, SDK versions, product features, hardware and release requirements remain local; they are not copied between repositories.

**Common root and governance spine**

Root should contain only the public entrypoints and files that a platform/tool strictly requires: README.md, AGENTS.md, .gitignore, LICENSE (when applicable), plus build/config files only when a tool cannot be scoped under its component directory.

All three repositories use the same governance folder and the same canonical relative paths:

```text
brain/
  policy/
    MASTER_POLICY.md
    OPERATING_MODEL.md
  operations/
    CHAT_RULES.md
    CHAT_TRANSFER.md
    CHAT_TRANSFER_PROMPTS.md
    00_WORK_STATUS.md
  memory/
    MEMORY_INDEX.md
    PROJECT_STATE.md
    HANDOVER.md
    CHANGELOG.md
    BRAIN_MEMORY.md              # Child Parent-policy pointer; Parent-only equivalent is not required
  maps/
    REPOSITORY_LOAD_MANIFEST.md
    REPOSITORY_UPGRADE_PLAN.md
    SKILLS_INDEX.md
  registries/                    # Parent-only global registries
    bugs/
    standards/
    decisions/
    discoveries/
    projects/
    tools/
    templates/
```

Parent and Child roles keep different content in the same policy slot: Parent policy describes global governance/orchestration; each Child policy describes local product authority and safety. Root AGENTS.md remains a minimal tool entrypoint and points to brain/policy/MASTER_POLICY.md. README.md remains the human entrypoint and links into brain/ and docs/.

**Common product-engineering layout for both Children**

```text
docs/
  README.md
  product/
  requirements/
  architecture/
  design/
  interfaces/
  safety/
  validation/
  research/
  decisions/
  records/
  templates/
app/                             # One complete standalone Flutter project
  README.md
  pubspec.yaml
  pubspec.lock
  analysis_options.yaml
  lib/
  test/
  assets/
  android/
firmware/
  README.md
  ...                            # Same firmware workspace contract; toolchain-safe sketch entrypoint
hardware/
  README.md
  components/
  pinout/
  power/
  interfaces/
  datasheets/
tests/
  repository/
  firmware/
  integration/
scripts/
.agents/skills/                   # Canonical skill definitions
.github/skills/                   # Byte-identical compatibility mirrors
.github/workflows/
archive/
```

The precise Firmware source subfolders must be chosen only after checking the actual compiler/ArduinoDroid packaging contract. Never move an Arduino sketch merely to satisfy a folder aesthetic. app/test is reserved for Flutter's test discovery; tests/ is reserved for repository-wide, Firmware-host, and integration checks. Generated build/, caches, local SDKs, APKs and other build outputs remain untracked/ignored; CI artifacts are uploaded rather than committed.

**Same folder purpose, same execution route**

- Parent remains the global coordinator with its one continuing Parent conversation and Diskusi! / Eksekusi! commands. It does not become a product implementation repo.
- Both Children use exactly the same three dedicated conversations: Diskusi!, Eksekusi Code Full!, Eksekusi Build App!.
- Both Children use exactly the same task slots: CODE_WORK_PACKAGE for Firmware/repository Code and BUILD_APP_TASK for the complete Flutter App.
- The same work lifecycle applies everywhere: LOAD live main/tree → classify scope → DISKUSI and define acceptance → persist one bounded package → execute only in its authorized lane → run the same applicable validation contract → review diff/read-back/inventory → update memory/status/handover → transfer at the prompt thresholds.
- Shared scripts and workflow contracts should have the same paths, interfaces, naming, reporting format and trigger philosophy across Parent/Children. Project-specific workflow variables, toolchain pins and hardware tests remain per-project.
- Documentation validation should be standardized as documentation-validation.yml in all three repos. Add the same link, inventory and task-slot/checkpoint integrity checker interfaces; the Parent gets a real documentation validation workflow rather than remaining NOT RUN by design.
- Both Children should use the same app-validation.yml structure and commands from working-directory app/: locked dependencies, formatter, analyzer, tests and a debug build/artifact. Project SDK versions stay pinned locally. JE's separate owner-gated production release process remains a distinct, explicit workflow and must not be folded into ordinary CI.
- Firmware validation follows one common report/checkpoint interface, but only runs a compiler/static checker supported by the exact project toolchain. No flashing, serial/device access or physical operation is implied.

### Migration phases — apply in the same order to both Children

1. **Freeze and baseline:** capture all live HEADs, recursive inventories, path references, current task slots, workflows, links, skill mirrors and build artifacts. Do not touch active App/Firmware paths.
2. **Parent architecture contract:** create the global repository architecture standard and decision; define the common canonical path map, naming, ownership, workflow contract and compatibility/deprecation policy. Parent policy first.
3. **Governance spine migration:** move Parent/Child policy, prompts, chat rules, checkpoints, status, memory maps, indexes, handovers and manifests into the same brain/ subpaths. Update all Markdown, AGENTS, README, skills and workflow references in one dependency-ordered pass. Preserve short compatibility pointers until all consumers are updated.
4. **Technical-document migration:** map every existing subject record to docs/ taxonomy or hardware/ register ownership; preserve history and provenance. No silent deletion or duplicated competing source of truth.
5. **App structure parity:** keep LOGOS's existing app/ layout as the Child baseline; migrate JE's root-level Flutter package into app/ (lib, test, assets, android, pubspec, lockfile, analysis options) and update every build/test/release/workflow reference. This phase is blocked until LOGOS-FLUTTER-001 is completed and the original Build App lane has closed its active allowlist.
6. **Firmware and hardware parity:** align folder entrypoints, README contracts, component registers, pinout/power records, test placement and toolchain handoff. Preserve project-specific boards and interfaces; confirm ArduinoDroid/IDE compatibility before relocating sketch entrypoints.
7. **Shared tooling and CI parity:** align script names/interfaces, unit tests, inventories, .agents/.github skill mirror rules, documentation-validation.yml and app-validation.yml; update every workflow path filter to app/** and shared docs/brain paths. Keep release gated and separate.
8. **Remove transitional paths:** only after full reference search and CI proof, remove duplicate/obsolete files and old path shims. Update inventories and navigation.
9. **Cross-repository closeout:** verify exact paths, all links, identical shared governance schemas, matching skill mirrors, both Child app directory shapes, exact task slots, all CI terminal states and full recursive trees. Update Parent adoption matrix only from verified evidence.

### Structural constraints and safety

- Do not interrupt or re-scope LOGOS-FLUTTER-001; its current BUILD_APP_TASK is IN_PROGRESS and its allowlist owns app/** plus the Flutter workflow. The architecture migration's App phase must wait for task completion.
- Do not change JE hardware hold or treat its NONE slots as permission to start product work.
- Do not copy JE's BLE/P1, OTA, localization, Quiet Luxury or ESP32-C3 details into LOGOS. Do not copy LOGOS's ESP32-S3, Peltier, hydraulic, condensation or Liquid Glass product assumptions into JE.
- Do not force the same SDK/package versions, Firmware platform, UI or release artifact on both products. Standardize file purpose and process, not incompatible technical facts.
- Do not create a parallel source of truth for the same fact. Each requirement, design decision, build result, test result, hardware identity and safety constraint has one canonical owner and explicit links elsewhere.
- No file moves or deletions occur before the path-reference audit and a bounded exact allowlist. Any path move must update all callers, Markdown links, CI filters, scripts, package commands, task packets, inventory and handover in the same phase.
- Preserve .agents/skills as canonical and .github/skills as mirrors. Shared generic skills may be normalized; product-specific skills remain local.
- Each phase must be independently reviewable, reversible and validated on exact SHA. Never combine App source refactoring with directory-only moves unless separately authorized.

### Acceptance criteria

1. Parent and both Children use the same brain/ governance path map and same document ownership model.
2. Both Children use the same docs/ taxonomy and the same relative paths for the same information categories.
3. Both Flutter projects are complete under app/ and use app/lib, app/test, app/assets, app/android, app/pubspec.yaml and app/pubspec.lock.
4. Both Children use firmware/, hardware/, tests/, scripts/, .agents/skills/, .github/skills/ and .github/workflows/ with the same purpose and documented ownership.
5. Both Child README/AGENTS/Master/manifest/index/transfer/checkpoint/task/skills files all resolve to the same operating sequence and folder contract.
6. Shared repository checkers and docs-validation workflow have the same path, interface and acceptance semantics across all three repositories.
7. Both Child App validation workflows have the same phases and run from app/, while SDK pins, output type and any owner-approved release workflow remain product-local.
8. Parent and Child roles remain clear; Child lane/task-slot names are identical; the 10-prompt transfer lifecycle is identical across all chats.
9. Every moved path has a complete reference update, preserved historical provenance, inventory entry, exact read-back and passing applicable validation.
10. No source behavior, dependencies, safety invariants, hardware contracts, release permissions or product requirements change merely because paths move.

### Current blocker and next action

The latest LOGOS live status says BUILD_APP_TASK = IN_PROGRESS — LOGOS-FLUTTER-001 in its original Eksekusi Build App! conversation. Continue that task to its own acceptance and closeout first. This architecture package remains DRAFT. Once the Build App task is COMPLETED and both its source/runner/workflow baseline and validation evidence are stable, refine the exact file-by-file move manifest and prepare a separate bounded Parent Eksekusi package. No Child implementation is authorized by this Diskusi save-state.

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

