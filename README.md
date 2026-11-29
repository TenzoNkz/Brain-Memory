# Tenzo Brain-Memory

**Tenzo Brain-Memory** is the global, durable knowledge base for the Tenzo repository ecosystem. Its purpose is to preserve reusable engineering intelligence, operating rules, verified discoveries, decisions and lessons so that every current and future repository can inherit the same mature working standard.

## Core principle

**One Brain, Multiple Bodies.**

- This repository is the canonical home for reusable cross-project knowledge and global operating policy.
- Each project repository remains the canonical authority for its own application, firmware, hardware, product requirements, safety contracts, implementation and validation evidence.
- Reusable processes are shared; project-specific implementation and technical assumptions are not copied blindly.
- New repositories inherit the established Brain rather than starting with an empty process model.

## Start here

1. [MASTER_BRAIN.md](MASTER_BRAIN.md) — global authority, knowledge rules and engineering principles.
2. [OPERATING_MODEL.md](OPERATING_MODEL.md) — the only two modes: Diskusi! and Eksekusi!, in one conversation.
3. [MEMORY_INDEX.md](MEMORY_INDEX.md) — canonical memory ownership and navigation.
4. [SYNC_PROTOCOL.md](SYNC_PROTOCOL.md) — how project repositories consume and contribute knowledge.
5. [PROJECTS/INDEX.md](PROJECTS/INDEX.md) — registered project profiles.
6. [DECISIONS/DECISION_LOG.md](DECISIONS/DECISION_LOG.md) — durable owner decisions.
7. [DISCOVERIES/FINDINGS_LOG.md](DISCOVERIES/FINDINGS_LOG.md) — evidence-backed discoveries and reusable lessons.
8. [CHANGELOG.md](CHANGELOG.md) — notable changes to this Brain.

## Registered projects

| Project | Repository | Role in the ecosystem |
|---|---|---|
| JE X FYZ / JE Cooler | [TenzoNkz/JEXFYZ-App](https://github.com/TenzoNkz/JEXFYZ-App) | Initial reference for mature repository governance, AI workflows, checkpoints, memory retention and engineering quality. |
| LOGOS S10 | [TenzoNkz/Logos-S10-App](https://github.com/TenzoNkz/Logos-S10-App) | Adopts reusable JE process discipline while maintaining independent hardware, thermal, firmware and application requirements. |

## Operating boundary

This Brain has exactly two user-facing modes, used inside one continuing conversation:

- **Diskusi!** — investigate, reason, decide, record knowledge and make permitted non-App/non-Firmware repository changes.
- **Eksekusi!** — execute one explicitly authorized, bounded work package and verify its acceptance evidence.

There is no separate Build App mode or separate execution conversation in this Brain. App build, firmware build or other specialized work, when appropriate, is treated as a clearly scoped task inside Eksekusi!, not as another mode. This policy defines the Brain workspace; existing project repositories must be explicitly reconciled before their local workspace rules are considered changed.

## Memory integrity

Only durable, relevant information is retained. Each important record should identify its project, date, source repository/path, commit or other evidence identity when available, confidence/evidence class, impact and unresolved follow-up. Do not store raw chat transcripts, credentials, secrets or unsupported claims.

Private chat context is not automatically synchronized with GitHub. A finding becomes shared durable memory only after it is written to this repository and its commit/read-back is verified.

## Current integration status

- The global Brain structure and initial project profiles are being established.
- JE X FYZ and LOGOS S10 have been inspected as source repositories for the initial knowledge extraction.
- The project repositories have not yet been modified to consume a pinned Brain release.
- Automatic cross-repository synchronization is not implemented. Until it is deliberately built and verified, synchronization is an explicit, commit-based operation.

## Change policy

Keep global rules here. Keep project-local facts in their owning project repositories and link to them from this Brain. Promote a project-specific discovery into the global Brain only when it is demonstrably reusable and its source/provenance is recorded.
