# Repository Architecture and Exact-Alignment Standard

Status: OWNER-DECIDED — canonical structure and hygiene contract for Brain-Memory, JE X FYZ and LOGOS S10.

## Exact alignment objective

The three repositories are one shared engineering system with three distinct bodies. Equivalent roles MUST occupy the exact same relative path. Root directory order, folder taxonomy, spelling, case, depth and navigation pattern MUST remain aligned. Product source, hardware facts and evidence remain local to their owning repository; parity never means copying incompatible payload.

## Exact root contract

Every root contains exactly three tracked files: `.gitignore`, `AGENTS.md` and `README.md`. The exact common root directory sequence is:
1. `.agents/`
2. `.github/`
3. `archive/`
4. `app/`
5. `brain/`
6. `docs/`
7. `evidence/`
8. `firmware/`
9. `hardware/`
10. `scripts/`
11. `tests/`

No loose technical Markdown, status, changelog, build report, Flutter package file, source file or miscellaneous directory may remain at root. Parent has README-only indexes in app/, firmware/ and hardware/; no Child source, BOM or pin map is copied into Parent.

## Shared paths and governance roles

All three use `.agents/skills/`, `.github/skills/`, `.github/workflows/documentation-validation.yml`, `archive/`, `app/`, `brain/{policy,operations,memory,maps,integration,registries}/`, `docs/{architecture,decisions,design,engineering,glossary,interfaces,legal,product,records,research,requirements,safety,templates,validation}/`, `evidence/{app,firmware,hardware,repository}/`, `firmware/sketches/`, `hardware/{components,datasheets,interfaces,pinout,power,thermal,hydraulic}/`, `scripts/` and `tests/{app,firmware,integration,repository}/`.

Exact governance files live in:
- `brain/policy/{MASTER_POLICY,OPERATING_MODEL,CHAT_RULES}.md`
- `brain/operations/{00_WORK_STATUS,CHAT_TRANSFER,CHAT_TRANSFER_PROMPTS,SYNC_PROTOCOL}.md`
- `brain/memory/{MEMORY_INDEX,PROJECT_STATE,HANDOVER,CHANGELOG}.md`
- `brain/maps/{REPOSITORY_LOAD_MANIFEST,REPOSITORY_UPGRADE_PLAN,REPOSITORY_GUIDE,REPOSITORY_LAYOUT_PROFILE,SKILLS_INDEX}.md`
- `brain/integration/PARENT_BRAIN.md`

Parent owns global registries. Child registry paths are local indexes/pointers, never duplicate global copies. Flutter tests stay in app/test; root tests are repository, firmware-host and integration tests.

## Role boundaries — DEC-BRAIN-017

Parent has exactly two dedicated, separate conversations: Diskusi! and Eksekusi!. Parent Diskusi writes only concise state inside the bounded save-state markers and matching current status; Parent Eksekusi implements one READY package and persists through its exact metadata allowlist.

Each Child has three distinct conversations. All roles read the complete repository. Diskusi writes decisions, discussion checkpoints, status/memory and approved task packets only. Code Full implements CODE_WORK_PACKAGE with task-scoped writes across the repository. Build App executes BUILD_APP_TASK and may repair minimum build-blocking App/test/Android configuration/designated workflow defects only within exact REPAIR_ALLOWLIST paths and operations; the default maximum is three repair cycles. A Parent READY package is the single authorization for its enumerated operations across every named repository; no duplicate Child-local approval is required. Child-local work outside the Parent package retains its local task authority.

Preserve product and evidence ownership, protected firmware and hardware boundaries, least-privilege workflow permissions, pinned actions, immutable history and separate production/release/signing/device/physical-operation gates.

## Mechanical hygiene

New/modified text uses UTF-8 without BOM, LF and exactly one final newline. Markdown uses spaces, no trailing whitespace, consistent heading hierarchy and aligned table columns. Directory names are lowercase kebab-case; technical Markdown filenames use UPPER_SNAKE_CASE.md except ADR IDs/tool-required names; skill slugs are lowercase kebab-case. One fact has one canonical home.

## Evidence and acceptance

.agents/skills/<slug>/SKILL.md is canonical; .github/skills mirror bytes exactly. Archives are immutable. Every tracked file has one inventory row. Generated outputs, caches, binaries, machine-local config and credentials are not committed. A phase passes only after exact-SHA read-back, changed-path comparison, complete tree, parity, mirror, link, inventory and exact-SHA CI checks. Skipped or failed gates are not passes.

## DEC-BRAIN-019 — current Parent/Child execution role boundaries

- Parent Brain-Memory retains two separate conversations: Diskusi! (global Child-Diskusi equivalent) and Eksekusi! (global Child Code Full equivalent). Parent Diskusi may read/write role-relevant discussion artifacts across assigned repositories without folder deny-list; Parent Eksekusi implements only one exact READY Parent package at a time.
- Parent Eksekusi may modify Child App/Firmware/code paths only when explicitly listed in that Parent package and may run source-level validation. It must not invoke App build workflows, Android/Gradle/Flutter build commands or APK/AAB artifact operations.
- JE X FYZ and LOGOS S10 retain three Child-local conversations. Child Build App remains Child-owned and may repair only exact task-declared WRITE_OBJECTIVE/WRITE_SCOPE. A run-only task uses WRITE_SCOPE=NONE and zero repair cycles; otherwise exact path/operation entries and a 1–3 retry cap are required.
- Role capability is not blanket task authorization. Preserve product interfaces, requirements, source ownership, security, release, Firmware and physical-safety constraints. No role may modify an unlisted path or perform a high-impact external action by implication.
- This current section supersedes older active architecture wording that makes Parent Diskusi save-state-only or Child Build App universally repository-read-only.

## DEC-BRAIN-022 — Active owner-delegated Parent takeover

The latest explicit owner instruction may designate one Parent conversation as the single end-to-end executor for a bounded repository-family incident/takeover. When DEC-BRAIN-022 is active, the designated Parent conversation may coordinate and execute scoped work across Parent and registered Child repositories, including source/code implementation, source-quality CI, owner-gated App build/QC/artifact verification, and a separately owner-authorized Release. This supersedes ordinary role routing only for the named takeover and does not authorize unlisted paths or unrelated operations.

For the current takeover, Parent Diskusi is the designated single writer. Parent Eksekusi and Child conversations must not concurrently modify or trigger the same named tasks. Record exact repository/path/operation scopes, evidence, task states, and handoffs in canonical checkpoints. A failed run is diagnosed from its actual log; do not repeat it unchanged. Create a new scoped task and exact-SHA validation after a source correction. Preserve separate Debug/Release, signing, firmware, device, hardware and physical safety gates. Hardware and physical work may remain blocked where no device, datasheet, measurement or bench evidence is available.
