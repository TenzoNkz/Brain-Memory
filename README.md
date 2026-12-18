# Brain-Memory

Brain-Memory is the canonical Parent knowledge system for JE X FYZ and LOGOS S10. It owns shared governance, reusable engineering standards, decisions, bug intelligence, discoveries, tools and adoption records. Each Child remains authoritative for its own product source, requirements, hardware, safety decisions and execution evidence.

## Canonical repository map

- `.agents/skills/` — canonical Parent skills; `.github/skills/` contains byte-identical mirrors.
- `.github/workflows/` — repository, layout and documentation validation.
- `archive/` — immutable historical records.
- `app/`, `firmware/`, `hardware/` — README indexes only; Child implementation and hardware payload remain in the owning Child.
- `brain/policy/` — Parent policy and role authority.
- `brain/operations/` — live status, active checkpoint, role starters, [automatic Master Prompt standard](brain/operations/MASTER_PROMPT_STANDARD.md), execution packages and synchronization protocol.
- `brain/memory/` — memory index, project state, handover and changelog.
- `brain/maps/` — load manifest, tracked-file inventory, layout profile, repository guide and skills index.
- `brain/registries/` — Parent-owned global bug, decision, discovery, project, standards, template and tool records.
- `docs/` — canonical architecture, design, engineering, interfaces, requirements, safety and validation documents.
- `evidence/` — Parent and cross-project execution/validation evidence.
- `scripts/` and `tests/` — repository hygiene and automated integrity gates.

## Parent conversation model

Brain-Memory has two separate Parent conversations: `Diskusi!` and `Eksekusi!`, with independent counters. Together they form one Parent-as-team model. Parent Diskusi is the global Child-Diskusi equivalent across assigned repositories for discussion-owned READ/WRITE and team-package preparation. Parent Eksekusi is the coordinated executor equivalent to Child Code Full and Child Build App for one exact READY cross-repository package; it may implement, source-validate, build/QC and verify artifacts only when those phases and gates are explicitly named. Both persist concise per-answer state in their authorized Parent checkpoint/status paths.

JE X FYZ and LOGOS S10 retain three independent conversations: Diskusi!, Eksekusi Code Full! and Eksekusi Build App!. All roles read the full repository. Code Full consumes CODE_WORK_PACKAGE. Build App remains Child-local, consumes BUILD_APP_TASK, and may make minimum evidence-led repairs only under exact task WRITE_OBJECTIVE/WRITE_SCOPE and its declared retry cap. A Parent READY package authorizes its exact named cross-repository paths without duplicate Child approval.

## Required load order

Read `AGENTS.md`, `brain/maps/REPOSITORY_LOAD_MANIFEST.md`, `brain/policy/MASTER_POLICY.md`, `brain/policy/OPERATING_MODEL.md`, `brain/policy/CHAT_RULES.md`, `brain/operations/MASTER_PROMPT_STANDARD.md`, `brain/operations/00_WORK_STATUS.md` and `brain/operations/CHAT_TRANSFER.md` before changing repository state. Each ordinary owner request is normalized into a role-aware Master Prompt; Parent remains a coordinated two-lane team and Child repositories remain independent outside exact Parent package scope.


## Master Prompt

The owner may send ordinary language, shorthand or rough requests. The active assistant compiles each substantive request into a complete role-aware Master Prompt using live GitHub context and the canonical standard. The full prompt is normally internal and is displayed only on request or for a transfer. See [DEC-BRAIN-027](brain/registries/decisions/DECISION_LOG.md) and [Master Prompt Standard](brain/operations/MASTER_PROMPT_STANDARD.md).
