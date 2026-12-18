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

Parent has exactly two dedicated, separate conversations: `Diskusi!` and `Eksekusi!`, which together form one Parent-as-team operating model. Parent Diskusi is the global Child-Diskusi equivalent and prepares the coordinated READY package, persisting its bounded state. Parent Eksekusi is the team executor equivalent to both Child Code Full and Child Build App for the exact package; it may implement, source-validate, build/QC and verify artifacts only when those phases and exact operations are listed.

Each Child has three distinct conversations for independent local work. All roles read the complete repository. Child Diskusi writes decisions, discussion checkpoints, status/memory and approved task packets only. Child Code Full implements CODE_WORK_PACKAGE with task-scoped writes across the repository. Child Build App executes BUILD_APP_TASK and may repair minimum build-blocking App/test/Android configuration/designated workflow defects only within exact REPAIR_ALLOWLIST paths and operations; the default maximum is three repair cycles. A Parent READY package is the single authorization for its enumerated operations across every named repository; no duplicate Child-local approval is required for those operations. Children remain independent outside the Parent package.

Preserve product and evidence ownership, protected firmware and hardware boundaries, least-privilege workflow permissions, pinned actions, immutable history and separate production/release/signing/device/physical-operation gates.

## Mechanical hygiene

New/modified text uses UTF-8 without BOM, LF and exactly one final newline. Markdown uses spaces, no trailing whitespace, consistent heading hierarchy and aligned table columns. Directory names are lowercase kebab-case; technical Markdown filenames use UPPER_SNAKE_CASE.md except ADR IDs/tool-required names; skill slugs are lowercase kebab-case. One fact has one canonical home.

## Evidence and acceptance

.agents/skills/<slug>/SKILL.md is canonical; .github/skills mirror bytes exactly. Archives are immutable. Every tracked file has one inventory row. Generated outputs, caches, binaries, machine-local config and credentials are not committed. A phase passes only after exact-SHA read-back, changed-path comparison, complete tree, parity, mirror, link, inventory and exact-SHA CI checks. Skipped or failed gates are not passes.

## DEC-BRAIN-019 — current Parent/Child execution role boundaries

- Parent Brain-Memory retains two separate conversations: `Diskusi!` (global Child-Diskusi equivalent and team planning) and `Eksekusi!` (Parent-as-team executor equivalent to Child Code Full and Child Build App). Parent Eksekusi may implement, source-validate, build/QC and verify artifacts only for one exact READY Parent package at a time.
- A Parent App/build phase must explicitly name the repository, source SHA/tree, workflow/trigger, exact paths/operations, artifact/QC gates, repair scope and stop conditions. No build or artifact is inferred from source validation.
- JE X FYZ and LOGOS S10 retain three Child-local conversations for work outside the Parent package. Child Build App remains available for Child-local work and may repair only exact task-declared WRITE_OBJECTIVE/WRITE_SCOPE. A run-only task uses WRITE_SCOPE=NONE and zero repair cycles; otherwise exact path/operation entries and a 1–3 retry cap are required.
- Role capability is not blanket task authorization. Preserve product interfaces, requirements, source ownership, security, release, Firmware and physical-safety constraints. No role may modify an unlisted path or perform a high-impact external action by implication.
- This current section supersedes older active architecture wording that makes Parent Eksekusi Code Full-only or reserves all Parent App/build execution to Child Build App.

## DEC-BRAIN-022 — Active owner-delegated Parent takeover

The latest explicit owner instruction may designate one Parent conversation as the single end-to-end executor for a bounded repository-family incident/takeover. When DEC-BRAIN-022 is active, the designated Parent conversation may coordinate and execute scoped work across Parent and registered Child repositories, including source/code implementation, source-quality CI, owner-gated App build/QC/artifact verification, and a separately owner-authorized Release. This supersedes ordinary role routing only for the named takeover and does not authorize unlisted paths or unrelated operations.

For the current takeover, Parent Eksekusi is the designated single writer under DEC-BRAIN-023 and BRAIN-JE-LOGOS-CLEAR-001; Parent Diskusi prepares and persists the handoff only. Parent Eksekusi and Child conversations must not concurrently modify or trigger the same named tasks. Record exact repository/path/operation scopes, evidence, task states, and handoffs in canonical checkpoints. A failed run is diagnosed from its actual log; do not repeat it unchanged. Create a new scoped task and exact-SHA validation after a source correction. Preserve separate Debug/Release, signing, firmware, device, hardware and physical safety gates. Hardware and physical work may remain blocked where no device, datasheet, measurement or bench evidence is available.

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
