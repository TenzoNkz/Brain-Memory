# Parent Repository Upgrade Plan and Tracked-File Inventory

This file is the canonical Parent inventory. Reconcile it in the same commit as every path addition, move or retirement. Preserve archive records and the integrity of the global registries.

## Shared layout adoption

Parent, JE X FYZ and LOGOS S10 follow `docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md` and `brain/maps/REPOSITORY_LAYOUT_PROFILE.md`. Parent owns global registries; Child product source and hardware records remain local.

## Tracked-file inventory

| Repository path | Purpose / disposition | State |
|---|---|---|
| [brain/registries/release-keys/README.md](../registries/release-keys/README.md) | Release-key registry index | active |
| [brain/registries/release-keys/je-cooler-x/RELEASE_SIGNING_RECORD.md](../registries/release-keys/je-cooler-x/RELEASE_SIGNING_RECORD.md) | Public record of the retired signing identity; key material now lives only in Actions secrets | retired |
| [docs/validation/HANDOFF_2026-12-21.md](../../docs/validation/HANDOFF_2026-12-21.md) | JE Cooler X release-lane handoff | active |
| [.agents/README.md](../../.agents/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [.agents/skills/README.md](../../.agents/skills/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/operations/AGENT_SKILL_CATALOG.md](../operations/AGENT_SKILL_CATALOG.md) | Skill scopes, pinned upstream commits and the restore procedure | active |
| [brain/operations/AI_AGENT_NEXT_SESSION_STARTER.md](../operations/AI_AGENT_NEXT_SESSION_STARTER.md) | Paste-ready starter and inherited state for the next Agent session | active |
| [scripts/restore_agent_skills.py](../../scripts/restore_agent_skills.py) | Restores the reviewed third-party skills from pinned commits into the user scope | active |
| [.agents/skills/repository-hygiene/README.md](../../.agents/skills/repository-hygiene/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [.agents/skills/repository-hygiene/SKILL.md](../../.agents/skills/repository-hygiene/SKILL.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [.github/README.md](../../.github/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [.github/skills/README.md](../../.github/skills/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [.github/skills/repository-hygiene/README.md](../../.github/skills/repository-hygiene/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [.github/skills/repository-hygiene/SKILL.md](../../.github/skills/repository-hygiene/SKILL.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [.github/workflows/README.md](../../.github/workflows/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [.github/workflows/documentation-validation.yml](../../.github/workflows/documentation-validation.yml) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [.gitignore](../../.gitignore) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [AGENTS.md](../../AGENTS.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [README.md](../../README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [app/README.md](../../app/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [archive/README.md](../../archive/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/README.md](../../brain/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/integration/PARENT_BRAIN.md](../../brain/integration/PARENT_BRAIN.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/integration/README.md](../../brain/integration/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/maps/README.md](../../brain/maps/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/maps/REPOSITORY_GUIDE.md](../../brain/maps/REPOSITORY_GUIDE.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/maps/REPOSITORY_LAYOUT_PROFILE.md](../../brain/maps/REPOSITORY_LAYOUT_PROFILE.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/maps/REPOSITORY_LOAD_MANIFEST.md](../../brain/maps/REPOSITORY_LOAD_MANIFEST.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/maps/REPOSITORY_UPGRADE_PLAN.md](../../brain/maps/REPOSITORY_UPGRADE_PLAN.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/maps/SKILLS_INDEX.md](../../brain/maps/SKILLS_INDEX.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/memory/CHANGELOG.md](../../brain/memory/CHANGELOG.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/memory/HANDOVER.md](../../brain/memory/HANDOVER.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/memory/MEMORY_INDEX.md](../../brain/memory/MEMORY_INDEX.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/memory/PROJECT_STATE.md](../../brain/memory/PROJECT_STATE.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/memory/README.md](../../brain/memory/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/operations/00_WORK_STATUS.md](../../brain/operations/00_WORK_STATUS.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/operations/AI_AGENT_SESSION_STATE.md](../../brain/operations/AI_AGENT_SESSION_STATE.md) | Brain-Memory Parent Agent session state and repo-local monotonic counter; independent from Child Agent and ChatGPT counters. | TRACKED |
| [brain/operations/AI_AGENT_MASTER_PROMPT.md](../../brain/operations/AI_AGENT_MASTER_PROMPT.md) | Canonical Parent-only Agent prompt scoped to Brain-Memory; Child coordination only via exact READY Parent package. | TRACKED |
| [brain/operations/AI_AGENT_REPOSITORY_MATRIX.md](../../brain/operations/AI_AGENT_REPOSITORY_MATRIX.md) | Registry of five independent repository-scoped Agent prompt/state pairs and authority boundaries. | TRACKED |
| [brain/operations/AI_AGENT_UNIFIED_MASTER_PROMPT.md](../../brain/operations/AI_AGENT_UNIFIED_MASTER_PROMPT.md) | Deprecated historical DEC-BRAIN-030 global Agent prompt; retained for decision history only. | TRACKED |
| [brain/operations/CHAT_TRANSFER.md](../../brain/operations/CHAT_TRANSFER.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/operations/MASTER_PROMPT_STANDARD.md](../../brain/operations/MASTER_PROMPT_STANDARD.md) | Canonical standard for compiling ordinary owner requests into role-aware Master Prompts. | TRACKED |
| [brain/operations/PARENT_EXECUTION_PACKAGE.md](../../brain/operations/PARENT_EXECUTION_PACKAGE.md) | Canonical Parent execution packages, exact path allowlists, acceptance and execution closeouts. | TRACKED |
| [brain/operations/CHAT_TRANSFER_PROMPTS.md](../../brain/operations/CHAT_TRANSFER_PROMPTS.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/operations/README.md](../../brain/operations/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/operations/SYNC_PROTOCOL.md](../../brain/operations/SYNC_PROTOCOL.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/policy/CHAT_RULES.md](../../brain/policy/CHAT_RULES.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/policy/MASTER_POLICY.md](../../brain/policy/MASTER_POLICY.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/policy/OPERATING_MODEL.md](../../brain/policy/OPERATING_MODEL.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/policy/README.md](../../brain/policy/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/README.md](../../brain/registries/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/bugs/README.md](../../brain/registries/bugs/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/bugs/SHARED_BUG_REGISTER.md](../../brain/registries/bugs/SHARED_BUG_REGISTER.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/decisions/DECISION_LOG.md](../../brain/registries/decisions/DECISION_LOG.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/decisions/README.md](../../brain/registries/decisions/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/discoveries/FINDINGS_LOG.md](../../brain/registries/discoveries/FINDINGS_LOG.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/discoveries/README.md](../../brain/registries/discoveries/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/projects/ADOPTION_MATRIX.md](../../brain/registries/projects/ADOPTION_MATRIX.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/projects/INDEX.md](../../brain/registries/projects/INDEX.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/projects/JE_COOLER_X.md](../../brain/registries/projects/JE_COOLER_X.md) | Canonical JE Cooler X successor project profile and local adoption boundary. | TRACKED |
| [brain/registries/projects/LOGOS_FROSTLINK_X.md](../../brain/registries/projects/LOGOS_FROSTLINK_X.md) | Canonical Logos FrostLink X successor project profile and local adoption boundary. | TRACKED |
| [brain/registries/projects/JE_X_FYZ.md](../../brain/registries/projects/JE_X_FYZ.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/projects/LOGOS_S10.md](../../brain/registries/projects/LOGOS_S10.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/projects/README.md](../../brain/registries/projects/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/standards/README.md](../../brain/registries/standards/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/standards/SHARED_ENGINEERING_STANDARDS.md](../../brain/registries/standards/SHARED_ENGINEERING_STANDARDS.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/templates/KNOWLEDGE_RECORD_TEMPLATE.md](../../brain/registries/templates/KNOWLEDGE_RECORD_TEMPLATE.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/templates/README.md](../../brain/registries/templates/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/tools/README.md](../../brain/registries/tools/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [brain/registries/tools/TOOL_PLUGIN_REGISTRY.md](../../brain/registries/tools/TOOL_PLUGIN_REGISTRY.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/README.md](../../docs/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/architecture/README.md](../../docs/architecture/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md](../../docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/decisions/README.md](../../docs/decisions/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/design/README.md](../../docs/design/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/engineering/README.md](../../docs/engineering/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/glossary/README.md](../../docs/glossary/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/interfaces/README.md](../../docs/interfaces/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/legal/README.md](../../docs/legal/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/product/README.md](../../docs/product/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/records/README.md](../../docs/records/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/requirements/README.md](../../docs/requirements/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/research/README.md](../../docs/research/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/safety/README.md](../../docs/safety/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/templates/README.md](../../docs/templates/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [docs/validation/README.md](../../docs/validation/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [evidence/README.md](../../evidence/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [evidence/app/README.md](../../evidence/app/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [evidence/firmware/README.md](../../evidence/firmware/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [evidence/hardware/README.md](../../evidence/hardware/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [evidence/repository/README.md](../../evidence/repository/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [firmware/README.md](../../firmware/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [firmware/sketches/README.md](../../firmware/sketches/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [hardware/README.md](../../hardware/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [hardware/components/README.md](../../hardware/components/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [hardware/datasheets/README.md](../../hardware/datasheets/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [hardware/hydraulic/README.md](../../hardware/hydraulic/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [hardware/interfaces/README.md](../../hardware/interfaces/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [hardware/pinout/README.md](../../hardware/pinout/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [hardware/power/README.md](../../hardware/power/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [hardware/thermal/README.md](../../hardware/thermal/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [scripts/README.md](../../scripts/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [scripts/check_repository_inventory.py](../../scripts/check_repository_inventory.py) | Tracked repository file; authoritative content remains at this canonical path. | TRACKED |
| [scripts/check_repository_layout.py](../../scripts/check_repository_layout.py) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [tests/README.md](../../tests/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [tests/app/README.md](../../tests/app/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [tests/firmware/README.md](../../tests/firmware/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [tests/integration/README.md](../../tests/integration/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [tests/repository/README.md](../../tests/repository/README.md) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [tests/repository/test_check_repository_inventory.py](../../tests/repository/test_check_repository_inventory.py) | Tracked repository file; authoritative content remains at this canonical path. | TRACKED |
| [tests/repository/test_check_repository_layout.py](../../tests/repository/test_check_repository_layout.py) | Canonical Parent repository file; authoritative content remains at this path. | TRACKED |
| [tests/repository/test_master_prompt_contract.py](../../tests/repository/test_master_prompt_contract.py) | Deterministic regression coverage for the canonical Parent Master Prompt standard and role starters. | TRACKED |
