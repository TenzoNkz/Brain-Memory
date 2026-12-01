# Repository Architecture Standard

Status: OWNER-DECIDED architecture baseline, implemented first in the Parent and adopted by each Child through separate exact-SHA commits.

## 1. Objective and invariants

All registered repositories use one predictable repository architecture, one canonical location per information class, one shared role-based workflow, and a consistent transfer contract. Structural consistency does not require identical product code, SDKs, hardware, safety rules, release controls, or toolchain versions.

The architecture must satisfy these invariants:

1. Every tracked file has one documented purpose and one canonical owner.
2. Equivalent governance roles use the same relative paths in Parent and Children.
3. Both Children use the same relative paths for equivalent product, App, Firmware, hardware, validation, test, tooling and evidence roles.
4. Repository roots remain navigational and contain no loose technical notes, status records, build reports, indexes or implementation source.
5. No empty directory scaffolding, duplicate active authority, stale compatibility path or orphan tracked file remains after its migration phase.
6. Moves preserve content and history; content changes are separate, reviewable operations where practical.
7. Every migration phase has an exact base SHA, ADD/MODIFY/MOVE/DELETE allowlist, dependency/reference map, validation, read-back and recovery path.
8. A directory move never authorizes product behavior, architecture, dependencies, safety, release, signing, device or physical-operation changes.
9. Active task allowlists are hard locks. Migration work must wait or use disjoint paths.
10. Archives and historical evidence remain immutable unless an explicit archival correction is authorized.

## 2. Root contract

### Parent Brain-Memory

The Parent root contains only:
- `README.md` — short human entrypoint.
- `AGENTS.md` — short agent entrypoint.
- required repository metadata such as `.gitignore` and `LICENSE`, when applicable.
- `brain/`, `docs/`, `tests/`, `scripts/`, `evidence/`, `archive/`, `.agents/` and `.github/` when they have real contents.

The Parent must not contain empty `app/`, `firmware/` or `hardware/` directories.

### Both Child repositories

The same root contract applies, with product-owned directories:
- `app/` — the complete standalone Flutter package.
- `firmware/` — Firmware source and owner-tool handoff material.
- `hardware/` — verified hardware registers and source references.

Both Children otherwise share the same `brain/`, `docs/`, `tests/`, `scripts/`, `evidence/`, `archive/`, `.agents/` and `.github/` directory-purpose contract.

Tool-required root files may remain only when the relevant ecosystem requires them and the load manifest records their purpose. Do not retain a root file merely because it historically lived there.

## 3. Canonical governance spine

All three repositories use these equivalent relative paths:

```text
brain/
  README.md
  policy/
    MASTER_POLICY.md
    brain/policy/OPERATING_MODEL.md
    CHAT_RULES.md                 # Children only when role rules are local
  operations/
    brain/operations/00_WORK_STATUS.md
    brain/operations/CHAT_TRANSFER.md
    CHAT_TRANSFER_PROMPTS.md
    brain/operations/SYNC_PROTOCOL.md              # Parent canonical; Child pointer if needed
  memory/
    brain/memory/MEMORY_INDEX.md
    brain/memory/CHANGELOG.md
    PROJECT_STATE.md              # Children
    HANDOVER.md                   # Children
  maps/
    brain/maps/REPOSITORY_LOAD_MANIFEST.md
    REPOSITORY_UPGRADE_PLAN.md
    SKILLS_INDEX.md
    REPOSITORY_GUIDE.md           # Child guide when useful
  integration/
    PARENT_BRAIN.md               # Children; exact Parent policy/adoption pin
  registries/                     # Parent only
    bugs/SHARED_BUG_REGISTER.md
    standards/SHARED_ENGINEERING_STANDARDS.md
    decisions/DECISION_LOG.md
    discoveries/FINDINGS_LOG.md
    projects/
    tools/TOOL_PLUGIN_REGISTRY.md
    templates/
```

The Parent owns shared registries. Children link to Parent registries; they do not keep competing copies of global bugs, global standards, global decisions or global tool intelligence. Child-local project requirements and engineering facts remain in the Child.

Equivalent paths define equivalent file roles, not identical prose or permissions. Parent and Child master policies remain locally authoritative for their respective workspaces and must link to the shared Parent policy as appropriate.

## 4. Canonical Child product-engineering tree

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
  glossary/
  legal/

app/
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
  sketches/<SketchName>/<SketchName>.ino

hardware/
  README.md
  components/
  pinout/
  power/
  thermal/
  hydraulic/       # only where applicable
  interfaces/
  datasheets/

tests/
  README.md
  repository/
  firmware/
  integration/

scripts/
  README.md
  # maintainer tools only

evidence/
  README.md
  app/
  firmware/
  hardware/
  repository/
