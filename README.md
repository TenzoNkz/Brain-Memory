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

Brain-Memory has exactly two dedicated, separate conversations: `Diskusi!` and `Eksekusi!`. They are not mode switches within one chat. Each has its own complete starter, independent 10-message counter and transfer lifecycle. Diskusi researches and designs and writes only the bounded Parent save-state region in `brain/operations/CHAT_TRANSFER.md` plus the matching current snapshot in `brain/operations/00_WORK_STATUS.md`. Eksekusi implements exactly one READY package at a time across its exact repository/path allowlist, with per-answer execution state saved to the authorized active checkpoint and current status snapshot.

Children use three independent conversations: Diskusi!, Eksekusi Code Full! and Eksekusi Build App!. All Child roles have full-repository read access. Diskusi maintains decisions, task packets and memory; Code Full implements CODE_WORK_PACKAGE; Build App runs BUILD_APP_TASK and may repair only exact App/build paths and operations in its REPAIR_ALLOWLIST (default maximum three cycles). A Parent READY package is the single authorization for its exact named cross-repository scope.

## Required load order

Read `AGENTS.md`, `brain/maps/REPOSITORY_LOAD_MANIFEST.md`, `brain/policy/MASTER_POLICY.md`, `brain/policy/OPERATING_MODEL.md`, `brain/operations/00_WORK_STATUS.md` and `brain/operations/CHAT_TRANSFER.md` before changing repository state.
