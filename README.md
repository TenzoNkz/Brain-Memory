# Brain-Memory

Brain-Memory is the canonical Parent knowledge system for JE X FYZ and LOGOS S10. It owns shared governance, reusable engineering standards, decisions, bug intelligence, discoveries, tools and adoption records. Each Child remains authoritative for its own product source, requirements, hardware, safety decisions and execution evidence.

## Canonical repository map

- `.agents/skills/` — canonical Parent skills; `.github/skills/` contains byte-identical mirrors.
- `.github/workflows/` — repository, layout and documentation validation.
- `archive/` — immutable historical records.
- `app/`, `firmware/`, `hardware/` — README indexes only; Child implementation and hardware payload remain in the owning Child.
- `brain/policy/` — Parent policy and role authority.
- `brain/operations/` — live status, active checkpoint, prompt starters and synchronization protocol.
- `brain/memory/` — memory index, project state, handover and changelog.
- `brain/maps/` — load manifest, tracked-file inventory, layout profile, repository guide and skills index.
- `brain/registries/` — Parent-owned global bug, decision, discovery, project, standards, template and tool records.
- `docs/` — canonical architecture, design, engineering, interfaces, requirements, safety and validation documents.
- `evidence/` — Parent and cross-project execution/validation evidence.
- `scripts/` and `tests/` — repository hygiene and automated integrity gates.

## Parent conversation model

Brain-Memory has two separate Parent conversations: `Diskusi!` and `Eksekusi!`, with independent counters. Parent Diskusi is the global Child-Diskusi equivalent across assigned repositories for discussion-owned READ/WRITE; Parent Eksekusi is the global Child Code Full equivalent for one exact READY cross-repository package. Eksekusi performs source-level checks but never runs/triggers App builds or creates/verifies APK/AAB artifacts. Both persist concise per-answer state in their authorized Parent checkpoint/status paths.

JE X FYZ and LOGOS S10 retain three independent conversations: Diskusi!, Eksekusi Code Full! and Eksekusi Build App!. All roles read the full repository. Code Full consumes CODE_WORK_PACKAGE. Build App remains Child-local, consumes BUILD_APP_TASK, and may make minimum evidence-led repairs only under exact task WRITE_OBJECTIVE/WRITE_SCOPE and its declared retry cap. A Parent READY package authorizes its exact named cross-repository paths without duplicate Child approval.

## Required load order

Read `AGENTS.md`, `brain/maps/REPOSITORY_LOAD_MANIFEST.md`, `brain/policy/MASTER_POLICY.md`, `brain/policy/OPERATING_MODEL.md`, `brain/operations/00_WORK_STATUS.md` and `brain/operations/CHAT_TRANSFER.md` before changing repository state.