```

Rules:
- The full Flutter package, including its Android runner, assets, source, tests, lockfile and configuration, lives under `app/` in both Children. Never create `app/app/`.
- Flutter unit/widget tests remain under `app/test/`. The top-level `tests/` is reserved for repository integrity, Firmware-host and integration/hardware tests.
- Procedures and specifications belong in `docs/<category>/`, while actual run outputs and verification provenance belong in `evidence/<domain>/`.
- Hardware identity, pinout, power and component registers belong under `hardware/`. Requirements and system architecture belong under `docs/`.
- Firmware source deliverables are single `.ino` sketch files for the owner to compile manually with ArduinoDroid. The sketch directory and primary `.ino` filename must have the same basename. Do not create additional compiled binaries or split-source deliverables unless the owner changes this rule.
- Build APKs and generated build outputs remain CI artifacts, not tracked repository files. Evidence records include exact source SHA, workflow/run/job, artifact identity, checksum and result; do not copy generated APKs into the source tree.
- Archives stay read-only. Evidence is append-only where its record type requires it.

## 5. Naming and file hygiene

- Directory names use lowercase kebab-case.
- Governance and technical Markdown filenames use UPPER_SNAKE_CASE.md, except established ADR identifiers and tool-required filenames.
- Skill directories use lowercase kebab-case and contain canonical `SKILL.md` definitions.
- Source and configuration filenames follow their language/tool conventions.
- Do not create placeholder files or empty category folders. A folder exists only when it contains a real artifact or a useful README index.
- Root `README.md` and `AGENTS.md` are short navigators, not alternate copies of the master policy.
- One fact has one canonical document. Other documents link to it instead of maintaining duplicate copies.

## 6. Shared role and transfer contract

### Parent

Brain-Memory has one continuing conversation with two commands: `Diskusi!` and `Eksekusi!`. Parent Diskusi plans cross-repository work and writes only the authorized Parent discussion checkpoint/status. Parent Eksekusi implements a READY Parent package with exact per-repository path operations.

### Every Child

Each Child has three separate conversations with complete starters:
1. `Diskusi!` — design, requirements, review and direct maintenance of in-scope files except App/Firmware implementation source and App-owned implementation/verification code.
2. `Eksekusi Code Full!` — owns approved App implementation and Firmware `.ino` implementation. It consumes only `CODE_WORK_PACKAGE`.
3. `Eksekusi Build App!` — begins after Code Full closes successfully, consumes only `BUILD_APP_TASK`, runs actual App build/QC and repairs bounded App-only failures until the acceptance criteria pass or a genuine blocker is reached.

Mandatory sequence for new App/Firmware implementation work:

`Diskusi → READY CODE_WORK_PACKAGE → Eksekusi Code Full → successful exact-SHA closeout → READY BUILD_APP_TASK → Eksekusi Build App → exact-SHA build/evidence closeout`.

Build App may repair only App paths expressly included in its task allowlist. It cannot change Firmware source, compile Firmware, flash a device or conduct physical operations. The owner manually compiles the delivered `.ino` with ArduinoDroid; ChatGPT must label that result OWNER-MANUAL / NOT VERIFIED until the owner supplies evidence.

Existing in-flight tasks created before adoption of this sequence must finish in their original conversation and allowlist. They are not cancelled, rewound, duplicated or re-scoped by the architecture migration.

## 7. Shared tooling and CI contracts

Use consistent workflow names and responsibilities:
- `.github/workflows/documentation-validation.yml` — all repositories; links/fragments, repository inventory, canonical paths and task/checkpoint integrity.
- `.github/workflows/app-validation.yml` — Children; run from `app/` using project-pinned Flutter/Dart, locked dependencies, format, analyze, tests and requested build/artifact checks.
- `.github/workflows/firmware-validation.yml` — Children only when an exact, supported source/toolchain check is defined; no flashing or device access.
- `.github/workflows/app-release.yml` — optional Child-local owner-gated release workflow; existing protections must not be weakened.

Shared checker interfaces should use the same names and compatible CLI contracts across repositories. Project-specific differences belong in explicit profiles, not divergent command names. Maintainer tests belong under `tests/repository/`. `.agents/skills/` is canonical and `.github/skills/` is its byte-identical compatibility mirror where used.

## 8. Migration sequence and stop gates

1. Baseline each live `main`: exact HEAD, complete recursive tree, task slots, full inventories, internal links, source imports, scripts, workflow filters, starter prompts, skill mirrors and tool-path assumptions.
2. Publish and adopt this Parent architecture standard before any structural move.
3. Move Parent governance into `brain/`; update Parent entrypoints, manifest, links, indexes and all Child Parent-policy pointers.
4. Move Child governance into the same `brain/` relative paths; keep task slots and three starters coherent.
5. Classify each Child document by content and move it to the canonical `docs/`, `hardware/` or `evidence/` category.
6. Align scripts, test layout, inventory/checker interfaces and validation workflows across Parent and Children.
7. Complete and accept any active task before touching its allowlisted paths. In particular, do not touch LOGOS `app/**` or `.github/workflows/flutter-android.yml` until `LOGOS-FLUTTER-001` is completed and exact-SHA accepted in its original Build App conversation.
8. Relocate the JE Flutter package from the repository root to `app/` only after full reference, workflow, release and package-command mapping.
9. Align Firmware sketch locations only after confirming the ArduinoDroid open/compile path; do not alter Firmware behavior.
10. Normalize hardware and evidence placement with provenance preserved.
11. Retire transitional paths only after zero stale references and passing validation; perform deletions in a separate allowlisted phase.
12. Re-fetch every live tree and complete a cross-repository final audit. Update the Parent adoption matrix from exact child commits and validation evidence.

Any failed or unverified gate blocks dependent moves. A path move is not complete until its destination is read back, the retired path is absent where intended, all references are updated, and relevant validation runs on the exact commit SHA.

## 9. Required migration evidence

Each phase records:
- package/phase ID and objective;
- repository and branch;
- exact base and resulting commit SHAs;
- exact ADD/MODIFY/MOVE/DELETE path allowlist and exclusions;
- current task-slot state and preserved active-task barriers;
- content-owner decision for each moved/merged file;
- updated links, imports, workflow filters, scripts and manifest paths;
- validation commands, tool versions and exact-SHA outcomes;
- complete changed-path comparison and blob read-back;
- rollback/containment action and remaining blockers.

No phase may claim overall architecture completion while any repository still has a divergent root layout, stale canonical path, undocumented file, duplicate authority or unverified adoption.
