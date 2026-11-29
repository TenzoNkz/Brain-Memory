# Brain-Memory — Canonical Memory Index

This file assigns one canonical owner to each category of global knowledge. Update it whenever a document is added, removed or changes role.

## Core policy

| File | Canonical role |
|---|---|
| [README.md](README.md) | Entry point, repository purpose, project list and current integration status. |
| [MASTER_BRAIN.md](MASTER_BRAIN.md) | Global knowledge authority, evidence, engineering quality, memory and cross-project boundaries. |
| [OPERATING_MODEL.md](OPERATING_MODEL.md) | The only two modes in one conversation: Diskusi! and Eksekusi!. |
| [CHAT_TRANSFER_PROMPT.md](CHAT_TRANSFER_PROMPT.md) | One complete copy-ready starter for loading the Brain-Memory conversation. |
| [SYNC_PROTOCOL.md](SYNC_PROTOCOL.md) | Cross-repository adoption, pinning and contribution rules. |
| [MEMORY_INDEX.md](MEMORY_INDEX.md) | This document; canonical document ownership and navigation. |
| [CHANGELOG.md](CHANGELOG.md) | Dated notable changes to the Brain itself. |

## Project knowledge

| File | Canonical role |
|---|---|
| [PROJECTS/INDEX.md](PROJECTS/INDEX.md) | Registry of projects and their local authorities. |
| [PROJECTS/JE_X_FYZ.md](PROJECTS/JE_X_FYZ.md) | Distilled JE X FYZ profile and reusable process references. Not a replacement for JE local documents. |
| [PROJECTS/LOGOS_S10.md](PROJECTS/LOGOS_S10.md) | Distilled LOGOS S10 profile and project-specific source pointers. Not a replacement for LOGOS local documents. |

## Decisions, findings and templates

| File | Canonical role |
|---|---|
| [DECISIONS/DECISION_LOG.md](DECISIONS/DECISION_LOG.md) | Owner decisions that govern the global Brain or its cross-project use. |
| [DISCOVERIES/FINDINGS_LOG.md](DISCOVERIES/FINDINGS_LOG.md) | Evidence-backed repository discoveries and reusable engineering lessons. |
| [TEMPLATES/KNOWLEDGE_RECORD_TEMPLATE.md](TEMPLATES/KNOWLEDGE_RECORD_TEMPLATE.md) | Template for adding future knowledge records consistently. |

## Ownership rules

- Keep a decision in DECISION_LOG; link it from the affected project profile and update only impacted summaries.
- Keep a discovery in FINDINGS_LOG with source, evidence class and applicability.
- Keep project-local requirements, detailed architecture, source facts, hardware evidence, safety contracts and validation records in their owning repository.
- Keep dated Brain changes in CHANGELOG; do not turn the changelog into a transcript.
- Avoid duplicate full rules. A document should link to its canonical owner rather than fork its content.
- When a new project is registered, add its profile and local authority links, then update PROJECTS/INDEX and this index.
