# Tenzo Brain-Memory

**Tenzo Brain-Memory** is the global, durable knowledge base for the Tenzo repository ecosystem. It preserves reusable engineering intelligence, shared bug and tool knowledge, operating rules, verified discoveries, owner decisions and lessons.

## Core principle

**One Brain, Multiple Bodies.**

- Brain-Memory is the canonical home for reusable cross-project knowledge and global operating policy.
- Each project repository remains the canonical authority for its own App, Firmware, hardware, requirements, safety contracts, implementation and validation evidence.
- Reusable processes and lessons are shared; project-specific implementation and assumptions are not copied blindly.
- New repositories inherit the established Brain instead of starting with an empty process model.

## Start here

1. [MASTER_BRAIN.md](MASTER_BRAIN.md) — global authority, engineering quality and memory rules.
2. [OPERATING_MODEL.md](OPERATING_MODEL.md) — only two modes: Diskusi! and Eksekusi!, in one conversation.
3. [CHAT_TRANSFER_PROMPT.md](CHAT_TRANSFER_PROMPT.md) — single copy-ready Brain chat starter.
4. [CHAT_TRANSFER.md](CHAT_TRANSFER.md) — one active bounded Brain task.
5. [00_WORK_STATUS.md](00_WORK_STATUS.md) — current Brain interaction/work status.
6. [MEMORY_INDEX.md](MEMORY_INDEX.md) — canonical memory ownership.
7. [SYNC_PROTOCOL.md](SYNC_PROTOCOL.md) — cross-repository adoption rules.
8. [BUGS/SHARED_BUG_REGISTER.md](BUGS/SHARED_BUG_REGISTER.md) — shared bug/vulnerability applicability.
9. [TOOLS/TOOL_PLUGIN_REGISTRY.md](TOOLS/TOOL_PLUGIN_REGISTRY.md) — shared tool/plugin provenance and adoption.
10. [CORE/SHARED_ENGINEERING_STANDARDS.md](CORE/SHARED_ENGINEERING_STANDARDS.md) — common minimum quality standards.
11. [PROJECTS/INDEX.md](PROJECTS/INDEX.md) — registered project profiles.
12. [PROJECTS/ADOPTION_MATRIX.md](PROJECTS/ADOPTION_MATRIX.md) — actual per-repository adoption and pinned revisions.
13. [DECISIONS/DECISION_LOG.md](DECISIONS/DECISION_LOG.md) — durable owner decisions.
14. [DISCOVERIES/FINDINGS_LOG.md](DISCOVERIES/FINDINGS_LOG.md) — evidence-backed discoveries and lessons.
15. [CHANGELOG.md](CHANGELOG.md) — notable Brain history.

## Registered bodies

| Project | Repository | Role |
|---|---|---|
| JE X FYZ / JE Cooler | [TenzoNkz/JEXFYZ-App](https://github.com/TenzoNkz/JEXFYZ-App) | Initial reference for repository governance, skills, checkpoint, evidence discipline and anti-slop engineering. |
| LOGOS S10 | [TenzoNkz/Logos-S10-App](https://github.com/TenzoNkz/Logos-S10-App) | Adopts shared process intelligence while retaining independent DIY hardware, electrical, thermal, firmware and App requirements. |

## Operating model

This Brain uses exactly two user-facing modes in one continuing conversation:

- **Diskusi!** — research, analysis, decisions, memory maintenance and permitted non-App/non-Firmware repository changes.
- **Eksekusi!** — one explicitly authorized, bounded implementation/operational task, including source, build or verification work within that task.

There is no third permanent mode or separate Build App conversation.

## Shared memory integrity

A durable global finding must include provenance, source commit/path, evidence class, applicability and follow-up. Shared bug findings trigger cross-body impact review. Useful tools/plugins trigger compatibility evaluation in every body. A registry entry is never proof of installation or adoption.

GitHub commits are durable memory; private chat transcripts are not synchronized. A Brain update does not automatically modify another repository. Each body must pin the consumed Brain commit and verify its local adoption.

## Current adoption status

`BRAIN-SHARED-001` is **COMPLETED**. Both registered bodies have pinned the initial shared policy revision `a4a96884bec9964010686cbc16d87afaac218c7e`, adopted Diskusi!/Eksekusi! in one continuing conversation, linked the global bug/tool/standards registries and passed exact-SHA documentation validation.

- JE X FYZ: validated governance/content commit `79afa0ee66863045c617781d8b5e784d04b67aad`; latest status-only main HEAD `2e3b538e18dba5726e4e9686748fdd19a416daff`; CI run [46310241970](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/46310241970) SUCCESS.
- LOGOS S10: validated governance/content commit `a6067125a9495eef0bf5e426d8bb19146bfecd5a`; latest status-only main HEAD `687eecbb38845917f1aa707d3a16166490e6158d`; CI run [46310288786](https://github.com/TenzoNkz/Logos-S10-App/actions/runs/46310288786) SUCCESS.

See [ADOPTION_MATRIX.md](PROJECTS/ADOPTION_MATRIX.md) for job IDs and test detail. No App/Firmware source, App Template, build, flashing or physical operation was part of this migration. The next owner activity is App Template discussion in the LOGOS project conversation.
