# Brain-Memory — Canonical Memory Index

This file assigns one canonical owner to each category of global knowledge.

## Core policy and operation

| File | Canonical role |
|---|---|
| [README.md](README.md) | Entry point and current integration status. |
| [brain/policy/MASTER_POLICY.md](brain/policy/MASTER_POLICY.md) | Global authority, evidence, quality and memory rules. |
| [brain/policy/OPERATING_MODEL.md](brain/policy/OPERATING_MODEL.md) | Only two modes in one conversation: Diskusi! and Eksekusi!. |
| [brain/operations/CHAT_TRANSFER_PROMPTS.md](brain/operations/CHAT_TRANSFER_PROMPTS.md) | Stable Parent starter prompt that loads current files through the manifest. |
| [brain/maps/REPOSITORY_LOAD_MANIFEST.md](brain/maps/REPOSITORY_LOAD_MANIFEST.md) | Canonical recursive path map for Parent and registered Child context loading. |
| [brain/operations/CHAT_TRANSFER.md](brain/operations/CHAT_TRANSFER.md) | One active bounded Brain task. |
| [brain/operations/00_WORK_STATUS.md](brain/operations/00_WORK_STATUS.md) | Current interaction/work/external-operation status. |
| [brain/operations/SYNC_PROTOCOL.md](brain/operations/SYNC_PROTOCOL.md) | Cross-repository adoption, pinning and contribution rules. |
| [brain/memory/MEMORY_INDEX.md](brain/memory/MEMORY_INDEX.md) | This canonical ownership map. |
| [brain/memory/CHANGELOG.md](brain/memory/CHANGELOG.md) | Dated notable changes to the Brain. |

## Shared intelligence registries

| File | Canonical role |
|---|---|
| [brain/registries/bugs/SHARED_BUG_REGISTER.md](brain/registries/bugs/SHARED_BUG_REGISTER.md) | Cross-repository bug and vulnerability applicability/remediation. |
| [brain/registries/tools/TOOL_PLUGIN_REGISTRY.md](brain/registries/tools/TOOL_PLUGIN_REGISTRY.md) | Tool/plugin provenance, pins, compatibility and adoption decisions. |
| [brain/registries/standards/SHARED_ENGINEERING_STANDARDS.md](brain/registries/standards/SHARED_ENGINEERING_STANDARDS.md) | Common minimum engineering and anti-AI-slop standards. |

## Project knowledge

| File | Canonical role |
|---|---|
| [brain/registries/projects/INDEX.md](brain/registries/projects/INDEX.md) | Registered project bodies and local authorities. |
| [brain/registries/projects/ADOPTION_MATRIX.md](brain/registries/projects/ADOPTION_MATRIX.md) | Per-body pinned Brain revision and adoption state. |
| [brain/registries/projects/JE_X_FYZ.md](brain/registries/projects/JE_X_FYZ.md) | Distilled JE X FYZ process profile; not a replacement for local truth. |
| [brain/registries/projects/LOGOS_S10.md](brain/registries/projects/LOGOS_S10.md) | Distilled LOGOS S10 profile; not a replacement for local truth. |

## Decisions, findings and templates

| File | Canonical role |
|---|---|
| [brain/registries/decisions/DECISION_LOG.md](brain/registries/decisions/DECISION_LOG.md) | Owner decisions about Brain policy and cross-project use. |
| [brain/registries/discoveries/FINDINGS_LOG.md](brain/registries/discoveries/FINDINGS_LOG.md) | Evidence-backed repository discoveries and reusable lessons. |
| [brain/registries/templates/KNOWLEDGE_RECORD_TEMPLATE.md](brain/registries/templates/KNOWLEDGE_RECORD_TEMPLATE.md) | Consistent format for future memory records. |

## Ownership rules

- Decisions live in DECISION_LOG; bugs in SHARED_BUG_REGISTER; tools/plugins in TOOL_PLUGIN_REGISTRY; general standards in SHARED_ENGINEERING_STANDARDS.
- Project-specific requirements, implementation, safety and validation evidence stay in the owning repository.
- Keep one canonical owner per fact. Link to the source rather than duplicating complete project documents.
- Update this index when a canonical file is added, removed or changes role.
